# Research: brand for `dbx2gdrive` (recommended brand name: Packhorse)

Prepared November 2026 for Galinsky Labs to the [Brand Forge Standard](https://github.com/Galinsky-Labs/Brand-Forge/blob/main/STANDARD.md).

**How this was researched.** Product facts come from this repository (`README.md`, `src/dbx2gdrive/*.py`, `deploy/`, `render.yaml`, `pyproject.toml`) at commit `4f73bdc`. Market, competitor and legal facts come from web searches made on 2026-11-28. The research environment could not open web pages directly; every external claim below comes from search-engine summaries of the linked pages. Before any public launch, open each link and confirm the quoted wording, especially the legal sources in section 4.

---

## 1. Product truth (from the repo)

**What it does.** `dbx2gdrive` is a Python 3.10+ command-line tool (v1.0.0 in `pyproject.toml`) that "copies **everything** in a Dropbox account into Google Drive" (README). It keeps the folder structure, including empty folders, shared folders the user has added, and team folders.

**How it works, as the code shows:**

| Claim | Where in the repo |
|---|---|
| Streams each file from Dropbox to Drive in 16 MB pieces held in memory. Nothing is written to disk except the progress database. | README "Streams; never stores"; `drive_dest.py` `CHUNK_SIZE = 16 * 1024 * 1024` |
| Resumable: records progress per file in SQLite or Postgres. Re-running the same command picks up where it left off. | `state.py`, README "Resumable" |
| Incremental: a re-run copies new files and updates the Drive copy of changed files. | README "Incremental" |
| Verified on both ends: checks the Dropbox `content_hash` as the bytes stream through, *before* Drive is told the upload is complete, then checks the MD5 that Drive reports. A mismatch is retried and never recorded as done. | `stream.py` ("Dropbox content hash mismatch"), `drive_dest.py` ("Drive checksum mismatch after upload") |
| Parallel transfers (`--workers`, default 4, or 2 on machines with under 1.5 GB of memory). | `cli.py` |
| Waits out network outages instead of failing every queued file. | `retry.py` `wait_for_network` (the latest commit) |
| Service mode waits out Google's ~750 GB/day upload limit and retries failures. | `cli.py` `cmd_migrate`, `drive_dest.py` `WAIT_REASONS` |
| Exports Dropbox Paper and other cloud-only files (for example to `.md`/`.docx`) instead of dropping them. | README "Faithful" |
| Keeps original modification times. | README |
| Writes a plain-text progress report, `_Migration status.txt`, into the destination Drive folder, so progress can be checked without logging into the server. | `status.py` |
| It is a copy, not a sync: nothing is ever deleted from either side. | README "Things to know" |
| Does **not** transfer sharing permissions, comments, version history or links. | README "Things to know" |
| Deploy options: a one-line installer for a free-tier Google Cloud `e2-micro` VM (systemd service), or a Render background worker using Postgres. | `deploy/install-vm.sh`, `render.yaml` |

**The interface.** There is no web UI. Users see four surfaces:

1. CLI help text and messages (`cli.py`, `auth.py`).
2. The installer's step prompts (`install-vm.sh`: "Step 1 of 2: connect Dropbox (read-only)").
3. Log lines (`migrator.py`, `retry.py`).
4. `_Migration status.txt` in Google Drive. For a non-technical owner this is the closest thing to a dashboard.

**Setup burden.** Users must register their own Dropbox app and Google OAuth client. The README says this takes "about 5 minutes" and is free. In Google's *Testing* mode the sign-in expires after 7 days, and the tool explains how to recover.

**Stage.** v1.0.0. The repository is private. No public users, customers or metrics are documented, so none are claimed anywhere in this brand.

**Single strongest benefit.** *A copy you can trust without checking it yourself.* The tool proves each file on both ends and keeps working through limits and outages until the job is finished. Section 3 shows that the usual free alternative, rclone, cannot compare hashes between these two services and falls back to comparing sizes.

---

## 2. Audience

### Primary: individuals and families with a large personal Dropbox moving to Google Drive

- **Evidence of the need.** A SQLServerCentral blog post describes moving "almost a TB" from Dropbox to Google Drive with rclone, chosen to avoid downloading everything locally first ([SQLServerCentral](https://www.sqlservercentral.com/blogs/finally-cleaning-up-dropbox-moving-almost-a-tb-to-google-drive-with-rclone)). A MultCloud tutorial cites a Reddit user with 1.5 TB to move who was stuck at 100–400 kbps doing it by hand ([MultCloud tutorial](https://multcloud.com/tutorials/move-files-from-dropbox-to-google-drive-4125.html)). Many how-to guides exist for this exact move ([Zapier](https://www.zapier.com/blog/migrate-from-dropbox-to-google-drive), [New Atlas](https://newatlas.com/computers/migrate-dropbox-google-drive-photos/?amp=true), [Cloudwards](https://www.cloudwards.net/?p=48968)).
- **Why they move.** Mostly price and consolidation. A 2026 comparison lists Dropbox Plus 2 TB at $11.99/month against Google One 2 TB at $9.99/month ([Internxt blog](https://blog.internxt.com/dropbox-pricing/)). IT Pro asked "Is it time to drop Dropbox?" after a price rise ([IT Pro](https://www.itpro.com/cloud/33995/is-it-time-to-drop-dropbox)). Sources disagree on exact current prices, and we found no data on how many people switch. Price is therefore treated as a likely motive, not a measured trend.
- **What they value.** Not losing anything: family photos, scanned documents, years of work. They want the job finished without babysitting a laptop.
- **What they fear.** Silent data loss. A tool that deletes things: guides warn that rclone `move` deletes from Dropbox and `sync` can delete Drive files ([SQLServerCentral](https://www.sqlservercentral.com/?p=4866416)). Surprise bills. Handing passwords to an unknown website.
- **What they already use.** Google One, the Drive and Dropbox desktop apps, and possibly a web service such as MultCloud.
- **Accessibility and context.** Many people with decades of files are older adults. Setup happens in a browser and a terminal (including the VM's browser-based SSH window). Then they wait for days and check progress from Drive on a phone. Plain language, large readable type and a status file that reads well on a phone matter more than visual flair.

### Secondary: small businesses on Dropbox Business moving to Google Workspace, without an IT department

- **Gap.** Google now has a native Dropbox migration tool. It was in open beta in November 2025 and generally available by January 2026 ([Workspace Updates Nov 2025](https://workspaceupdates.googleblog.com/2025/11/migrate-files-from-dropbox-to-google-drive.html), [Workspace Updates Jan 2026](https://workspaceupdates.googleblog.com/2026/01/migrate-files-dropbox-to-google-drive.html)). However, a Workspace super administrator must run it and a Dropbox Team Administrator must connect the account ([Google Help](https://support.google.com/a/answer/16681359)). There are also caps per migration ([9to5Google](https://9to5google.com/2025/11/12/google-docs-dropbox-migration-tool/), [Google Help: what's migrated](https://knowledge.workspace.google.com/admin/migrate/whats-migrated-in-a-dropbox-file-migration)). It does not serve personal accounts. A small team that has an admin may well be better served by Google's tool, and the brand should say so honestly.
- **Where `dbx2gdrive` fits.** One person's Dropbox Business member folder plus team space (`--home-only` switches the team space off), copied into My Drive or a shared drive (`--shared-drive-id`).

### Tertiary: the "technical helper"

These are freelance IT consultants and the family member who "knows computers", running the migration for someone else. They are comfortable with a terminal and value the free-tier VM recipe, `auth export`/`import`, exit codes and the Postgres option. They are the people most likely to find and recommend the tool. The rclone forum shows this group already trying to work out how to verify Dropbox→Drive copies ([rclone forum](https://forum.rclone.org/t/how-to-compare-md5sum-hashes-after-copying-files-from-dropbox-to-google-drive/7457), [rclone forum 2025](https://forum.rclone.org/t/how-to-compare-files-between-dropbox-and-google-drive/50574)).

---

## 3. Category and competitors

| Product | What it is / positioning | Pricing signal | Verification and safety | Visual / tone (as observed in search listings) |
|---|---|---|---|---|
| **Google Workspace Data Migration (Dropbox)** | Native admin-console migration for Workspace. Copies files, folders and permissions ([Google Help](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account?hl=en)) | Included with Workspace editions | Live progress counts and exportable reports ([Workspace Updates](https://workspaceupdates.googleblog.com/2025/11/migrate-files-from-dropbox-to-google-drive.html)) | Google Material: white, Google blue, neutral admin tone |
| **rclone** | Free open-source CLI for many cloud backends | Free | Dropbox and Drive share no hash type, so `--checksum` "falls back to --size-only". Users verify with a slow `--download` byte comparison ([rclone forum](https://forum.rclone.org/t/how-to-compare-md5sum-hashes-after-copying-files-from-dropbox-to-google-drive/7457), [rclone forum](https://forum.rclone.org/t/how-to-compare-files-between-dropbox-and-google-drive/50574)) | Terse developer docs. GUI wrappers exist ([RcloneView](https://rcloneview.com/support/tutorials/dropbox-to-google-drive)) |
| **MultCloud** | Web service for cloud-to-cloud transfer and sync | About $19.99/month for 100 GB of traffic on its price page. Third-party figures conflict ([MultCloud price](https://multcloud.com/price), [Cloudwards review](https://www.cloudwards.net/multcloud-review)) | Vendor claims. Data flows through their service | Bright blue SaaS look, many SEO tutorials, upbeat "easy" tone |
| **Mover by Files.com** | One-time migration service. Personal and business Dropbox → Drive ([Mover](https://mover.files.com/migrate/dropbox-to-google-drive)) | "As low as $0.15/GB" on a 10 TB pack. Free dry run ([Mover](https://mover.files.com/migrate/dropbox-to-google-drive)) | Vendor-run | Corporate B2B, enterprise migration language |
| **Microsoft Mover (legacy)** | Microsoft-owned migration service, now retired for admin migrations. Web app unavailable to individuals after 31 Oct 2024. Dropbox→Microsoft moves now go through Migration Manager ([Microsoft Learn](https://learn.microsoft.com/sharepointmigration)) | n/a | n/a | n/a. Shows that the consumer migration gap was abandoned by a big player |
| **CloudFuze** | Paid tool plus managed service for Dropbox → Google Workspace, aimed at business ([CloudFuze](https://www.cloudfuze.com/dropbox-business-gsuite-migration/)) | Quote-based | Vendor claims "without data loss" (unverified) | Enterprise blue, partner badges, IT-admin tone |
| **Movebot (Couchdrop)** | Web migration service for personal and business accounts, with a pre-migration scan ([Movebot blog](https://movebot.io/blog/moving-between-dropbox-and-google-drive)) | About $0.75/GB pay-as-you-go per directory listings ([Capterra](https://www.capterra.com/p/235594/Movebot/)) | Vendor-run | Friendly-robot SaaS, bright colours |
| **Wondershare InClowdz** | Desktop app to move or sync between clouds ([Wondershare](https://drfone.wondershare.com/cloud-transfer/transfer-dropbox-to-google-drive.html)) | Subscription for some features | Vendor claims | Consumer-software gradients, "in a few clicks" |
| **Portage (macOS app)** | Mac app for moving large media between cloud and drives, "rclone powered", checksum-verified, in beta ([heyportage](https://heyportage.pages.dev/)) | Free during beta | Checksums (vendor claim) | Mac-native, creative-pro tone |
| **Manual download/upload** | Drag and drop through your own computer | Free | None. Impractical at TB scale ([MultCloud tutorial](https://multcloud.com/tutorials/export-dropbox-to-google-drive.amp.html)) | n/a |

### Category clichés to avoid

- **Cloud-and-arrow icons and blue gradients.** Nearly every cross-cloud tool uses a blue cloud, two clouds or an arrow between logos.
- **Putting the two services' logos side by side** as the brand. This is also legally risky (section 4).
- **"Seamless", "in a few clicks", "lightning fast", "zero downtime".** Speed claims are especially wrong here: Google caps uploads at 750 GB per user per day ([Google Workspace Help](https://support.google.com/a/answer/172541)). A 3 TB account takes at least four days whatever the tool.
- **Dark "data-centre" imagery:** server racks, glowing streams, circuit boards.
- **Enterprise "migration partner" language** aimed at CIOs.

### Ownable gap

Paid services sell **speed and convenience** to businesses. rclone offers **power** to technical users. Google's native tool offers **admin control** to Workspace admins. Nobody owns **careful, verified, unhurried carrying for ordinary people's whole archives**, delivered with honest limits and plain language. Most competitors avoid talking about the 750 GB/day cap. This brand embraces it: slow is fine, lost is not.

---

## 4. Name, trademark, cultural and legal checks

### 4.1 The two third-party marks

**Dropbox.** Dropbox's guidelines (as summarised in search results) say developers may use the Dropbox name and logo only to identify or direct users to a Dropbox integration. Any other use needs written approval from brand@dropbox.com ([Dropbox branding](https://dropbox.com/branding), [Dropbox developer branding guide](https://www.dropbox.com/developers/reference/branding-guide)). The guidelines also say:

- An app name must not confuse users into thinking it is affiliated with Dropbox.
- An older version of the guide said an app's name cannot begin with "drop" or sound or look similar to Dropbox ([archived copy](https://qnapclub.es/history/www.dropbox.com/developers/reference/branding-guide.html)).
- "for Dropbox" should be used only when it is needed to distinguish a Dropbox-specific app.
- "works with Dropbox" or "compatible with Dropbox" is fine if true.
- Do not use the Dropbox brand repeatedly or prominently in marketing.
- Do not imitate the look and feel of Dropbox products.
- Do not register confusingly similar marks ([Dropbox branding](https://www.dropbox.com/en_GB/branding), [Dropbox design standards](https://designstandards.dropbox.com/use-brand-guidelines)).

Dropbox's blue is commonly listed as #0061FE or #0061FF ([colorfyi](https://colorfyi.com/brands/dropbox/)).

**Google Drive.** Google's Drive branding page (as summarised in search results) says:

- Refer to Google Drive by its full name in an app (for example "Save to Google Drive").
- Give attribution when using the marks in an app title or description: "Google Drive is a trademark of Google Inc. Use of this trademark is subject to Google Permissions." ([Google Drive branding](https://developers.google.com/drive/branding))

Google's general API guidance says an app, product or company name should be "wholly your own" and must not use Google product names as part of it. You may name a Google product only to accurately say that you integrate with it ([Google Brand Resource Center: APIs](https://about.google/brand-resource-center/guidance/apis)). OAuth verification guidance also says an app name should not include Google product names ([Google Cloud Help](https://support.google.com/cloud/answer/13804963)). The Drive logo uses green, yellow and blues (for example #1FA463, #FFD04B, #4688F4) ([Brand Palettes](https://brandpalettes.com/google-drive-colors/)).

**Consequences for this brand:**

1. The brand name must be wholly our own. It must contain neither "Dropbox", "Drop-" nor "Google"/"Drive", and it must not be presented as "X for Dropbox" or "X for Google Drive".
2. Dropbox and Google Drive appear only in **nominative, descriptive text** set in body type, never in the logo. For example: "Copies an entire Dropbox account into Google Drive."
3. No Dropbox or Google logos, glyphs or colours appear in our marks, palettes or imagery. Our palette deliberately sits in warm browns, creams and amber, far from Dropbox blue and from Google's green/yellow/blue.
4. Use a standard non-affiliation and trademark notice on every public page.
5. Never use words that suggest endorsement: "official", "partner", "certified", "approved".
6. The README tells users to give their own Dropbox app and Google OAuth client "any name". The brand book adds guidance: do not put "Dropbox" or "Google" in those names, because both providers' rules discourage it.

### 4.2 The existing code name `dbx2gdrive`

The CLI and package name abbreviates both marks. "dbx" is also a registered audio trademark (DBX, Reg. No. 1320432, signal processing equipment) now under Harman ([Justia](https://trademarks.justia.com/734/66/dbx-73466634.html), [Wikipedia](https://en.wikipedia.org/wiki/Dbx_(company))). It is a different class of goods, so the conflict risk is low. Still, `dbx2gdrive` works best as a **technical command name, not a brand**. Per the brief, the code is not renamed. The repository name `Dropbox-To-Drive-Migrator` is descriptive and private. If the project is published, consider a repo name led by the brand (for example `packhorse`), with the CLI command kept for compatibility.

### 4.3 Candidate names screened

| Candidate | Finding | Verdict |
|---|---|---|
| Portage | Already used by a macOS cloud-transfer app that supports Google Drive and Dropbox ([heyportage](https://heyportage.pages.dev/)). Also Gentoo's package manager | Rejected: direct collision |
| Towpath | UK application UK00004298528 by Towpath Holdings for financial software, classes 9/36/41/42, filed Nov 2025 ([UK IPO journal](https://www.ipo.gov.uk/types/tm/t-os/t-tmj/tm-journals/2025-049/UK00004298528.html)) | Rejected: class 9 conflict |
| Carryall | No software product of that name surfaced in web and App Store search results (no single page to cite). Generic word, weak distinctiveness | Reserve |
| **Packhorse** | No software or file-transfer product named Packhorse found. The US PACKHORSE word marks found are cancelled (Reg. 2233179, 4132237, 4591137) or for unrelated goods such as sawhorses ([Justia list](https://trademarks.justia.com/751/23/packhorse-75123697.html), [Justia](https://trademarks.justia.com/777/60/packhorse-77760264.html), [Justia](https://trademark.justia.com/858/78/packhorse-85878640.html)). Similar marks: PAKHORSE (Reg. 4790211, registered) and a PACKHORSE SUPPLY application ([Justia](https://trademark.justia.com/981/23/packhorse-98123658.html)) | **Recommended**, subject to a USPTO TSDR/EUIPO/UKIPO knockout search in classes 9 and 42 before public launch |

**Why Packhorse fits.** A packhorse is "a horse used for carrying goods, freight, supplies" ([Dictionary.com](https://www.dictionary.com/browse/packhorse)), first recorded around 1500 ([Merriam-Webster](https://www.merriam-webster.com/thesaurus/packhorse)). In northern England, packhorse routes carried salt, coal and cloth over the Pennines and left narrow, single-arch stone "packhorse bridges" ([Wikipedia: Packhorse](https://en.wikipedia.org/wiki/Packhorse)). The image matches the product: it carries the whole load, steadily, over a long distance, a day's stage at a time (750 GB/day), and does not stop until it arrives. The name contains no "drop", box, cloud or drive.

**Cultural and language notes.**

- "Packhorse" can also mean a drudge who does heavy work. That is a mildly self-deprecating, honest fit for a tool that does the heavy lifting.
- The horse is a positive or neutral symbol across major markets.
- We found no unfortunate meanings for the compound in the main European languages. It is an English compound; translated products should keep the English name.
- Avoid images of overloaded or mistreated animals (an animal-welfare sensitivity).
- Colour: brown and cream read as craft, leather and paper in Western markets. Amber is a positive "lamp/attention" colour. Red is reserved for failures only.

### 4.4 Sector rules and claims

- **No endorsement claims.** See 4.1.
- **No speed or cost guarantees.** The README states Google's limit "about 750 GB per user per day" and Render egress costs of "about $0.15/GB". Repeat those limits, and do not promise times. Google documents the 750 GB limit for Workspace users ([Google Workspace Help](https://support.google.com/a/answer/172541)). We found no source confirming the same limit for personal Google accounts, so copy should say "Google's daily upload limit (about 750 GB)" rather than state it as a universal rule.
- **What does not transfer.** Sharing permissions, comments, version history and links do not transfer. Say so up front. Google's native tool *does* migrate permissions ([Google Help](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account?hl=en)), so be honest in comparisons.
- **Data protection.** Files pass only through the machine the user runs. Tokens are stored with `0600` permissions. These are true statements and may be used. Do not claim certifications.
- **Accessibility.** Any public site should meet WCAG 2.2 AA (EU Accessibility Act for consumer-facing services; ADA expectations in the US).

---

## 5. Strategic insight

People leaving Dropbox for Google Drive are not buying speed. Google's 750 GB/day limit makes every large move take days, whatever the tool. What they need is to stop worrying while it runs. The options split three ways: paid services that sell convenience by the gigabyte, Google's own tool that only a Workspace admin can run, and rclone, which cannot compare hashes between the two services and falls back to checking file sizes. None of them speaks to the person with a decade of family photos or client files who wants it all carried across and *proved*.

`dbx2gdrive` already behaves like a careful carrier. It checks every file on both ends, never deletes, waits out outages and daily limits, and leaves a plain-language status note in Drive. So the brand should be **Packhorse**: a warm, unhurried, trustworthy carrier with a name wholly its own. It uses Dropbox and Google Drive only as plain descriptions of where files come from and go to, and borrows nothing from their logos or colours.

---

## Sources

Product: this repository (`README.md`, `src/dbx2gdrive/`, `deploy/`, `render.yaml`, `pyproject.toml`).

- Dropbox: [Branding guidelines](https://dropbox.com/branding) · [en_GB](https://www.dropbox.com/en_GB/branding) · [Developer branding guide](https://www.dropbox.com/developers/reference/branding-guide) · [Older guide copy](https://qnapclub.es/history/www.dropbox.com/developers/reference/branding-guide.html) · [Design standards: use of brand](https://designstandards.dropbox.com/use-brand-guidelines) · [colorfyi Dropbox colours](https://colorfyi.com/brands/dropbox/)
- Google: [Drive branding](https://developers.google.com/drive/branding) · [Brand Resource Center: APIs](https://about.google/brand-resource-center/guidance/apis) · [Cloud OAuth naming guidance](https://support.google.com/cloud/answer/13804963) · [Brand Palettes: Drive colours](https://brandpalettes.com/google-drive-colors/) · [Workspace upload limits](https://support.google.com/a/answer/172541) · [Stanford UIT on the limit](https://uit.stanford.edu/service/gsuite/drive)
- Google Dropbox migration: [Help: migrate files from Dropbox](https://support.google.com/a/answer/16681359) · [Help: migrate (knowledge)](https://knowledge.workspace.google.com/admin/migrate/migrate-files-from-a-dropbox-account?hl=en) · [What's migrated](https://knowledge.workspace.google.com/admin/migrate/whats-migrated-in-a-dropbox-file-migration) · [Workspace Updates Nov 2025](https://workspaceupdates.googleblog.com/2025/11/migrate-files-from-dropbox-to-google-drive.html) · [Workspace Updates Jan 2026](https://workspaceupdates.googleblog.com/2026/01/migrate-files-dropbox-to-google-drive.html) · [9to5Google](https://9to5google.com/2025/11/12/google-docs-dropbox-migration-tool/)
- Competitors: [MultCloud price](https://multcloud.com/price) · [Cloudwards MultCloud review](https://www.cloudwards.net/multcloud-review) · [Mover by Files.com](https://mover.files.com/migrate/dropbox-to-google-drive) · [Microsoft SharePoint migration](https://learn.microsoft.com/sharepointmigration) · [CloudFuze](https://www.cloudfuze.com/dropbox-business-gsuite-migration/) · [Movebot blog](https://movebot.io/blog/moving-between-dropbox-and-google-drive) · [Movebot on Capterra](https://www.capterra.com/p/235594/Movebot/) · [Wondershare InClowdz guide](https://drfone.wondershare.com/cloud-transfer/transfer-dropbox-to-google-drive.html) · [Portage](https://heyportage.pages.dev/) · [RcloneView](https://rcloneview.com/support/tutorials/dropbox-to-google-drive)
- Audience evidence: [SQLServerCentral: ~1 TB with rclone](https://www.sqlservercentral.com/blogs/finally-cleaning-up-dropbox-moving-almost-a-tb-to-google-drive-with-rclone) · [MultCloud tutorial citing Reddit 1.5 TB](https://multcloud.com/tutorials/move-files-from-dropbox-to-google-drive-4125.html) · [rclone forum: hash comparison](https://forum.rclone.org/t/how-to-compare-md5sum-hashes-after-copying-files-from-dropbox-to-google-drive/7457) · [rclone forum 2025](https://forum.rclone.org/t/how-to-compare-files-between-dropbox-and-google-drive/50574) · [Zapier guide](https://www.zapier.com/blog/migrate-from-dropbox-to-google-drive) · [New Atlas](https://newatlas.com/computers/migrate-dropbox-google-drive-photos/?amp=true) · [Internxt Dropbox pricing 2026](https://blog.internxt.com/dropbox-pricing/) · [IT Pro](https://www.itpro.com/cloud/33995/is-it-time-to-drop-dropbox)
- Names: [Justia PACKHORSE 75123697](https://trademarks.justia.com/751/23/packhorse-75123697.html) · [Justia PACKHORSE 77760264](https://trademarks.justia.com/777/60/packhorse-77760264.html) · [Justia PACKHORSE 85878640](https://trademark.justia.com/858/78/packhorse-85878640.html) · [Justia PACKHORSE SUPPLY](https://trademark.justia.com/981/23/packhorse-98123658.html) · [UK IPO Towpath](https://www.ipo.gov.uk/types/tm/t-os/t-tmj/tm-journals/2025-049/UK00004298528.html) · [Justia DBX](https://trademarks.justia.com/734/66/dbx-73466634.html) · [Wikipedia: dbx](https://en.wikipedia.org/wiki/Dbx_(company)) · [Wikipedia: Packhorse](https://en.wikipedia.org/wiki/Packhorse) · [Dictionary.com](https://www.dictionary.com/browse/packhorse) · [Merriam-Webster](https://www.merriam-webster.com/thesaurus/packhorse)
- Fonts: [Bitter](https://fonts.google.com/specimen/Bitter) · [Source Sans 3](https://fonts.google.com/specimen/Source+Sans+3) · [IBM Plex Mono](https://fonts.google.com/specimen/IBM+Plex+Mono) (all SIL OFL 1.1)
