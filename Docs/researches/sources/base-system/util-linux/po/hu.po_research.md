# Research: sources/base-system/util-linux/po/hu.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/hu.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/hu.po/chunk-7c0e2de23cd9-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/hu.po/chunk-7c0e2de23cd9-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/hu.po/chunk-7c0e2de23cd9-00003-of-00004_research.md` |
| 4 | 786432-935947 | `Docs/researches/chunks/sources/base-system/util-linux/po/hu.po/chunk-7c0e2de23cd9-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7c0e2de23cd9-00001-of-00004`

## `sources/base-system/util-linux/po/hu.po` (CHUNK `chunk-7c0e2de23cd9-00001-of-00004`)

### Purpose
Hungarian gettext catalog (`hu.po`) for `util-linux`.  
This chunk maps English `msgid` UI/CLI strings to Hungarian `msgstr` across many tools (`fdisk`, `cfdisk`, `sfdisk`, `mkswap`, `mkfs.*`, `mount`/`umount`, `login-utils`, etc.).

### Important symbols / configuration
- PO header metadata:
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2010-07-02` (very old vs template date)
  - `Language: hu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Core PO mechanics visible:
  - `msgid` / `msgstr`
  - `#, c-format` for printf-style placeholders
  - `#, fuzzy` marks uncertain/stale translations
  - source references like `#: disk-utils/fdisk.c:...`
- Pluralized entries exist (`msgid` + `msgid_plural` + `msgstr[0/1]`), critical for grammatical correctness and count-dependent output.

### Dependencies
- Build/runtime i18n stack: gettext tooling (`xgettext`/`msgmerge`/`msgfmt`) and runtime locale loading (libintl/gettext behavior).
- Tight coupling to source format strings in many C files; specifiers like `%s`, `%ju`, `%<PRIu64>`, `%zu`, etc. must stay compatible in translation.

### Integration role
This file is a cross-cutting UX layer for util-linux commands.  
At runtime, Hungarian users see these messages in interactive/destructive workflows (partitioning, filesystem checks, swap setup, mount/login), so translation quality directly affects operator decisions.

### Risks observed in this chunk
- **Staleness risk:** revision date is far older than template date; many new strings appear untranslated (`msgstr ""`) or fuzzy.
- **Safety/clarity risk:** fuzzy/legacy wording on disk-management prompts can mislead in high-impact operations.
- **Format-string risk:** any placeholder mismatch in translated `c-format` messages can break output or cause runtime formatting issues.
- **Prompt semantics risk:** yes/no and interactive prompts must remain consistent with parser expectations and user intent.

### Study notes for continuation
- Audit remaining chunks for:
  - untranslated/fuzzy density by subsystem (`fdisk/sfdisk/mount/login`)
  - placeholder parity (`msgid` vs `msgstr`) including `PRI*` macros
  - plural-form correctness and completeness
  - critical confirmation prompts (“write to disk”, “remove signature”, destructive warnings)
- Prioritize high-risk command families first (partitioning, swap, mount).

### Chunk 2: `chunk-7c0e2de23cd9-00002-of-00004`

## `sources/base-system/util-linux/po/hu.po` (chunk `262144-524288`)
### Purpose
Hungarian localization data for util-linux CLI tools. This chunk is heavily focused on user-facing strings for authentication/session tools (`login`, `su`, `sulogin`, `newgrp`), filesystem/device tools (`blkid`, `findmnt`, `lsblk`, `wipefs`, `fstrim`, `blkdiscard`, `blkzone`), scheduling/process tools (`chrt`, `taskset`, `ionice`, `uclampset`), and diagnostics/logging (`dmesg`, `logger`, `lsfd`, `lslocks`, `hwclock`, etc.).

### Important symbols/configuration in this chunk
- `msgid` / `msgstr`: source English vs Hungarian translation.
- `#, c-format`: format-string entries requiring exact placeholder compatibility (`%s`, `%d`, `%<PRI...>`, etc.).
- `#, fuzzy`: translation flagged as uncertain/outdated; many entries in this chunk are fuzzy.
- `msgid_plural` + `msgstr[0]/[1]`: plural handling entries appear and some are still empty.
- Source references like `#: login-utils/login.c:...` map each string to code locations, useful for auditing behavior by command/module.
- Translator notes (`TRANSLATORS:`) indicate formatting constraints and semantic context.

### Dependencies
- GNU gettext toolchain conventions (`.po` source, compiled `.mo` at build/install time).
- Runtime use via util-linux binaries calling gettext-enabled message paths.
- Strong coupling to upstream C source option/help text and error paths; when source strings change, this file must be updated/revalidated.

### Integration role
- Provides localized help/usage/error output across a large surface of util-linux commands.
- Affects operational clarity in sensitive flows (login/auth failures, privilege/session handling, destructive storage operations).
- Serves both interactive UX and script-facing text output for Hungarian locale users.

### Risks observed in this chunk
- High `fuzzy` density suggests stale or machine-carried translations likely needing human review.
- Multiple empty `msgstr` (including plural slots) imply fallback-to-English or incomplete localization.
- Format-string safety risk: any mismatch in placeholders/order/type can cause runtime formatting errors or incorrect output.
- Semantic risk in security/destructive commands: misleading translation of options like `--force`, `--no-pty`, `--all`, `--dry-run`, etc. could cause operator mistakes.

### Study notes
- Prioritize QA by severity:
  1. `c-format` + `fuzzy` entries.
  2. Security/authentication and destructive-storage command messages.
  3. Usage/help blocks where option semantics must stay precise.
- Run `msgfmt --check` and format-placeholder validation during CI for this locale file.
- Use source refs in this chunk to review command behavior alongside translation intent, especially for `login-utils/*`, `sys-utils/*`, and `misc-utils/*` help/error paths.

### Chunk 3: `chunk-7c0e2de23cd9-00003-of-00004`

## `sources/base-system/util-linux/po/hu.po` (CHUNK `chunk-7c0e2de23cd9-00003-of-00004`)

### Purpose
Hungarian gettext catalog entries for a large slice of util-linux user-facing strings, mainly from `sys-utils/*`, `term-utils/*`, and `text-utils/*`. This chunk captures CLI help text, status/error diagnostics, and interactive prompts.

### Important symbols/configuration observed
- Gettext structure: `msgid` (source English), `msgstr` (Hungarian), translator flags like `#, fuzzy`, and source anchors like `#: sys-utils/mount.c:...`.
- Many format-sensitive entries:
  - `c-format` and printf tokens (`%s`, `%d`, `%ju`, `%<PRIu64>`, plural forms).
  - Pluralized blocks via `msgid`/`msgid_plural`.
- High-density modules in this chunk:
  - `hwclock-rtc`, `ipcmk/ipcrm/ipcs/lsipc/ipcutils`
  - `irqtop/lsirq`, `losetup`, `lscpu*`, `lsmem`, `lsns`
  - `mount/umount/mountpoint`, `nsenter/unshare`
  - `setpriv` (+ landlock), `setarch`, `swapon/swapoff`, `zramctl`
  - `agetty`, `script/scriptreplay/scriptlive`, `mesg/write/wall`
  - `column/hexdump/more/pg/rev/ul/col*`
- Many new/extended options appear in help text (JSON output flags, namespace features, Landlock, id-mapped mount options, etc.).

### Dependencies and coupling
- Depends on util-linux source string stability; any upstream `msgid` changes invalidate translations.
- Tied to gettext/libintl workflow and `.po` compile pipeline (`msgfmt`).
- Strongly coupled to kernel-facing tooling semantics (RTC ioctls, namespaces, cgroups, mount API, seccomp/Landlock wording).

### Integration role
This file is the localization layer between util-linux binaries and Hungarian users. It affects:
- UX clarity of help/usage output.
- Interpretability of failure messages for operational/system-admin tasks.
- Script/operator comprehension where messages are manually inspected.

### Risks in this chunk
- Many `msgstr ""` (untranslated) and `fuzzy` entries: incomplete or stale localization.
- Format-string drift risk in translated entries (placeholder type/order mismatch can break runtime output).
- Potential semantic drift in security-critical text (`setpriv`, `nsenter`, `unshare`, `mount`, `swapon`) if old wording is retained.
- Deprecated/legacy `#~` entries indicate churn; easy to keep obsolete strings around while missing newer options.

### Study notes
- This chunk is a good map of util-linux feature surface growth: namespaces, IPC, virtualization, JSON/table outputs, and modern kernel interfaces.
- For QA, prioritize:
  1. `c-format`/plural correctness checks.
  2. Non-empty translation completion for help/error paths.
  3. High-impact commands (`mount`, `umount`, `setpriv`, `nsenter`, `unshare`, `swapon`, `losetup`).
- Source references in each entry (`file:line`) make targeted validation against upstream code straightforward.

### Chunk 4: `chunk-7c0e2de23cd9-00004-of-00004`

## CHUNK Notes: `sources/base-system/util-linux/po/hu.po` (bytes 786432–935947)

### Purpose
This chunk is a Hungarian gettext catalog segment for `util-linux` user-facing strings (errors, usage, warnings, prompts).  
It is heavily dominated by **obsolete entries** (`#~`) and many **fuzzy** markers, indicating legacy or not-fully-reviewed translations.

### Important symbols / configuration
- `msgid` / `msgstr`: source English string and Hungarian translation.
- `#~`: obsolete/deactivated translation entries kept for history.
- `#, fuzzy`: translation needs review; may be inaccurate/outdated.
- C format tokens are frequent and critical: `%s`, `%d`, `%ld`, `%llu`, `%zu`, `%m`, positional `%1$s`.
- Contains many CLI usage/help blocks and operational warnings for tools like `mount`, `umount`, `fdisk`, `sfdisk`, `cfdisk`, `hwclock`, `login`, `shutdown`, `losetup`, etc.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale loading.
- Upstream util-linux binaries that emit these `msgid`s.
- Shell/OS command vocabulary embedded in messages (`partprobe`, `kpartx`, `dmesg`, `/etc/fstab`, `/dev/*`).

### Integration role
- Provides localized UX for Hungarian users across many util-linux utilities.
- This specific chunk appears to be mostly archival compatibility/history content due to many obsolete entries, rather than clearly active catalog surface.

### Risks
- **Placeholder mismatch risk** (format specifiers/ordering) can cause runtime formatting issues.
- **Fuzzy + obsolete density** suggests stale terminology and inconsistent quality.
- High-impact domains (partitioning/mount/login/shutdown) mean mistranslation can mislead operational decisions.
- Multi-line help text and command examples are fragile; accidental edits can break readability or correctness.

### Study notes
- Prioritize audit of non-obsolete, non-fuzzy entries first (outside/adjacent chunks if needed).
- Validate formatter safety (`msgfmt --check-format`) and placeholder parity.
- Review terminology consistency for storage/admin terms (partition, mount, bootable, geometry, sector/cylinder).
- Treat command names/paths/options as immutable tokens during translation review.
