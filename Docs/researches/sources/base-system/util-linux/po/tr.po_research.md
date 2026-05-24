# Research: sources/base-system/util-linux/po/tr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/tr.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/tr.po/chunk-584469a6896b-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/tr.po/chunk-584469a6896b-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/tr.po/chunk-584469a6896b-00003-of-00004_research.md` |
| 4 | 786432-897446 | `Docs/researches/chunks/sources/base-system/util-linux/po/tr.po/chunk-584469a6896b-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-584469a6896b-00001-of-00004`

## `sources/base-system/util-linux/po/tr.po` (CHUNK `chunk-584469a6896b-00001-of-00004`)

### Purpose
- Turkish gettext catalog for util-linux user-facing strings.
- This chunk covers header metadata plus a large set of `msgid`/`msgstr` pairs for disk/filesystem tooling (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`, `mkfs*`, `fsck*`) and shared libs (`libfdisk`, `libmount`, common headers).

### Important symbols / configuration
- PO header fields:
  - `Project-Id-Version: util-linux 2.39-rc3`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2024-01-10`
  - `Language: tr`, `charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Translation mechanics present in chunk:
  - `#, c-format` format-checked strings.
  - `#, fuzzy` entries (needs human confirmation).
  - `msgid_plural` + `msgstr[0]/[1]` plural handling.
  - Source references `#: path:line` linking strings to C files.
- Scope includes both CLI help text and critical runtime errors/warnings (I/O errors, partition-table safety prompts, mount failures).

### Dependencies
- GNU gettext toolchain semantics (`msgid`, `msgstr`, plural forms, fuzzy markers).
- Strong coupling to util-linux source strings across many modules; any upstream `msgid` change requires merge/update.
- `c-format` entries depend on placeholder compatibility with C `printf` formats (`%s`, `%ju`, `%<PRIu64>`, positional `%1$s`, etc.).

### Integration role
- This file is part of localization build artifacts consumed by util-linux at runtime through locale selection.
- Affects operator UX directly for high-risk commands (partitioning, filesystem checks, swap/mount operations), including confirmation prompts and destructive-operation warnings.

### Risks
- `POT-Creation-Date` (2026) is newer than `PO-Revision-Date` (2024): likely translation lag.
- Multiple `fuzzy` entries indicate potentially outdated or unreviewed translations.
- Format-string mismatch risk in `c-format` entries can cause runtime formatting issues if placeholders diverge.
- Inconsistent terminology/typos in translated operational text can mislead users during destructive disk operations.

### Study notes
- Prioritize review of:
  - `#, fuzzy` entries.
  - Safety/confirmation prompts (`write`, `wipe`, `discard`, partition resize/delete).
  - `libmount` and `libfdisk` error paths where precision matters.
- Validation commands to run during localization QA:
  - `msgfmt --check --check-format tr.po`
  - `msgattrib --only-fuzzy tr.po` (to isolate review backlog).
- Since this is chunk 1/4, complete assessment needs remaining chunks for full-file consistency and untranslated-entry counts.

### Chunk 2: `chunk-584469a6896b-00002-of-00004`

## `sources/base-system/util-linux/po/tr.po` (CHUNK `00002/00004`)

### Purpose
Turkish (`tr`) gettext catalog entries for `util-linux`, mapping English `msgid` strings to Turkish `msgstr` for many tools/libraries.  
This chunk is heavily focused on runtime errors and `--help` text.

### Important Symbols / Configuration
- PO markers:
  - `#, c-format`: string contains `printf`-style format tokens.
  - `#, fuzzy`: translation may be outdated/needs review.
  - empty `msgstr ""`: untranslated entry.
- Source mapping comments like `#: login-utils/login.c:...` link each string to origin code.
- Translator directives appear in comments, e.g. do not translate classifier prefix `"e "`.

### What This Chunk Covers
- `libmount` mount/umount and hook diagnostics (`context_mount.c`, `context_umount.c`, idmap/loop/verity hooks).
- `login-utils` user/session/account tools: `chfn`, `chsh`, `login`, `su-common`, `sulogin`, `lslogins`, `newgrp`, `vipw`, `utmpdump`.
- `misc-utils` broad CLI surface: `blkid`, `findmnt`, `lsblk`, `lsfd`, `hardlink`, `kill`, `logger`, `wipefs`, `uuid*`, `fincore`, `getino`, `rename`, `pipesz`, etc.
- `schedutils` scheduling/affinity tools: `chrt`, `ionice`, `taskset`, `uclampset`, `coresched`.
- `sys-utils` device/block utilities: `blkdiscard`, `blkpr`, `blkzone`, `chcpu`.

### Dependencies / Integration Role
- Depends on GNU gettext workflow (`xgettext`/`msgmerge`/`msgfmt`) and runtime locale loading.
- Integrated across many binaries/libraries in util-linux; this file is a shared UX layer for Turkish output (errors, warnings, help, option descriptions).
- Strong coupling to source string stability: option renames or wording changes in C files drive PO churn.

### Risks Observed
- High number of `fuzzy` entries plus some untranslated `msgstr` implies inconsistent localization quality.
- `c-format` strings with `%s`, `%d`, `%m`, `%<PRI...>` are sensitive: placeholder mismatch can break formatting or fail validation.
- Security/operations wording risk:
  - destructive actions (`wipefs`, `blkdiscard`, `umount`, `su/login` auth paths),
  - policy/scheduler semantics (`chrt`, `uclampset`, `coresched`),
  - mount/verity/idmap errors.
- Mixed old/new phrasing suggests partial sync with upstream string updates.

### Study Notes
- Treat this chunk as a localization index to util-linux feature surface: it reveals many supported flags/options and newer kernel-facing functionality (pidfd, seccomp, zoned block devices, core scheduling, JSON/filter outputs).
- For follow-up review, prioritize:
  1. `fuzzy` + `c-format` entries,
  2. security/authentication and destructive-operation messages,
  3. untranslated help/error lines in widely used tools (`mount`, `login`, `lsblk`, `findmnt`, `kill`).

### Chunk 3: `chunk-584469a6896b-00003-of-00004`

## `sources/base-system/util-linux/po/tr.po` (CHUNK 3/4, partial)

- **Purpose**: Turkish gettext catalog for util-linux; maps English `msgid` strings to Turkish `msgstr` for CLI help text, diagnostics, status lines, and table labels.
- **Important symbols/configuration**:
  - `#:` source refs (e.g., `sys-utils/chmem.c:...`) link each string to producer code.
  - Flags like `#, c-format`, `#, fuzzy`, plural forms (`msgid_plural`, `msgstr[0/1]`) control formatting safety and translation maturity.
  - Heavy coverage of option/help surfaces for many tools (`chcpu`, `chmem`, `dmesg`, `eject`, `fallocate`, `flock`, `fstrim`, `hwclock`, `ipc*`, `irqtop/lsirq`, `lscpu/lsmem/lsns`, `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, etc.).
  - Format placeholders include modern macros (`%<PRId64>`, `%<PRIu64>`, `%zu`, `%jx`) that must stay structurally exact.
- **Dependencies**:
  - GNU gettext toolchain (`po` parsing/compilation, runtime locale loading).
  - util-linux binaries and their option schemas (translation must track upstream CLI changes).
  - libc/printf semantics due to strict format placeholders.
- **Integration role**:
  - This file is the Turkish UI layer for system utilities in `util-linux`; affects UX, operability, and admin comprehension in localized environments.
  - It also indirectly impacts docs/help discoverability because command usage text is localized here.
- **Risks observed in this chunk**:
  - Many `fuzzy` entries indicate potentially stale translations after upstream string changes.
  - Several untranslated/empty `msgstr ""` entries remain.
  - Potential placeholder mismatch risk in `c-format` messages (high impact: runtime warnings or broken output).
  - Terminology inconsistency and occasional wording/typing issues can reduce clarity for operational commands.
  - Help text drift risk: new options appear in `msgid` while older translated blocks still include removed/legacy lines.
- **Study notes**:
  - Treat this as **partial view** (chunk starts/ends mid-catalog), so completeness cannot be inferred.
  - Prioritize validation with `msgfmt --check-format` and review all `fuzzy`/empty entries.
  - Cross-check translated option lists against current util-linux help output to catch drift.
  - Focus review on high-risk commands (`mount/umount`, namespace tools, memory/CPU hotplug, privilege tools) where misunderstanding can cause system-impacting actions.

### Chunk 4: `chunk-584469a6896b-00004-of-00004`

### Chunk Notes: `sources/base-system/util-linux/po/tr.po` (bytes `786432-897446`)

**Purpose**
- This chunk is Turkish localization data (`msgid` → `msgstr`) for many util-linux tools.
- It contains CLI help text, runtime errors, status labels, and pluralized messages for user-facing command output.

**Important symbols / configuration patterns**
- PO metadata patterns:
  - `#: path:line` maps each string to source locations (e.g., `sys-utils/unshare.c`, `text-utils/column.c`).
  - `#, fuzzy` marks uncertain/stale translations needing review.
  - `msgid_plural` + `msgstr[0/1]` handles plural forms.
  - `#~` obsolete entries retain removed/legacy strings.
- High-surface command families in this chunk:
  - Namespace/system tools: `unshare`, `wdctl`, `zramctl`.
  - Terminal/session tools: `agetty`, `mesg`, `script`, `scriptlive`, `scriptreplay`, `setterm`, `wall`, `write`.
  - Text tools: `bits`, `col`, `column`, `hexdump`, `more`, `pg`, `rev`, `ul`.

**Dependencies**
- Depends on gettext-style i18n flow (PO syntax and plural handling).
- Tight coupling to upstream C source strings and option text; any source-string changes can invalidate translations.
- Uses formatting tokens (`%s`, `%d`, `%ju`, `%<PRIu64>`) and escaped newlines that must remain structurally correct.

**Integration role**
- This file is the Turkish language layer for util-linux binaries at runtime.
- It directly affects usability of `--help`, diagnostics, and interactive prompts across many core system tools.

**Risks**
- Many `fuzzy` and empty `msgstr` entries indicate incomplete coverage.
- Help-option drift risk: translated lines may lag new options (e.g., newer flags in `script`, `column`, `zramctl`, `unshare`).
- Placeholder/format mismatch risk can cause incorrect output or runtime formatting issues.
- Obsolete `#~` blocks can confuse maintenance if not periodically pruned/reviewed.

**Study notes**
- Prioritize review of:
  - `fuzzy` entries for security/ops-critical tools (`unshare`, `agetty`, `wall`, `write`).
  - New multi-line help sections where option semantics changed.
  - All format-specifier-bearing strings for strict placeholder parity.
- Treat this chunk as a high-change zone: it includes many recently evolved command interfaces and replay/logging features.
