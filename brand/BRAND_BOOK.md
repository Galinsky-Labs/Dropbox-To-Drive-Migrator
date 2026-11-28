# Packhorse — Brand Book

Version 1.0 · 28 November 2026 · Owner: Galinsky Labs · Made to the [Brand Forge Standard](https://github.com/Galinsky-Labs/Brand-Forge/blob/main/STANDARD.md)

Product: the `dbx2gdrive` command-line tool in this repository. **Packhorse** is the recommended public brand name. The code, package and command keep the name `dbx2gdrive`. Evidence and sources: [`RESEARCH.md`](RESEARCH.md). Tokens: [`brand.json`](brand.json).

> People leaving Dropbox for Google Drive are not buying speed. Google's daily upload limit (about 750 GB) means every large move takes days, whatever the tool. What they need is to stop worrying while it runs. Today's options are paid services that sell convenience by the gigabyte, Google's own tool (only a Workspace admin can run it), and rclone, which cannot compare hashes between the two services and falls back to comparing sizes. None of them speaks to the person with a decade of photos or client files who wants it all carried across and *proved*. `dbx2gdrive` already behaves like a careful carrier: it checks every file on both ends, never deletes, waits out outages and limits, and leaves a plain-language status note in Drive. So the brand is **Packhorse**: warm, unhurried, trustworthy, with a name wholly its own. Dropbox and Google Drive appear only as plain descriptions of where the files come from and go to.

---

## 0. Name and trademark presentation (read first)

**Recommended brand name: Packhorse.** A packhorse carries the whole load over a long trail, a day's stage at a time, and does not stop until it arrives. That is the product: it streams everything, waits out the roughly 750 GB/day limit, and resumes after every interruption. Single-arch stone "packhorse bridges" give us the logo. The name contains no "drop", box, cloud or drive.

| Do | Don't |
|---|---|
| **Packhorse** — copies an entire Dropbox account into Google Drive. | Packhorse for Dropbox · Drive Packhorse · DropHorse · Dropbox Migrator |
| "Works with Dropbox and Google Drive" (only where true). | "Official", "partner", "certified", "approved by Dropbox/Google" |
| Write "Dropbox" and "Google Drive" in full, in body type, the same colour as surrounding text. | Abbreviate the marks in public copy ("DBX", "GDrive"), put them in the logo, set them in display type or brand colour, or use their logos, glyphs or colours |
| Mention each service once or twice per page, where needed to describe the job. | Repeat the marks as the headline of a page or ad |

**Descriptor line** (always beneath or beside the name on first use): *Copies an entire Dropbox account into Google Drive, checking every file.*

**Notice** (footer of every public page, README footer, store listings):

> Packhorse is an independent tool from Galinsky Labs. It is not affiliated with, sponsored or endorsed by Dropbox, Inc. or Google LLC. Dropbox is a trademark of Dropbox, Inc. Google Drive is a trademark of Google LLC; use of this trademark is subject to Google Permissions.

**Command name.** `dbx2gdrive` stays as the technical command and package name (not renamed). Present it in mono as the command, never as the brand: "Install Packhorse, then run `dbx2gdrive migrate`." If the project is published, consider a brand-led repository name and keep `dbx2gdrive` as an alias. RESEARCH §4.2 explains why.

**Users' own app registrations.** Setup asks users to register a Dropbox app and a Google OAuth client. Recommend names like "Packhorse – Jane's copy" and tell users not to include "Dropbox" or "Google" in them, because both providers' naming rules discourage it.

---

## 1. Brand essence

### Purpose · Mission · Vision
- **Purpose.** A whole digital life should be able to move house without anything getting lost on the way.
- **Mission.** Carry every file from a Dropbox account into Google Drive, prove each one arrived intact, and keep going until the job is done, on infrastructure the owner controls.
- **Vision.** Moving between storage services becomes as uneventful as it should be: started once, checked automatically, finished.

### Positioning
For **people moving a large personal or small-business Dropbox into Google Drive** who **can't or won't hand the job to an admin console or a per-gigabyte service**, Packhorse is the **self-run copier** that **streams every file across and checks it on both ends**. Unlike rclone, which falls back to comparing sizes between these two services, and unlike paid transfer services, it **counts a file as done only when the Dropbox content hash and the Google Drive MD5 both match, and it never deletes anything**.

### Promise
If Packhorse says a file is copied, it was checked against both services. If it couldn't copy something, it tells you which file and why.

### Values (what each means in practice)

| Value | In practice |
|---|---|
| **Carry everything** | Empty folders, team folders and Paper docs (exported to `.md`/`.docx`) come across. "Skipped" is always listed by name, never silent. |
| **Count honestly** | A file only counts as copied when both checksums match. The status file shows "copied and checked", not just "uploaded". |
| **Keep going** | Network outages, the daily limit and expired sign-ins *pause* the work. Copy says "paused", never "fatal". |
| **Never delete** | It copies and never removes anything. We say "copy", never "sync" or "move". |
| **Say it plainly** | Every message gives (1) what happened, (2) whether anything was lost, (3) the next step. |

### Personality: archetype, traits, "this, not that"
**Archetype: Caregiver with a Sage streak.** The trustworthy carrier who also shows its working.

| Trait | This | Not that |
|---|---|---|
| Steady | "About 4 days left, limited by Google's daily upload cap." | "Blazing-fast transfers!" |
| Careful | "Checked against both checksums." | Fussy warnings on every line |
| Plain-spoken | "Your Google sign-in has run out." | "OAuth2 refresh token invalid_grant." |
| Candid | "Comments and version history don't come across." | Fine print hidden below the fold |
| Self-reliant | "Runs on a server you own; files don't pass through us." | Hacker-elitist "just read the source" |

---

## 2. Audiences

### Persona 1 · Margaret, 62, retired teacher: the family archivist
- **Situation.** 1.4 TB in Dropbox Plus: 20 years of photos, scanned letters, her late husband's business records. The family now shares a Google One plan.
- **Goals.** Move everything once, stop paying twice, keep folder names exactly as they are.
- **Pains.** Afraid of losing a single photo. Doesn't trust websites asking for her passwords. Overwhelmed by jargon. Gave up on downloading and re-uploading after two days.
- **Context.** A nephew helps with setup over video call. Afterwards she checks progress on her phone in Google Drive (the `_Migration status.txt` file). She reads at large text sizes.
- **Must feel.** *Safe and informed.* "It's still going, it's told me exactly what it's doing, and nothing's been lost."

### Persona 2 · Dev, 38, runs a five-person architecture studio
- **Situation.** The studio is leaving Dropbox Business for Google Workspace. 3 TB of project files, mostly in team folders. No IT staff. Quotes from managed migration vendors felt disproportionate.
- **Goals.** Get the team space into a shared drive, with no gaps and with the original modification dates, without paying per gigabyte.
- **Pains.** Tools that stall halfway. Not knowing what failed. Being told "it's done" when it isn't.
- **Context.** Comfortable following a numbered guide in the Google Cloud console. Runs the free-tier VM. Checks `sudo dbx2gdrive status` between meetings.
- **Must feel.** *In control.* "I can see what's left, why something was skipped, and when it'll finish."

### Persona 3 · Priya, 29, freelance IT helper
- **Situation.** Does migrations for small clients and relatives. Knows rclone and has hit the "no hashes in common" warning.
- **Goals.** A repeatable recipe she can hand off: one installer, a status file the client can read, exit codes she can script.
- **Must feel.** *Respected and equipped.* Exact flags, exit codes and limits, no marketing fog.

---

## 3. Messaging

### Tagline
**Every file carried across. Every file checked.**
Two short, parallel sentences that read naturally aloud. "Carried across" is the packhorse image; "checked" is the proof, the thing competitors can't say. It contains no third-party marks, so it can be used anywhere.

**Alternates**
1. **Slow is fine. Lost is not.** Turns the 750 GB/day cap into a values statement. Use for the Persona 3 audience and social posts.
2. **The whole load, not just the top layer.** Stresses completeness (team folders, empty folders, Paper docs). Use on feature pages.

### Pitches
- **10 words:** Copies your whole Dropbox into Google Drive, checking every file.
- **30 words:** Packhorse copies an entire Dropbox account into Google Drive: folders, team folders, Paper docs and all. It streams through memory, resumes after any interruption, and checks every file on both ends.
- **100 words:** Packhorse is a free, self-run tool from Galinsky Labs that copies everything in a Dropbox account into Google Drive. It streams each file straight across in 16 MB pieces, so nothing is stored on disk, and it can run on a small free-tier Google Cloud server while your laptop is closed. Every file is checked against Dropbox's content hash as it downloads and against Google Drive's MD5 after upload; only then does it count as copied. Outages, Google's daily upload limit and expired sign-ins pause the job rather than end it. It never deletes anything, and a progress report waits for you in Drive.

### Key messages by audience
| Audience | Lead message | Support |
|---|---|---|
| Family archivists | "Nothing is deleted, and every file is checked." | Status report readable on your phone in Drive. Problems listed by file name. |
| Small businesses | "Your team folders, into a shared drive, with original dates." | `--shared-drive-id`, `--home-only`, modification times kept, exit codes. |
| IT helpers | "Real verification between two services that share no hash type." | Dropbox `content_hash` checked mid-stream before finalising. Drive MD5 after. Postgres state. Service mode. |

### Proof points (all verifiable in this repo)
- Dropbox's `content_hash` is checked as the last bytes stream through, *before* Google is told the upload is complete (`stream.py`, `drive_dest.py`).
- Google Drive's reported MD5 is checked after upload. A mismatch is retried, never recorded as done.
- Uses about 16 MB of memory per worker. Nothing is written to disk except the progress database.
- Progress is stored per file in SQLite or Postgres. Re-running the same command resumes.
- Waits out network outages and Google's daily upload limit in service mode.
- Exports Dropbox Paper and other cloud-only files instead of dropping them.
- Never deletes from Dropbox or Google Drive.

Do **not** claim: speed figures, numbers of users or terabytes moved, uptime, endorsements, or that permissions, comments, version history or links transfer (they don't).

### Boilerplate
> Packhorse is an open, self-run tool from Galinsky Labs that copies an entire Dropbox account into Google Drive. It streams files without storing them, resumes after interruptions, and confirms every file against checksums from both services before counting it as copied. Packhorse is not affiliated with Dropbox, Inc. or Google LLC.

### Naming conventions for features
- Plain verbs and nouns, lowercase in running text: **copy**, **dry run**, **status report**, **problem list**, **service mode**, **sign-in export**.
- The progress file is called the **status report** (file name `_Migration status.txt` unchanged).
- Never invent sub-brands with horse puns ("Saddle Sync", "Gallop Mode"). The metaphor lives in the name, the mark and the imagery, not in feature names.
- CLI commands and flags are always set in mono: `dbx2gdrive migrate --dry-run`.

---

## 4. Voice and tone

### Principles
1. **What happened → was anything lost → what to do next.** In that order, every time.
2. **Name real limits.** "About 750 GB a day", "the sign-in lasts 7 days in Testing mode".
3. **Files and folders, not objects.** Use the words the reader uses.
4. **Calm by default.** Capitals only for the one status word in the status report (COMPLETE, PAUSED). Never exclamation marks in errors.
5. **Third-party names in full, only to describe.** "Dropbox", "Google Drive", never "DBX"/"GDrive" in prose.

### Tone by context
| Context | Tone | Example |
|---|---|---|
| Onboarding / setup | Patient, numbered, one action per step | "Step 1 of 2: connect Dropbox (read-only). Paste your app key." |
| Progress | Matter-of-fact, specific | "1,204 of 18,930 files copied and checked (6%). About 3 days left, limited by Google's daily upload cap." |
| Pause / error | Reassuring first, then precise | "Paused: the network is down. Nothing is lost. Packhorse will carry on when it's back." |
| Success | Quietly satisfied, actionable | "All done. Every file is copied and checked. You can delete this server." |
| Legal / limits | Direct, no hedging | "Sharing permissions, comments, version history and links aren't copied." |
| Social | Warm, a little dry | "Slow is fine. Lost is not. 3 TB takes about four days. We check every file." |

### Use / avoid
| Use | Avoid |
|---|---|
| copy, copied and checked, carry across | sync (it is a copy), transfer engine, ingest |
| paused, carries on, picks up where it stopped | fatal, abort, crashed, killed |
| skipped (can't be copied), failed (will try again) | error 409, illegal, invalid (alone) |
| sign-in | token, OAuth grant (except in technical docs) |
| about, roughly (for limits and estimates) | guaranteed, 100%, instant, seamless, effortless, lightning-fast |
| independent, works with | official, partner, certified, approved |

### Style rules
- Sentence case for headings and buttons. American spelling in product copy (to match the existing README and CLI).
- Numbers: digits with thousands separators (18,930). Units with a space (750 GB, 16 MB). "About" before every estimate.
- Use a real dash (—) or a full stop instead of " - " hyphen-dashes in prose. Plain ASCII remains fine in log lines, where terminals may lack fonts.
- Commands in backticks or mono. Never break a command across lines in docs.
- One idea per sentence in errors. Aim for 15 words or fewer per sentence.
- Never blame the user ("you entered an invalid…"). Describe the state ("That file isn't a Desktop app OAuth client.").

### Before → after (real copy from the product)

| # | Where | Before (current) | After (on-brand) |
|---|---|---|---|
| 1 | `cli.py` service pause | `PAUSED: {exc} Fix this, then restart the service to continue.` | `Paused: {reason}. Nothing has been lost. Once that's fixed, restart the service and it carries on from here.` |
| 2 | `cli.py` completion | `Migration complete. Nothing left to do - you can stop/delete this service now.` | `All done. Every file is copied and checked. You can stop and delete this server now.` |
| 3 | `cli.py` summary | `Problems: 3 failed (will be retried on the next run), 2 skipped (cannot be copied; see 'dbx2gdrive status --problems')` | `Not copied yet: 3 files (they'll be tried again on the next run). Can't be copied: 2 files Dropbox won't release. See which: dbx2gdrive status --problems` |
| 4 | `drive_dest.py` REAUTH_MESSAGE | `Google sign-in has expired or was revoked (apps in 'Testing' status expire after 7 days). Run 'dbx2gdrive auth google --client-secret <FILE>', then re-run migrate to resume.` | `Your Google sign-in has run out (in Testing mode it lasts 7 days). Nothing is lost. Sign in again with dbx2gdrive auth google --client-secret <FILE>, then run migrate again to pick up where it stopped.` |
| 5 | `cli.py` unexpected error | `Unexpected error; retrying in 5 minutes` | `Something unexpected went wrong (details below). Nothing has been lost. Trying again in 5 minutes.` |
| 6 | `cli.py` Ctrl-C | `Stopped by user. Run the same command again to resume.` | `Stopped. Run the same command again to pick up where you left off.` |
| 7 | `dropbox_source.py` | `Dropbox restricts downloading this file (e.g. copyright/DMCA)` | `Dropbox won't release this file for download (often a copyright restriction), so it can't be copied.` |
| 8 | `drive_dest.py` | `Drive item {id} ({name}) is not a folder` | `"{name}" in Google Drive is a file, not a folder. Use a folder's ID with --dest-folder-id.` |
| 9 | `status.py` header | `DROPBOX -> GOOGLE DRIVE MIGRATION STATUS` | `PACKHORSE STATUS REPORT: copying from Dropbox to Google Drive` |
| 10 | `retry.py` | `Network unavailable (can't reach Dropbox/Google); pausing transfers until it's back.` | `The network is down (can't reach Dropbox or Google). Copying is paused and will carry on by itself when it's back.` |

All ten rewrites were applied to the code on 28 November 2026 (see the Implementation log at the end of this file).

---

## 5. Logo

### Concept
A **trail waymark disc** holding a **single-arch packhorse bridge**: the crossing between two places, built to carry heavy loads one steady step at a time. A small **lantern** sits to the right of the arch. It marks the direction of travel (left to right, from where your files are to where they're going) and the work that carries on through the night. The shapes are deliberately unlike the Dropbox open box and the Google Drive triangle. There are no clouds, arrows or boxes.

### Construction (64-unit grid, see `logo/mark.svg`)
- **Disc:** circle, centre (32, 32), radius 31, Saddle `#6B3420`.
- **Bridge:** Oat `#F5EFE3`. Deck is a quadratic hump from (7, 38) through control (32, 16) to (57, 38). Piers drop to a flat base at y = 50. The arch opening is a semicircle of radius 12.5 centred on (32, 50). The flat base doubles as the waterline.
- **Lantern:** circle, centre (45, 18.5), radius 5, Lantern `#E08A2E`.
- **Wordmark:** "Packhorse" in Bitter Bold (OFL), converted to outlines, 44 px size on the 64-unit grid, +0.6 unit tracking, cap height optically centred on the disc. Gap between the disc and the stem of the P ≈ 20 units (about ⅔ of the cap height). Colour Peat `#2A1F18`.
- All files are hand-built vector paths. No rasters, no font dependency.

### Clear space
Keep clear space of at least **the lantern's diameter ×2 (20 units, ≈ ⅓ of the disc)** on all sides of the mark or lockup.

### Minimum size
| Asset | Digital | Print |
|---|---|---|
| Mark (`mark.svg`) | 16 px (favicon, tested) | 6 mm |
| Lockup (`logo.svg`) | 120 px wide (wordmark x-height ≥ 9 px) | 30 mm wide |
| Mono (`logo-mono.svg`) | 120 px wide; the mark part alone works at 16 px | 30 mm |

At 16 px the lantern drops to about 2.5 px. It is optional at favicon size; the bridge in the disc must stay.

### Colour versions
| Version | File | Use on |
|---|---|---|
| Full colour | `logo/logo.svg`, `logo/mark.svg` | Oat, Linen, white, Drystone |
| Mark on dark | `logo/mark.svg` as is | Night `#1D1713`. The disc edge is low-contrast (1.80:1), but the Oat bridge on Saddle (8.58:1) carries the mark. Add a 2 px Parchment ring if the mark sits on Night smaller than 24 px. |
| Reversed lockup | `logo/logo-mono.svg` with `color: #F2E9DA` (Parchment) | Night, Saddle, photography |
| One-colour | `logo/logo-mono.svg` with `color: #2A1F18` (Peat) or any single ink | Fax-quality print, embossing, single-colour merch |

`logo.svg`'s wordmark is Peat and is **for light backgrounds only**. On dark, always use the mono file in Parchment.

### Placement
- Top-left in app and doc headers. Centred only on title slides, avatars and the OG card.
- Pair with the descriptor line in Source Sans 3 Regular, Bark colour, never bigger than the wordmark's x-height.

### Misuse
| Do | Don't |
|---|---|
| Use the supplied SVGs | Retype the wordmark in another font |
| Keep the disc round and the lantern to the right | Move the lantern to the centre: it then reads as a generic "user" avatar |
| Use the palette colours | Recolour in Dropbox blue or Google green/yellow/blue |
| Leave clear space | Lock up with the Dropbox or Google Drive logo, or put an arrow between them |
| Use mono on busy photos | Add drop shadows, gradients, outlines or 3D bevels |
| Keep the mark flat | Rotate, stretch, or replace the bridge with a box, cloud or triangle |

---

## 6. Colour

The palette is the packhorse trail: saddle leather, oat sacks, drystone walls, Pennine moorland and a lantern at dawn. Warm browns and creams were chosen to sit as far as possible from Dropbox blue (`#0061FE`) and Google Drive's green, yellow and blue, and from the category's blue-cloud cliché.

### Palette (HEX · RGB · HSL · OKLCH)
Values computed by script (sRGB → OKLCH via the Björn Ottosson matrices).

| Name | Role | HEX | RGB | HSL | OKLCH |
|---|---|---|---|---|---|
| Saddle | Primary | `#6B3420` | 107, 52, 32 | hsl(16 54% 27%) | oklch(39.3% 0.085 40.3) |
| Pennine | Secondary | `#4E6152` | 78, 97, 82 | hsl(133 11% 34%) | oklch(47.2% 0.033 151.2) |
| Lantern | Accent | `#E08A2E` | 224, 138, 46 | hsl(31 74% 53%) | oklch(70.9% 0.145 62.5) |
| Oat | Background | `#F5EFE3` | 245, 239, 227 | hsl(40 47% 93%) | oklch(95.4% 0.017 84.6) |
| Linen | Surface | `#FFFBF4` | 255, 251, 244 | hsl(38 100% 98%) | oklch(98.9% 0.010 81.8) |
| Drystone | Border / pending | `#D9CFBE` | 217, 207, 190 | hsl(38 26% 80%) | oklch(85.8% 0.026 81.1) |
| Peat | Text | `#2A1F18` | 42, 31, 24 | hsl(23 27% 13%) | oklch(25.0% 0.021 54.0) |
| Bark | Muted text | `#6A5B4F` | 106, 91, 79 | hsl(27 15% 36%) | oklch(48.2% 0.027 60.8) |
| Moss | Success | `#2F6B3E` | 47, 107, 62 | hsl(135 39% 30%) | oklch(47.5% 0.096 149.6) |
| Ochre | Warning | `#8A5300` | 138, 83, 0 | hsl(36 100% 27%) | oklch(49.4% 0.109 66.9) |
| Rust | Danger | `#A3302A` | 163, 48, 42 | hsl(3 59% 40%) | oklch(48.3% 0.152 27.4) |
| Slate | Info | `#2F5874` | 47, 88, 116 | hsl(204 42% 32%) | oklch(44.3% 0.065 240.3) |

**Dark theme**

| Name | Role | HEX | RGB | HSL | OKLCH |
|---|---|---|---|---|---|
| Night | Background | `#1D1713` | 29, 23, 19 | hsl(24 21% 9%) | oklch(21.0% 0.012 55.6) |
| Night Surface | Surface | `#2A221C` | 42, 34, 28 | hsl(26 20% 14%) | oklch(25.9% 0.016 58.8) |
| Parchment | Text | `#F2E9DA` | 242, 233, 218 | hsl(38 48% 90%) | oklch(93.7% 0.022 80.7) |
| Tallow | Muted text | `#B9AA98` | 185, 170, 152 | hsl(33 19% 66%) | oklch(74.6% 0.031 72.4) |
| Clay | Primary | `#D9906B` | 217, 144, 107 | hsl(20 59% 64%) | oklch(71.9% 0.103 47.5) |
| Ember | Accent | `#EE9C48` | 238, 156, 72 | hsl(30 83% 61%) | oklch(76.0% 0.139 63.4) |
| Pennine Light | Secondary | `#9DB3A2` | 157, 179, 162 | hsl(134 13% 66%) | oklch(74.5% 0.034 152.2) |
| Moss Light | Success | `#7FC28F` | 127, 194, 143 | hsl(134 35% 63%) | oklch(75.5% 0.100 151.0) |
| Ochre Light | Warning | `#E6B455` | 230, 180, 85 | hsl(39 74% 62%) | oklch(79.7% 0.126 81.2) |
| Rust Light | Danger | `#F08A80` | 240, 138, 128 | hsl(5 79% 72%) | oklch(74.0% 0.126 26.5) |
| Slate Light | Info | `#8DB8D8` | 141, 184, 216 | hsl(206 49% 70%) | oklch(76.3% 0.065 240.9) |

### Proportions
**60 / 25 / 10 / 5.** 60% Oat/Linen ground · 25% Peat text and Drystone structure · 10% Saddle (headers, primary buttons, the disc) · 5% Lantern (progress fill, one highlight per view). Pennine is a supporting colour for illustration and secondary UI, used in place of Saddle, not alongside it in the same component.

### Semantic colours
| Meaning | Light | Dark | Product mapping |
|---|---|---|---|
| Success | Moss `#2F6B3E` | `#7FC28F` | copied and checked, COMPLETE |
| Warning | Ochre `#8A5300` | `#E6B455` | paused, waiting for daily limit, skipped |
| Danger | Rust `#A3302A` | `#F08A80` | failed (will retry), fatal-condition stop |
| Info | Slate `#2F5874` | `#8DB8D8` | dry-run results, tips |

Always pair the colour with a word or icon (✓ copied, ‖ paused, ✕ failed, – skipped). Never use colour alone.

### Contrast (WCAG 2.2)
Ratios computed with the WCAG relative-luminance formula by script (not estimated).

**Light theme**
| Pair (text on background) | Ratio | Grade | Use |
|---|---|---|---|
| Peat on Oat | 14.02:1 | AAA | body text |
| Peat on Linen | 15.57:1 | AAA | body text in cards |
| Peat on #FFFFFF | 16.06:1 | AAA | print / white pages |
| Peat on Drystone | 10.42:1 | AAA | text on pending chips |
| Saddle on Oat | 8.58:1 | AAA | headings, links |
| Saddle on Linen | 9.53:1 | AAA | links in cards |
| Saddle on Drystone | 6.37:1 | AA | labels on chips |
| Linen on Saddle | 9.53:1 | AAA | primary button text |
| Oat on Saddle | 8.58:1 | AAA | header bar text; bridge on disc |
| Bark on Oat | 5.69:1 | AA | captions, metadata |
| Bark on Linen | 6.32:1 | AA | captions in cards |
| Pennine on Oat | 5.81:1 | AA | secondary labels |
| Linen on Pennine | 6.45:1 | AA | secondary button text |
| Moss on Oat | 5.57:1 | AA | success text |
| Ochre on Oat | 5.53:1 | AA | warning text |
| Rust on Oat | 6.09:1 | AA | error text |
| Slate on Oat | 6.62:1 | AA | info text |
| Linen on Moss / Rust / Slate / Ochre | 6.18 / 6.76 / 7.35 / 6.14:1 | AA / AA / AAA / AA | status pills |
| Peat on Lantern | 6.00:1 | AA | text on accent highlight |
| Lantern on Saddle | 3.67:1 | UI 3:1 only | lantern dot in the mark (graphic) |
| ~~Lantern on Oat~~ | 2.34:1 | **Fail** | never use Lantern for text or thin lines on light; progress bars must have a Saddle 1 px border or a Drystone track plus a text percentage |

**Dark theme**
| Pair | Ratio | Grade | Use |
|---|---|---|---|
| Parchment on Night | 14.73:1 | AAA | body text |
| Parchment on Night Surface | 12.98:1 | AAA | body text in cards |
| Tallow on Night | 7.82:1 | AAA | muted text |
| Tallow on Night Surface | 6.89:1 | AA | muted text in cards |
| Clay on Night | 6.88:1 | AA | links, headings accent |
| Clay on Night Surface | 6.07:1 | AA | links in cards |
| Night on Clay | 6.88:1 | AA | primary button text |
| Ember on Night | 8.01:1 | AAA | accent text, progress label |
| Ember on Night Surface | 7.06:1 | AAA | accent in cards |
| Night on Ember | 8.01:1 | AAA | accent button |
| Lantern on Night | 6.62:1 | AA | light-theme accent reused on dark |
| Moss Light / Ochre Light / Rust Light / Slate Light on Night | 8.46 / 9.31 / 7.31 / 8.43:1 | AAA | status text |
| Pennine Light on Night | 7.94:1 | AAA | secondary |
| Parchment on Saddle | 8.16:1 | AAA | reversed logo on Saddle |

### Colour-vision notes
- Moss (success) and Rust (danger) have similar lightness (OKLCH L 47.5% vs 48.3%). For protan and deutan viewers they converge to similar olive-browns, so **status must always carry a word and a glyph** (✓ / ✕ / ‖ / –). The status report is plain text, which already satisfies this.
- Lantern versus Saddle differs strongly in lightness (70.9% vs 39.3%), so the mark reads under all common colour-vision deficiencies and in greyscale.
- The data-visualisation palette (§10) alternates light and dark steps so adjacent categories differ in lightness, not just hue.

---

## 7. Typography

### Families and licences
| Role | Family | Weights | Licence | Source | Coverage |
|---|---|---|---|---|---|
| Display | **Bitter** | 600, 700 | SIL OFL 1.1 | [Google Fonts](https://fonts.google.com/specimen/Bitter) | Latin, Latin Ext, Cyrillic, Cyrillic Ext, Vietnamese |
| Text | **Source Sans 3** | 400, 600, 700 | SIL OFL 1.1 | [Google Fonts](https://fonts.google.com/specimen/Source+Sans+3) | Latin, Latin Ext, Greek, Greek Ext, Cyrillic, Cyrillic Ext, Vietnamese |
| Mono | **IBM Plex Mono** | 400, 600 | SIL OFL 1.1 | [Google Fonts](https://fonts.google.com/specimen/IBM+Plex+Mono) | Latin, Latin Ext, Cyrillic, Cyrillic Ext, Vietnamese |

All are free for commercial use and self-hostable.

### Why they fit
- **Bitter** is a sturdy slab serif designed for screens. It has the confidence of painted waymarkers, railway and canal signage and a workhorse's solidity, without looking antique. It is the wordmark face.
- **Source Sans 3** is a calm, highly legible humanist sans with generous x-height and wide language coverage. It suits older readers at large sizes and long setup guides.
- **IBM Plex Mono** distinguishes `0/O` and `1/l/I` clearly. That matters when users paste app keys, folder IDs and commands.

### Scale (base 18 px body for an older-skewing audience; ratio ≈ 1.25)
| Token | px / rem | Line height | Weight | Tracking |
|---|---|---|---|---|
| display | 48 / 3.0 | 1.10 | Bitter 700 | −0.01 em |
| h1 | 36 / 2.25 | 1.15 | Bitter 700 | −0.005 em |
| h2 | 28 / 1.75 | 1.20 | Bitter 700 | 0 |
| h3 | 22 / 1.375 | 1.30 | Bitter 600 | 0 |
| body-lg | 20 / 1.25 | 1.55 | Source Sans 3 400 | 0 |
| body | 18 / 1.125 | 1.60 | Source Sans 3 400 | 0 |
| small | 15 / 0.9375 | 1.50 | Source Sans 3 400 | +0.005 em |
| label | 14 / 0.875 | 1.40 | Source Sans 3 600, sentence case | +0.04 em |
| code | 16 / 1.0 | 1.55 | IBM Plex Mono 400 | 0 |

### Weights and tracking
- Headings: Bitter 700, slightly tightened at display sizes. Never Bitter below 18 px for body text.
- Emphasis inside text: Source Sans 3 600, not italics (italics are reserved for book and file titles).
- All-caps only in the plain-text status report and in labels of 14 px or smaller with +0.04 em tracking.

### Responsive rules
- Below 640 px: display 36 / h1 30 / h2 24 / h3 20. Body stays 18 px (never smaller than 16 px).
- Line length: 60–75 characters for prose. Code blocks scroll horizontally rather than wrap.
- Use `clamp()` between mobile and desktop sizes, e.g. `font-size: clamp(2.25rem, 1.6rem + 2vw, 3rem)` for display.

### Fallbacks
```css
--font-display: "Bitter", "Roboto Slab", "Rockwell", Georgia, serif;
--font-text: "Source Sans 3", "Segoe UI", "Helvetica Neue", Arial, system-ui, sans-serif;
--font-mono: "IBM Plex Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, "DejaVu Sans Mono", monospace;
```
The terminal and the status `.txt` file use whatever font the user has, so the CLI's voice, not its typography, carries the brand there.

---

## 8. Layout and UI

These rules apply to the docs site, landing page and any future web status page. The CLI itself has no GUI.

### Grid
- 12-column grid, max content width 1120 px, 24 px gutters (16 px below 640 px), 16 px side margin on phones.
- Long-form docs: single 720 px column with a sticky left table of contents on wide screens.

### Spacing
4-pt base: **4, 8, 12, 16, 24, 32, 48, 64, 96 px.** Section spacing 64–96 px. Paragraph spacing 16 px. Step lists 24 px between steps.

### Radius
**6 px** for buttons, inputs and cards. 999 px for status pills. The round mark is the only fully round element in the system.

### Elevation
Flat and paper-like. Cards are separated by a 1 px Drystone border, not shadows. One shadow token is allowed for menus and dialogs: `0 2px 8px rgb(42 31 24 / 0.12)`. On dark, use Night Surface plus a 1 px `#3A2F27` border.

### Icons
1.75 px stroke outline icons on a 24 px grid with rounded caps, for example [Lucide](https://lucide.dev) (ISC licence). Use Peat or Saddle, never Lantern on light. Never use the Dropbox or Google Drive logos as icons. Write the service name in text instead.

### Components
- **Buttons.** Primary: Saddle fill, Linen text, 48 px min height, 20 px horizontal padding. Secondary: 1.5 px Saddle border, Saddle text. One primary button per view.
- **Forms.** Linen field, 1.5 px Bark border, 48 px height, label above in 14 px/600. Paste fields for app keys use IBM Plex Mono. Errors appear below the field in Rust with ✕ and a plain sentence.
- **Command blocks.** Peat background (`#2A1F18`), Parchment mono text (13.0:1 or better), a copy button labelled "Copy" (not an icon alone). Commands for the VM are prefixed with `sudo` exactly as in the README.
- **Cards.** Linen, 1 px Drystone border, 24 px padding. Title in Bitter 600 22 px.
- **Progress.** Drystone track, Lantern fill with a 1 px Saddle outline, always a text label: "6,204 of 18,930 files (33%)". Show the daily-limit note beside the estimate when it applies.
- **Data tables (problem list).** Left-aligned file paths in mono, status pill on the left, reason text wraps, zebra rows in Oat/Linen, sticky header.
- **Charts.** See §10.

### Motion
- 150 ms for hover/focus, 250 ms `cubic-bezier(0.2, 0, 0, 1)` for panels and disclosures.
- Progress bars move linearly: no bounce, no shimmer, no fake "busy" animation.
- `prefers-reduced-motion: reduce` removes all non-essential transitions. Progress still updates, without animating.

---

## 9. Imagery

### Direction
**Handmade miniature dioramas** in felt, clay, linen and real stone, photographed in soft daylight like a 1970s children's-book model set. Warm and tangible: the opposite of the category's glowing clouds and server racks. Each scene tells one quiet story of carrying something carefully over distance.

### Subjects
A packhorse with canvas panniers. Single-arch drystone packhorse bridges. Moorland trails with waymark posts. Neatly bundled bales and panniers (avoid boxes). A lantern at dawn. Folded letters and photo prints tied with string, as the "load".

### Composition
Centred subject, three-quarter overhead view, generous empty space (at least 40% of the frame). Travel always moves **left to right**, from origin to destination. One focal point.

### Light and grade
Soft overcast morning light, gentle long shadows, light mist. Grade warm: creams lifted, browns rich, greens desaturated toward Pennine `#4E6152`. A single amber highlight (`#E08A2E`). No teal-and-orange blockbuster grade, no neon.

### Texture
Visible felt fibres, thumbprints in clay, linen weave, rough card edges, real gravel. Matte throughout.

### Avoid
Text or logos in images · the Dropbox box or Google Drive triangle · Dropbox blue or Google green/yellow/blue · clouds-with-arrows · glowing data streams, circuit boards, server racks, dark cyberpunk · stock "person pointing at laptop" · trucks, rockets, lightning or speed lines · overloaded, tired or mistreated animals.

### Image-generation art direction (prompt, 101 words)
> Handmade miniature diorama, photographed like a 1970s children's-book model set: a sturdy felt packhorse with canvas panniers crossing a single-arch drystone packhorse bridge over a moorland stream, heading left to right. Palette: saddle brown #6B3420, oat cream #F5EFE3, heath grey-green #4E6152, drystone beige #D9CFBE, one warm amber lantern #E08A2E hanging from the pack. Soft overcast early-morning daylight, gentle long shadows, faint mist. Materials: wool felt, unglazed clay, linen, hand-cut card hills, real small stones. Centred composition, three-quarter overhead view, generous calm empty space around the scene, shallow depth of field. Quiet, careful, unhurried. No text, letters or logos in the image.

### Negative list
text, letters, numbers, watermark, logo, signage, Dropbox logo, Google Drive logo, blue cloud, arrows, glowing lines, circuit board, server rack, neon, cyberpunk, dark sci-fi, chrome, glass, lens flare, laptop, smartphone screen, truck, rocket, lightning bolt, speed lines, crowded composition, tired or overloaded animal, photorealistic CGI plastic sheen.

---

## 10. Data visualisation

The product mostly shows progress counts (files, bytes, folders, failed, skipped) and an estimate. Charts are rare. When needed (docs, a future web status page):

- **Status palette (fixed meanings):** copied and checked = Moss `#2F6B3E` · still to copy = Drystone `#D9CFBE` · failed (will retry) = Rust `#A3302A` · can't copy = Ochre `#8A5300`. Always label segments directly.
- **Categorical (up to 6):** `#6B3420` Saddle · `#E08A2E` Lantern · `#2F5874` Slate · `#9DB3A2` Pennine Light · `#8A5300` Ochre · `#D9906B` Clay. Ordered so adjacent categories alternate dark/light.
- **Sequential (one hue):** Oat `#F5EFE3` → Drystone `#D9CFBE` → Clay `#D9906B` → Saddle `#6B3420` → Peat `#2A1F18`.
- **Rules:** prefer a single progress bar or a stacked 100% bar over pies. Show numbers with thousands separators and units. Always state the 750 GB/day ceiling on time-remaining charts. No 3D, no gradients, no dual axes. Gridlines in Drystone at 1 px. Labels in Source Sans 3 14 px Bark.

---

## 11. Applications

| Application | Spec |
|---|---|
| **App / docs header** | 64 px tall, Linen background, 1 px Drystone bottom border. `logo.svg` at 32 px height, left, 16 px margin. Nav in Source Sans 3 600 16 px Peat. Right: "Get started" primary button. Dark: Night Surface + `logo-mono.svg` in Parchment. |
| **Landing hero** | Oat background. Left column: H1 "Every file carried across. Every file checked." (Bitter 700, 48 px), then the descriptor "Copies an entire Dropbox account into Google Drive, checking every file." (body-lg, Bark), then two buttons: "Read the setup guide" (primary) and "See what doesn't transfer" (secondary, honesty as a feature). Right column: diorama image (§9). Trademark notice in the footer. |
| **Social avatar** | `mark.svg` centred on an Oat square, disc at 80% of the width. Export 400×400 and 800×800. |
| **Social banner** | 1500×500, Oat ground. Diorama image right-aligned (60%). Left: "Slow is fine. Lost is not." in Bitter 700 Peat. No third-party marks. |
| **OG / share card (1200×630)** | Oat ground, 64 px margins. `logo.svg` top-left at 56 px height. Headline in Bitter 700 64 px Peat: "Every file carried across. Every file checked." Descriptor 28 px Bark. A Lantern bar 8 px tall along the bottom edge. |
| **Favicon / app icon** | `mark.svg` as SVG favicon. PNG fallbacks 16, 32, 180 (apple-touch, on an Oat rounded square with 12% padding), 192 and 512 (maskable: disc at 72% within the safe zone on Oat). |
| **Email header** | 600 px wide, Linen, `logo.svg` at 28 px height left, 1 px Drystone rule below. Body Source Sans 3 / Arial fallback 17 px. Footer carries the trademark notice. |
| **Slide title** | 16:9, Oat ground, diorama image right half. Title in Bitter 700 56 px, subtitle in Source Sans 3 28 px Bark. Mark 48 px bottom-left. Content slides: Linen with a Saddle 6 px left rule. |
| **Status report (`_Migration status.txt`)** | This is the product's main "screen" for non-technical owners. Plain text, ≤ 80 columns, readable in the Drive mobile previewer. First line `PACKHORSE STATUS REPORT`. Second line: one status word in capitals (COPYING, PAUSED, COMPLETE, FINISHED WITH PROBLEMS) followed by one plain sentence. Use "copied and checked" consistently. Keep the "If 'Last updated' is more than 30 minutes old…" line, which is a helpful honesty cue. |
| **Terminal output** | No ASCII-art banner (it breaks narrow terminals and screen readers). The first log line may read `Packhorse (dbx2gdrive 1.0.0): copying from Dropbox to Google Drive`. Step prompts in the installer keep the "Step 1 of 2" pattern. Exit-code meanings are documented in the README table. |
| **systemd unit description** | `Description=Packhorse: copy Dropbox to Google Drive` (recommendation only). |
| **README badge / header** | `logo.svg` at 48 px height, then the descriptor line, then the trademark notice at the end of the README. |
| **Press / portfolio kit** | `brand/logo/*`, the diorama image, the 30- and 100-word pitches, the boilerplate, and the "not affiliated" notice. No screenshots that show the third-party logos prominently. |

---

## 12. Accessibility and inclusion

- **Plain language.** Target a US grade 7–8 reading level (Flesch–Kincaid) for setup guides and every CLI or status message. Define technical words on first use ("OAuth client: the key that lets this tool sign in to Google Drive").
- **WCAG 2.2 AA minimum** for all web surfaces. All recommended text pairs above are AA or better, and body text is AAA.
- **Focus states.** A 3 px Lantern outline with 2 px offset, *plus* a 1 px Saddle inner ring, so focus meets 3:1 on both Oat (Saddle 8.58:1) and Night (Lantern 6.62:1). Never remove outlines.
- **Target size.** Interactive targets at least 44×44 px (exceeds WCAG 2.2 2.5.8's 24×24 minimum). Buttons are 48 px tall.
- **Copy-friendly commands.** Every command has a labelled "Copy" button, and commands are never images. Screen readers announce "Copied".
- **Status without colour.** Words and glyphs always accompany colour (§6).
- **Terminal and screen readers.** No spinners that redraw lines endlessly in non-TTY output. Log lines are complete sentences. No box-drawing art.
- **Captions and transcripts** for any video walkthrough. Alt text for every diorama ("A felt packhorse crossing a stone bridge at dawn").
- **Inclusive language.** "You" and "the account owner", never "the user" in public copy. Don't assume gender, technical skill or age. Avoid "simple"/"just" ("just run…") in setup steps that take real effort.
- **Low bandwidth.** Docs pages under 500 KB excluding the hero image. Images in AVIF/WebP with explicit sizes. Fonts subset to the languages used.
- **Honesty as accessibility.** Limits (daily cap, 7-day sign-in, what doesn't transfer) appear before setup, not after.

---

## 13. Governance

- **Owner.** Galinsky Labs (product owner of the Dropbox-To-Drive-Migrator repository).
- **Source of truth.** `brand/BRAND_BOOK.md` (this file). Tokens in `brand/brand.json` must match it and validate against the [Brand Forge schema](https://github.com/Galinsky-Labs/Brand-Forge/blob/main/schema/brand.schema.json).
- **File locations.** `brand/logo/logo.svg` (lockup, light backgrounds), `brand/logo/mark.svg` (symbol, 16 px+), `brand/logo/logo-mono.svg` (single colour via `currentColor`), `brand/RESEARCH.md` (evidence and sources).
- **Requesting changes.** Open an issue or pull request in this repo labelled `brand`. State the change, the reason and the evidence. Changes to name, logo or palette need owner sign-off. Copy rewrites can be made by any maintainer if they follow §4.
- **Before public launch (required).** (1) Run a knockout trademark search for PACKHORSE in classes 9 and 42 (USPTO, UKIPO, EUIPO). (2) Open and re-read the Dropbox and Google branding pages cited in RESEARCH §4 to confirm the current wording. (3) Add the trademark notice to the README and the site.
- **Versioning.** Semantic: major = name, logo or palette change; minor = new applications or tokens; patch = wording fixes. Record changes in the commit message. Update `version` in `brand.json` and the header of this file.
- **Review.** Re-check the competitor table and the third-party brand guidelines every 12 months, or whenever Dropbox or Google change their developer branding rules.

## Implementation log

**2026-11-28: brand applied to the repository (owner approved all recommendations).**

Applied:
- **Name and notice (§0).** The product is presented as Packhorse in the README, `--help` text, `--version` output (`Packhorse (dbx2gdrive 1.0.0)`), package description, installer and status report. The command, package and module names stay `dbx2gdrive`. The full non-affiliation and trademark notice (including the Google Drive attribution) is at the end of the README and in the `--help` epilog.
- **Descriptor and tagline (§0, §3).** Under the README logo and in `--help`.
- **Copy rewrites 1–10 (§4).** All ten applied in `cli.py`, `drive_dest.py`, `dropbox_source.py`, `status.py` and `retry.py`, with the tests that assert them updated. The same voice rules were applied to nearby messages (other pause messages, the daily-limit messages, the end-of-run summary, sign-in prompts, skip reasons, help text): "paused", "Nothing has been lost", "copied and checked", no " - " hyphen-dashes, thousands separators and plurals in counts. In service mode, the Google sign-in message tells you to restart the service instead of running `migrate` again.
- **Status report (§11).** First line `PACKHORSE STATUS REPORT: copying from Dropbox to Google Drive`. Second line is one status word in capitals (COPYING, PAUSED, COMPLETE, FINISHED WITH PROBLEMS) and a plain sentence. Lines wrap at 80 columns. The "If 'Last updated' is more than 30 minutes old…" line is kept. The time-left estimate names Google's daily upload cap (about 750 GB). File name `_Migration status.txt` unchanged.
- **Terminal output (§11).** `migrate` first logs `Packhorse (dbx2gdrive 1.0.0): copying from Dropbox to Google Drive`. No ASCII-art banner. Installer keeps "Step 1 of 2".
- **systemd unit (§11).** `Description=Packhorse: copy Dropbox to Google Drive` in `deploy/install-vm.sh`.
- **README (§3, §4, §11, §12).** `logo.svg` at 48 px height, with `logo/logo-reversed.svg` (the mono lockup in Parchment, per §5) for dark mode, then the descriptor line and tagline. A "Before you start: what to expect" section puts the limits (daily cap, what doesn't transfer, copy not sync, 7-day sign-in) before setup. Naming guidance for users' own app registrations (§0). "Dropbox" and "Google Drive" written in full. "Simple"/"just" removed from setup steps.
- **Social images (§11).** `social/og-card.png` (1200×630) and `social/avatar-400.png` / `social/avatar-800.png`, rendered from the supplied SVGs with Bitter and Source Sans 3 (OFL, from @fontsource; fonts are not committed).
- **Tokens.** `brand.json` promise now says "both services", matching §1.

Not applicable (no web surface in this repo, so nothing to change): colour tokens and CSS (§6), web typography and self-hosted fonts (§7), layout, components, motion, focus rings and target sizes (§8, §12), data visualisation (§10), favicon/app-icon PNGs, landing page, email and slide templates (§11). Apply them when a docs site or web status page is built.

Still to do (needs the owner or legal):
- Knockout trademark search for PACKHORSE in classes 9 and 42 (USPTO, UKIPO, EUIPO) before public launch (§13).
- Re-read the Dropbox and Google branding pages cited in RESEARCH §4 to confirm the notice wording (§13).
- Optional repository rename to a brand-led name, keeping `dbx2gdrive` as the command (§0).
- Upload `social/og-card.png` as the GitHub repository's social preview image (repository Settings → General → Social preview).
- Render service name `dropbox-to-drive-migrator` in `render.yaml` left unchanged; renaming it changes the hosting account.
- Diorama imagery (§9) has not been commissioned.
