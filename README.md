<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="brand/logo/logo-reversed.svg">
    <img src="brand/logo/logo.svg" height="48" alt="Packhorse">
  </picture>
</p>

**Copies an entire Dropbox account into Google Drive, checking every file.**

Every file carried across. Every file checked.

Packhorse is a free, self-run tool from Galinsky Labs. You install it, then run the `dbx2gdrive` command. It copies **everything** in a Dropbox account into Google Drive and keeps the folder structure, so empty folders, shared folders you've added to your Dropbox, and team folders all come across.

It's built for large accounts:

- **Streams; never stores.** Each file is piped straight from Dropbox into Google Drive in 16 MB pieces held in memory. Nothing is written to disk, so the machine running it needs no free space. Run it on a cheap cloud server (below) and no data passes through your own computer at all.
- **Picks up where it stopped.** Progress is recorded per file in a local SQLite database (or Postgres). Stop it, lose your connection or reboot, then run the same command again and it carries on from where it stopped.
- **Incremental.** When you run it again, it lists Dropbox again, copies new files and overwrites the Google Drive copy of any file that changed. Unchanged files aren't touched.
- **Checked on both ends.** Every download is checked against Dropbox's `content_hash`. Every upload is checked against the MD5 that Google Drive reports. A file only counts as copied when both match. A mismatch is tried again and never recorded as done.
- **Parallel.** It runs several transfers at once (`--workers`), with resumable chunked uploads for large files. Rate limits and passing errors are retried with backoff.
- **Faithful.** Files keep their original modification time. Dropbox Paper docs and other cloud-only files are exported (for example to `.md`/`.docx`) instead of being silently dropped.

## Before you start: what to expect

- **Google's daily upload limit is about 750 GB.** Large accounts take several days, whatever tool you use. In service mode Packhorse pauses at the limit and carries on by itself.
- **What doesn't transfer.** Sharing permissions, comments, version history and links aren't copied, because Google Drive has no equivalent import for them. Files Dropbox won't release (for example because of a copyright restriction) are recorded as *skipped* and named in the problem list.
- **It's a copy, not a sync.** Nothing is ever deleted from Dropbox or from Google Drive.
- **The Google sign-in lasts 7 days in Testing mode.** If a long copy outlasts it, Packhorse pauses and tells you how to sign in again. Nothing is lost.

## Install

Requires Python 3.10+.

```bash
git clone https://github.com/Galinsky-Labs/Dropbox-To-Drive-Migrator.git
cd Dropbox-To-Drive-Migrator
python3 -m venv .venv && source .venv/bin/activate
pip install .            # add '.[postgres]' to store progress in Postgres
```

This installs the `dbx2gdrive` command.

## One-time setup

Neither Dropbox nor Google lets a third-party tool read or write your files without an app registration. You make both registrations yourself, in your own accounts. Both are free and take about 5 minutes.

**Naming your registrations.** Give each one a name of your own, such as "Packhorse – Jane's copy". Don't put "Dropbox" or "Google" in the name: both providers' naming rules discourage it.

### 1. Dropbox app (read-only access)

1. Go to <https://www.dropbox.com/developers/apps> → **Create app**.
2. Choose **Scoped access** → **Full Dropbox** and give it a name (see above).
3. On the **Permissions** tab, tick `account_info.read`, `files.metadata.read` and `files.content.read`, then click **Submit**.
4. On the **Settings** tab, copy the **App key**.

```bash
dbx2gdrive auth dropbox --app-key YOUR_APP_KEY
```

Open the URL it prints, click **Allow** and paste the code back in. This uses PKCE, so you don't need the app secret.

### 2. Google OAuth client

An OAuth client is the key that lets Packhorse sign in to your Google Drive.

1. In <https://console.cloud.google.com/>, create (or pick) a project.
2. Go to **APIs & Services → Library**, find **Google Drive API** and click **Enable**.
3. Go to **APIs & Services → OAuth consent screen** (Google Auth Platform), choose **External** and fill in the required fields. Then, under **Audience**, either:
   - **Testing (fewest steps):** click **+ Add users** and add the destination Google account as a test user. Google ends the sign-in after **7 days** in this mode. If a long copy outlasts it, Packhorse pauses with a "Your Google sign-in has run out" message: run `dbx2gdrive auth google ...` again, then run `migrate` again, and it picks up where it stopped.
   - **Publish app:** no 7-day limit. First complete the **Branding** page (app name, support email, developer contact). An unverified app is fine for your own use; you'll click through an "unverified app" warning once.
4. Go to **Credentials → Create credentials → OAuth client ID**, choose application type **Desktop app**, then download the JSON file.

```bash
dbx2gdrive auth google --client-secret ~/Downloads/client_secret_XXXX.json
```

A browser opens so you can sign in to the **destination** Google account. On a server without a browser, run it with `--no-browser --port 8765`, forward the port (`ssh -L 8765:localhost:8765 server`) and open the printed URL on your own machine.

Sign-ins are stored in `~/.dbx2gdrive/` (permissions `0600`). Set `DBX2GDRIVE_HOME` or pass `--config-dir` to change the location.

## Run it in the cloud (recommended)

Your computer is only used for the sign-ins above, which create small login tokens. The files themselves flow from Dropbox, through the cloud server, into Google Drive, and the server keeps running if you close your laptop.

### Option A: Google Cloud VM (best for large accounts; usually free)

Traffic *into* a Google Cloud VM is free, and so is traffic from the VM *to Google Drive*, so the transfer itself costs nothing. One `e2-micro` VM in `us-central1`, `us-west1` or `us-east1` is covered by Google Cloud's free tier, though the project needs billing enabled.

You don't need to install anything on your own computer: both sign-ins happen in the VM's browser SSH window. Have the Dropbox app key and the Google client JSON file from the setup above ready.

1. In the Google Cloud console: **Compute Engine → VM instances → Create instance**. Choose machine type **e2-micro**, region **us-central1**, and the default Debian image, then click **Create**.
2. Click **SSH** next to the new VM. A terminal opens in your browser. Run:
   ```bash
   curl -fsSL https://raw.githubusercontent.com/Galinsky-Labs/Dropbox-To-Drive-Migrator/main/deploy/install-vm.sh | sudo bash
   ```
   It asks you to:
   - paste the Dropbox app key, open the link it shows, click **Allow** and paste the code back;
   - paste the contents of the Google client JSON file (open it in a text editor, copy everything), open the link it shows and sign in with the **destination** Google account. Your browser then lands on a page that can't load (`localhost`); that's expected. Copy the full address from the address bar and paste it back.

   Packhorse then starts copying as a background service, and you can close the window.
3. Check on it any time. The **status report** (`_Migration status.txt`) in the destination folder in Google Drive is refreshed every 5 minutes and can be read on your phone. Or, from the VM's SSH window:
   ```bash
   sudo dbx2gdrive status
   ```
   ```bash
   sudo journalctl -u dbx2gdrive -f
   ```
   When it reports *All done*, delete the VM.

Service mode waits out Google's daily upload limit by itself and tries failed files again. If the Google sign-in runs out (7 days in *Testing* mode), the status report and the log say so. On the VM, run `sudo dbx2gdrive auth google --client-secret - --manual` and then `sudo systemctl restart dbx2gdrive`; it picks up where it stopped.

(If you already signed in on your own computer, `dbx2gdrive auth export` there and `sudo dbx2gdrive auth import` on the VM copy the sign-ins over instead.)

### Option B: Render background worker

`render.yaml` defines a worker that runs `dbx2gdrive migrate --service`. Set `DATABASE_URL` to a Postgres database (for example Neon); progress is stored there because a Render instance's disk is wiped on every restart. Also set the variables printed by `dbx2gdrive auth export`.

> **Cost warning:** Render bills outbound bandwidth, meaning everything uploaded to Google Drive, at about $0.15/GB beyond the workspace's small included allowance. That's roughly $150 per TB. Use Option A for anything large.

## Run it on your own computer

This works too. Files still stream through memory without touching your disk, but they do pass over your internet connection.

Preview what will be copied (a dry run):

```bash
dbx2gdrive migrate --dry-run
```

Copy everything into a new **`Dropbox`** folder in My Drive:

```bash
dbx2gdrive migrate --log-file migration.log
```

Run the same command again at any time. It picks up interrupted work, tries failed files again and copies anything new or changed in Dropbox.

Check progress, including from another terminal while it runs:

```bash
dbx2gdrive status
dbx2gdrive status --problems   # the problem list: files not copied yet or skipped, and why
dbx2gdrive status --csv problems.csv   # the full problem list as a spreadsheet file
```

### Options

| Option | Description |
| --- | --- |
| `--source /Some/Folder` | Copy one Dropbox folder instead of the whole account |
| `--dest-folder-name NAME` | Name of the folder created in Google Drive (default `Dropbox`) |
| `--dest-folder-id ID` | Copy into an existing Google Drive folder (the ID from its URL) |
| `--shared-drive-id ID` | Copy into a shared drive instead of My Drive |
| `--workers N` | Parallel transfers (default 4; 8–16 works well on fast links) |
| `--skip-scan` | Don't list Dropbox again; finish what's still to copy from the last listing |
| `--retry-skipped` | Try again the files that were skipped because they couldn't be copied |
| `--exclude PATTERN` | Leave out matching files and folders (repeatable): a name such as `.DS_Store` or `*.tmp`, or a path from the source folder such as `/Archive/Old*`. Case-insensitive; excluding a folder leaves out everything in it. Copies already made are never deleted |
| `--home-only` | Business accounts: only your member folder, not the team space |
| `--state FILE_OR_URL` | Progress database: a file, or a `postgres://` URL (also `$DBX2GDRIVE_STATE` / `$DATABASE_URL`) |
| `--service` | Service mode, for servers: never exit; wait out daily limits, retry failures, then idle when done |
| `-v` | Log every file |

Exit codes: `0` everything copied and checked, `1` some files are not copied yet or were skipped (run again, or see `status --problems`), `2` paused on a condition that needs you (for example Google Drive is full or the daily upload limit was reached), `130` stopped with Ctrl-C.

## Things to know

- **Google's daily upload limit is about 750 GB.** When it's reached, Packhorse pauses with a message. In service mode it carries on by itself; otherwise run it again the next day.
- **Google Drive storage.** Make sure the destination account has enough free space; `--dry-run` shows the total size. Google Drive's per-file maximum is 5 TB.
- **What doesn't transfer.** Sharing permissions, comments, version history and links aren't copied, because Google Drive has no equivalent import for them. Files Dropbox won't release (for example because of a copyright restriction) are recorded as *skipped* and listed by `status --problems`.
- **It's a copy, not a sync.** Nothing is ever deleted from Dropbox or from Google Drive. If a file is deleted or renamed in Dropbox after it was copied, the old copy stays in Google Drive and the renamed file is copied again under its new name.
- **Memory.** About 16 MB per worker (64 MB at the default `--workers 4`). Nothing goes to disk except the small progress database.
- **Checking.** Dropbox's content hash is checked as the last bytes stream through, *before* Google is told the upload is complete, so a corrupted download never becomes a file in Google Drive.

## Development

```bash
pip install -e '.[dev]'
pytest
# Postgres tests: DBX2GDRIVE_TEST_PG=postgresql://user@host/throwaway_db pytest
```

Brand guidelines, logo files and tokens are in [`brand/`](brand/BRAND_BOOK.md).

---

Packhorse is an independent tool from Galinsky Labs. It is not affiliated with, sponsored or endorsed by Dropbox, Inc. or Google LLC. Dropbox is a trademark of Dropbox, Inc. Google Drive is a trademark of Google LLC; use of this trademark is subject to Google Permissions.
