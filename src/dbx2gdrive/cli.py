"""Command-line entry point for Packhorse (command: dbx2gdrive)."""

import argparse
import logging
import os
import sys
import time
from pathlib import Path

from . import __version__

DEFAULT_CONFIG = Path(os.environ.get("DBX2GDRIVE_HOME", Path.home() / ".dbx2gdrive"))
log = logging.getLogger("dbx2gdrive")


def _setup_logging(verbose: bool, log_file: str = None) -> None:
    handlers = [logging.StreamHandler(sys.stderr)]
    if log_file:
        handlers.append(logging.FileHandler(log_file))
    logging.basicConfig(level=logging.DEBUG if verbose else logging.INFO, handlers=handlers,
                        format="%(asctime)s %(levelname)-7s %(message)s", datefmt="%H:%M:%S")
    for noisy in ("googleapiclient", "urllib3", "dropbox", "google_auth_oauthlib"):
        logging.getLogger(noisy).setLevel(logging.WARNING)


def cmd_auth(args) -> None:
    from . import auth

    if args.service == "export":
        return cmd_export(args)
    if args.service == "import":
        if sys.stdin.isatty():
            print("Paste the output of `dbx2gdrive auth export`, then press Ctrl-D:", file=sys.stderr)
        auth.import_env(args.config_dir, sys.stdin.read())
        print(f"Sign-ins saved to {args.config_dir}.")
        return
    if args.service == "dropbox":
        key = args.app_key or os.environ.get("DROPBOX_APP_KEY")
        if not key:
            raise SystemExit("Pass --app-key or set DROPBOX_APP_KEY (see README: creating a Dropbox app).")
        auth.dropbox_login(args.config_dir, key, args.app_secret or os.environ.get("DROPBOX_APP_SECRET"))
    else:
        if not args.client_secret:
            raise SystemExit("Pass --client-secret path/to/client_secret.json, or '-' to paste it (see README).")
        auth.google_login(args.config_dir, args.client_secret, open_browser=not args.no_browser, port=args.port,
                          manual=args.manual)


def _state_path(args) -> str:
    return (args.state or os.environ.get("DBX2GDRIVE_STATE") or os.environ.get("DATABASE_URL")
            or str(args.config_dir / "state.sqlite3"))


def _total_memory_gb() -> float:
    try:
        with open("/proc/meminfo") as f:
            for line in f:
                if line.startswith("MemTotal:"):
                    return int(line.split()[1]) / 1024 / 1024
    except OSError:
        pass
    return 8.0  # not Linux: assume plenty


_LAST_RUN_COPIED = 0  # files copied by the latest run (service mode keeps going while this is > 0)
_STATUS = None  # the StatusFile of the latest run, so waits/pauses show up in Drive too


def _idle(message: str, seconds: float = None, phase: str = "paused") -> None:
    """Service mode: wait instead of exiting, so the host doesn't restart us in a loop."""
    if _STATUS is not None:
        _STATUS.set_phase(phase, message)
    deadline = time.monotonic() + seconds if seconds else None
    while deadline is None or time.monotonic() < deadline:
        log.info(message)
        time.sleep(min(3600, deadline - time.monotonic()) if deadline else 3600)


def _reason(exc) -> str:
    return str(exc).strip().rstrip(".")


def _paused(exc) -> str:
    """Service-mode pause message: what happened, whether anything was lost, the next step."""
    reason = _reason(exc)
    if ", then run migrate again" in reason:  # e.g. the Google sign-in ran out; on a server, restart instead
        reason = reason.split(", then run migrate again")[0]
        return f"Paused: {reason}, then restart the service and it carries on from here."
    lost = "" if "lost" in reason.lower() else " Nothing has been lost."
    return f"Paused: {reason}.{lost} Once that's fixed, restart the service and it carries on from here."


def cmd_migrate(args) -> int:
    log.info("Packhorse (dbx2gdrive %s): copying from Dropbox to Google Drive", __version__)
    if not args.service:
        return _migrate_once(args)
    from .retry import FatalError

    failed_rounds = 0
    while True:
        try:
            rc = _migrate_once(args, service=True)
        except FatalError as exc:
            if exc.retry_in:
                log.warning("%s Waiting, then carrying on by itself.", exc)
                _idle("Paused: Google's daily upload limit (about 750 GB) was reached. Nothing has been lost. "
                      "Copying carries on by itself within a few hours; there's nothing to do.",
                      exc.retry_in, phase="waiting")
                continue
            _idle(_paused(exc))
        except SystemExit as exc:  # e.g. missing/expired sign-in
            _idle(_paused(exc))
        except Exception as exc:
            if type(exc).__name__ == "AuthError":  # dropbox.exceptions.AuthError
                _idle(f"Paused: Dropbox rejected the sign-in ({exc}). Nothing has been lost. Sign in again with "
                      "`dbx2gdrive auth dropbox`, import the sign-ins again, then restart the service.")
            log.exception("Something unexpected went wrong (details below). Nothing has been lost. "
                          "Trying again in 5 minutes.")
            time.sleep(300)
            continue
        if rc == 0:
            _idle("All done. Every file is copied and checked. You can stop and delete this server now.",
                  phase="done")
        # Keep retrying failed files as long as rounds still make progress; give up only after
        # several rounds in a row that copied nothing.
        failed_rounds = 0 if _LAST_RUN_COPIED else failed_rounds + 1
        if failed_rounds > 3:
            _idle("Finished, apart from some files that could not be copied. See which: "
                  "`dbx2gdrive status --problems`. You can stop this service now.", phase="done")
        log.info("Some files weren't copied yet. Trying them again in 10 minutes.")
        time.sleep(600)
        args.skip_scan = True


def _migrate_once(args, service: bool = False) -> int:
    from . import auth
    from .drive_dest import DriveDest
    from .dropbox_source import DropboxSource
    from .migrator import Migrator, Options, human
    from .retry import FatalError
    from .state import State, is_postgres

    src = DropboxSource(lambda: auth.dropbox_client(args.config_dir), include_team_space=not args.home_only)
    log.info("Source:      Dropbox account %s", src.account_label())

    if args.dry_run:
        state = State(":memory:")
        m = Migrator(src, None, state, "", Options(source_root=args.source, exclude=args.exclude or ()))
        m.scan()
        if m.excluded:
            print(f"\nExcluded by --exclude: {_files(m.excluded, 'item')} (folders count once; "
                  "their contents are left out too).")
        _print_summary(state, dry_run=True)
        return 0

    dst = DriveDest(auth.google_credentials(args.config_dir), shared_drive_id=args.shared_drive_id)
    log.info("Destination: Google Drive account %s", dst.account_label())
    state_path = _state_path(args)
    if not is_postgres(state_path):
        Path(state_path).parent.mkdir(parents=True, exist_ok=True)
    state = State(state_path)

    stored_root = state.get_meta("dest_root_id")
    stored_source = state.get_meta("source_root")
    if stored_source is not None and stored_source != args.source:
        raise SystemExit(f"This progress database belongs to a copy of the Dropbox folder '{stored_source or '/'}'. "
                         "To copy a different folder, use --state with a new database.")
    if args.dest_folder_id:
        if stored_root and stored_root != args.dest_folder_id:
            raise SystemExit("This progress database belongs to a different Google Drive destination. "
                             "To copy somewhere else, use --state with a new database.")
        root_id = args.dest_folder_id
        log.info("Destination folder: %s", dst.check_folder(root_id))
    elif stored_root:
        root_id = stored_root
    else:
        parent = args.shared_drive_id or "root"
        root_id = dst.ensure_folder(args.dest_folder_name, parent)
        log.info("Destination folder: %s (id %s)", args.dest_folder_name, root_id)
    state.set_meta("dest_root_id", root_id)
    state.set_meta("source_root", args.source)

    global _STATUS
    from .status import StatusFile

    status = StatusFile(dst, state, root_id, src.account_label(), dst.account_label())
    _STATUS = status
    status.start()
    opts = Options(source_root=args.source, workers=args.workers, retry_skipped=args.retry_skipped,
                   skip_scan=args.skip_scan, exclude=args.exclude or ())
    migrator = Migrator(src, dst, state, root_id, opts, status=status)
    try:
        migrator.run()
    except FatalError as exc:
        log.error("Paused: %s", exc)
        _print_summary(state)
        if service:
            raise  # the service loop records the wait/pause in the status file
        status.set_phase("paused", f"{_reason(exc)}. Nothing has been lost. "
                                   "Run the same command again to pick up where it stopped.")
        return 2
    except KeyboardInterrupt:
        log.warning("Stopped. Run the same command again to pick up where you left off.")
        _print_summary(state)
        status.set_phase("paused", "Stopped. Run the same command again to pick up where you left off.")
        return 130
    finally:
        status.stop()
    global _LAST_RUN_COPIED
    _LAST_RUN_COPIED = migrator.files_done
    log.info("This run: %s copied and checked (%s), %s not copied yet.",
             _files(migrator.files_done), human(migrator.bytes_done), _files(migrator.files_failed))
    rc = _print_summary(state)
    if rc == 0 or not service:
        status.set_phase("done")
    else:
        status.set_phase("copying", "Trying the files that weren't copied again shortly.")
    return rc


def cmd_export(args) -> int:
    from . import auth

    env = auth.export_env(args.config_dir)
    print("# These are your sign-ins. Paste them into your server's environment settings. "
          "Keep them private: don't share or commit them.",
          file=sys.stderr)
    for k, v in env.items():
        print(f"{k}={v}")
    return 0


def _files(n: int, noun: str = "file") -> str:
    return f"{n:,} {noun}{'' if n == 1 else 's'}"


def _print_summary(state, dry_run: bool = False) -> int:
    from .migrator import human

    s = state.summary()
    def get(kind, status):
        return s.get((kind, status), (0, 0))
    files_total = sum(v[0] for (k, _), v in s.items() if k == "file")
    bytes_total = sum(v[1] for (k, _), v in s.items() if k == "file")
    folders_total = sum(v[0] for (k, _), v in s.items() if k == "folder")
    print()
    if dry_run:
        print(f"Dry run: {_files(files_total)} ({human(bytes_total)}) in {_files(folders_total, 'folder')} "
              "would be copied.")
        nd = state.undownloadable_count()
        if nd:
            print(f"{_files(nd)} can't be downloaded from Dropbox, so they will be skipped.")
        return 0
    print(f"Folders: {get('folder', 'done')[0]:,} of {folders_total:,} created")
    print(f"Files:   {get('file', 'done')[0]:,} of {files_total:,} copied and checked "
          f"({human(get('file', 'done')[1])} of {human(bytes_total)})")
    failed_files, failed_folders = get("file", "failed")[0], get("folder", "failed")[0]
    failed, skipped = failed_files + failed_folders, get("file", "skipped")[0]
    pending = get("file", "pending")[0]
    if pending:
        print(f"Still to copy: {_files(pending)} not tried yet")
    if failed:
        what = _files(failed_files) if not failed_folders else (
            f"{_files(failed_files)} and {_files(failed_folders, 'folder')}")
        print(f"Not copied yet: {what} (they'll be tried again on the next run).")
    if skipped:
        print(f"Can't be copied: {_files(skipped)} Dropbox won't release.")
    if failed or skipped:
        print("See which: dbx2gdrive status --problems")
    if not (failed or pending):
        print("All done. Every file is copied and checked." if not skipped
              else "All done, apart from the files that can't be copied.")
        return 0
    return 1


def _write_problems_csv(state, dest: str) -> int:
    """Write every failed or skipped item (no limit) as CSV; '-' writes to stdout."""
    import csv

    rows = state.problems(limit=None)
    out = sys.stdout if dest == "-" else open(dest, "w", newline="", encoding="utf-8")
    try:
        w = csv.writer(out)
        w.writerow(["path", "kind", "size_bytes", "status", "attempts", "error"])
        for r in rows:
            w.writerow([r["path_display"], r["kind"], r["size"], r["status"], r["attempts"], r["error"] or ""])
    finally:
        if out is not sys.stdout:
            out.close()
    return len(rows)


def cmd_status(args) -> int:
    from .state import State

    from .state import is_postgres

    path = _state_path(args)
    if not is_postgres(path) and not Path(path).exists():
        raise SystemExit(f"There's no progress database at {path} yet. Run `dbx2gdrive migrate` first.")
    state = State(path)
    rc = _print_summary(state)
    if args.csv:
        n = _write_problems_csv(state, args.csv)
        print(f"Problem list ({_files(n, 'item')}) written to {'stdout' if args.csv == '-' else args.csv}",
              file=sys.stderr if args.csv == "-" else sys.stdout)
    if args.problems:
        print()
        for r in state.problems(limit=args.limit):
            print(f"[{r['status']}] {r['path_display']}\n    {r['error']}")
    return rc


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="dbx2gdrive",
        description="Packhorse: copies an entire Dropbox account into Google Drive, checking every file. "
                    "Every file carried across. Every file checked.",
        epilog="Packhorse is an independent tool from Galinsky Labs. It is not affiliated with, sponsored or "
               "endorsed by Dropbox, Inc. or Google LLC. Dropbox is a trademark of Dropbox, Inc. Google Drive "
               "is a trademark of Google LLC; use of this trademark is subject to Google Permissions.")
    p.add_argument("--version", action="version", version=f"Packhorse (%(prog)s {__version__})")
    p.add_argument("--config-dir", type=Path, default=DEFAULT_CONFIG,
                   help=f"where your sign-ins and progress are kept (default {DEFAULT_CONFIG})")
    p.add_argument("-v", "--verbose", action="store_true", help="log every file")
    sub = p.add_subparsers(dest="command", required=True)

    a = sub.add_parser("auth", help="sign in to Dropbox (read-only) or Google Drive")
    a.add_argument("service", choices=["dropbox", "google", "export", "import"],
                   help="'export' prints your sign-ins for a server; 'import' (on the server) reads them")
    a.add_argument("--app-key", help="Dropbox app key (or env DROPBOX_APP_KEY)")
    a.add_argument("--app-secret", help="Dropbox app secret (optional; PKCE is used without it)")
    a.add_argument("--client-secret", help="Google OAuth client file, type Desktop app ('-' to paste its contents)")
    a.add_argument("--manual", action="store_true",
                   help="servers without a browser: sign in on any device and paste back the final address")
    a.add_argument("--no-browser", action="store_true", help="print the Google URL instead of opening a browser")
    a.add_argument("--port", type=int, default=0, help="local port for the Google OAuth redirect (default: random)")
    a.set_defaults(func=cmd_auth)

    m = sub.add_parser("migrate", help="copy everything (re-run to resume or to pick up changes)")
    m.add_argument("--source", default="", help="Dropbox folder to copy (default: the whole account)")
    dest = m.add_mutually_exclusive_group()
    dest.add_argument("--dest-folder-id", help="existing Google Drive folder ID to copy into")
    dest.add_argument("--dest-folder-name", default="Dropbox",
                      help="name of the folder to create in My Drive / the shared drive (default: Dropbox)")
    m.add_argument("--shared-drive-id", help="copy into this shared drive instead of My Drive")
    m.add_argument("--workers", type=int, default=None,
                   help="parallel transfers (default 4; 2 on machines with under 1.5 GB of memory)")
    m.add_argument("--state", help="progress database: a file path or a postgres:// URL "
                   "(default: $DBX2GDRIVE_STATE, $DATABASE_URL, or <config-dir>/state.sqlite3)")
    m.add_argument("--service", action="store_true",
                   help="service mode, for servers: never exit; wait out daily limits, retry failures, then idle")
    m.add_argument("--dry-run", action="store_true", help="dry run: only list what would be copied")
    m.add_argument("--skip-scan", action="store_true", help="don't list Dropbox again; finish what's still to copy")
    m.add_argument("--retry-skipped", action="store_true", help="also try again the files skipped earlier because they couldn't be copied")
    m.add_argument("--home-only", action="store_true",
                   help="business accounts: copy only your member folder, not the team space")
    m.add_argument("--exclude", action="append", metavar="PATTERN",
                   help="leave out matching files and folders (repeatable). A name pattern such as "
                        "'.DS_Store' or '*.tmp', or a path pattern starting with '/' such as '/Archive/Old*'. "
                        "Case-insensitive; excluding a folder leaves out everything in it")
    m.add_argument("--log-file", help="also write the log to this file")
    m.set_defaults(func=cmd_migrate)

    s = sub.add_parser("status", help="show progress so far")
    s.add_argument("--state", help="progress database: a file path or a postgres:// URL")
    s.add_argument("--problems", action="store_true", help="problem list: files not copied yet or skipped, and why")
    s.add_argument("--limit", type=int, default=200)
    s.add_argument("--csv", metavar="FILE",
                   help="write the full problem list (no limit) to a CSV file, for a spreadsheet ('-' for stdout)")
    s.set_defaults(func=cmd_status)
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    _setup_logging(args.verbose, getattr(args, "log_file", None))
    if args.command == "migrate":
        args.source = "" if args.source in ("", "/") else "/" + args.source.strip("/")
        if args.workers is None:
            args.workers = 2 if _total_memory_gb() < 1.5 else 4
        if args.workers < 1:
            raise SystemExit("--workers must be at least 1")
    return args.func(args) or 0


if __name__ == "__main__":
    sys.exit(main())
