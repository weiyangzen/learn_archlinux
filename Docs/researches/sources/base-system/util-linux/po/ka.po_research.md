# Research: sources/base-system/util-linux/po/ka.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/ka.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/ka.po/chunk-db41b8469f02-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/ka.po/chunk-db41b8469f02-00002-of-00003_research.md` |
| 3 | 524288-628365 | `Docs/researches/chunks/sources/base-system/util-linux/po/ka.po/chunk-db41b8469f02-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-db41b8469f02-00001-of-00003`

## `sources/base-system/util-linux/po/ka.po` (Chunk 1/3)

### Purpose
Georgian (`ka`) gettext catalog for `util-linux` user-facing strings.  
This chunk mainly covers disk/partitioning, filesystem, mount/login, and low-level system utility messages.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: util-linux 2.38-rc4`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2022-12-23`
  - `Language: ka`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Standard gettext units:
  - `msgid`/`msgstr` pairs
  - source refs (`#: path:line`) linking strings to C files
  - flags like `#, fuzzy` indicating uncertain/outdated translations
- Scope in this chunk includes strings from:
  - `disk-utils/*` (`fdisk`, `cfdisk`, `sfdisk`, `mkswap`, `mkfs.*`, etc.)
  - `libfdisk/src/*`, `libmount/src/*`
  - `login-utils/*`, `lsfd-cmd/*`, `misc-utils/*`

### Dependencies
- GNU gettext toolchain/runtime behavior (`msgfmt`, `msgmerge`, locale loading).
- Tight coupling to upstream `util-linux` source string keys (`msgid` must match exactly).
- Plural handling depends on `Plural-Forms` correctness for Georgian.

### Integration role
Acts as the Georgian localization layer for many core system commands.  
At runtime, translated strings are used in CLI help text, prompts, warnings, and errors across critical admin workflows (partitioning, mounting, authentication tools).

### Risks observed in this chunk
- **Staleness drift:** POT date is 2026 while PO revision is 2022, implying potential lag.
- **Coverage gaps:** many entries still have empty `msgstr ""` (falls back to English).
- **Quality uncertainty:** numerous `fuzzy` entries and some awkward/misleading translations suggest semantic risk in critical prompts.
- **Operational UX risk:** unclear translation in destructive disk operations (`fdisk/sfdisk/cfdisk`) could increase operator error.

### Study notes
- Prioritize review of `fuzzy` and empty translations in high-risk commands (`fdisk`, `sfdisk`, `mkswap`, `mount/login` paths).
- Validate catalog with gettext checks (`msgfmt --check`) and plural-form correctness.
- Compare against current template (`msgmerge`) to reconcile new/changed upstream strings.
- Pay attention to confirmation prompts and irreversible-action wording for translation clarity and safety.

### Chunk 2: `chunk-db41b8469f02-00002-of-00003`

## CHUNK Notes — `sources/base-system/util-linux/po/ka.po` (bytes 262144–524288)

**Scope and purpose**
- This chunk is a mid-section of the Georgian (`ka`) gettext catalog for util-linux CLI tools.
- It maps English UI/help/error strings (`msgid`) from many binaries (e.g., `findmnt`, `lsblk`, `kill`, `mount`, `hwclock`, `ipcs`, `nsenter`) to Georgian `msgstr` values.

**Important symbols / localization mechanics**
- Source anchors: `#: path/to/file.c:<line>` tie each message to originating code.
- Format-sensitive flags: `#, c-format` indicates printf-style placeholders must be preserved exactly.
- Translation state flags: `#, fuzzy` marks uncertain/outdated translations needing review.
- Plural handling appears via `msgid_plural` + `msgstr[0]`, `msgstr[1]` (plural rule definition likely in file header, not in this chunk).
- Many entries are still untranslated (`msgstr ""`) in this range.

**Dependencies and coupling**
- Runtime depends on gettext/libintl locale loading (`.po` -> compiled `.mo`).
- Strong coupling to util-linux option parsing and kernel-facing tools; strings reference kernel/syscall features (seccomp, namespaces, ioctls, sched policies, block/IPC controls).
- Specifier-heavy strings (`%s`, `%d`, `%<PRId64>`, `%ju`, escaped newlines) depend on strict placeholder integrity.

**Integration role**
- Provides localized UX for `--help`, warnings, and errors across misc/sched/sys utilities.
- Acts as a cross-cutting i18n layer: no logic changes, but directly affects operator usability and diagnostics quality in Georgian locales.

**Risks**
- Placeholder mismatch or dropped specifiers can cause runtime formatting errors or misleading output.
- `fuzzy` and empty translations cause mixed-language UX and potential ambiguity in operational tooling.
- Multi-line help text and option alignment are fragile if newline/spacing escapes are altered.
- Terminology consistency risk across related tools (`mount/findmnt/lsblk`, `ipcs/lsipc/ipcrm`) due to distributed entries.

**Study notes**
- Prioritize QA on high-impact/admin commands visible in this chunk: `mount`, `findmnt`, `lsblk`, `dmesg`, `nsenter`, `ipcs`, `hwclock`, `fstrim`, `losetup`.
- Audit all `c-format` + plural entries first, then clear `fuzzy` markers.
- Since this is chunk `00002/00003`, final completeness and plural-rule correctness need confirmation against the file header and remaining chunks.

### Chunk 3: `chunk-db41b8469f02-00003-of-00003`

## `sources/base-system/util-linux/po/ka.po` (CHUNK 3/3)

### Purpose
Georgian (`ka`) gettext catalog for `util-linux` user-facing strings. This chunk is the tail of the catalog and covers messages for many tools (`renice`, `rfkill`, `rtcwake`, `setarch`, `setpriv`, `unshare`, `swapon/off`, `umount`, `zramctl`, `agetty`, `script*`, `more`, `pg`, `column`, etc.).

### Important Symbols / Configuration
- `msgid` / `msgstr`: source English string and Georgian translation.
- `#:` source references (for example `sys-utils/unshare.c:749`) tie each string to code locations.
- Flags:
  - `#, c-format`: string contains `printf`-style placeholders; translation must preserve format semantics.
  - `#, fuzzy`: translation is approximate/stale and needs review.
- Plurals: `msgid_plural` with `msgstr[0]`, `msgstr[1]`.
- Obsolete entries: `#~ msgid` / `#~ msgstr` indicate removed/legacy strings kept for translator history.
- Many entries in this chunk still have empty `msgstr ""` (untranslated).

### Dependencies
- GNU gettext toolchain (`xgettext/msgfmt`) and locale runtime.
- `util-linux` binaries emitting these strings via `_()` wrappers.
- Correct placeholder compatibility with C format macros (`%s`, `%d`, `%<PRId64>`, etc.).

### Integration Role
This `.po` file is compiled into a `.mo` catalog used when `LANG/LC_MESSAGES=ka*`. It directly affects CLI help text, warnings, and errors across core system utilities, so translation quality impacts operability of admin workflows in Georgian locales.

### Risks
- Empty translations fall back to English, causing mixed-language UX.
- `fuzzy` entries may be semantically wrong.
- `c-format` mismatch (missing/reordered specifiers) can cause runtime formatting errors or broken output.
- Security/ops messages (`setpriv`, `unshare`, `switch_root`, `umount`) require high accuracy; mistranslation can mislead privileged operations.
- This chunk begins mid-stream (`ID\n"`), so local context boundary artifacts are possible in this partial view.

### Study Notes
- Prioritize review of:
  1. Privilege/namespace tools (`setpriv*`, `unshare`, `setarch`).
  2. Storage/system-critical tools (`swapon/off`, `switch_root`, `umount`, `zramctl`).
  3. Interactive TTY tools where prompts matter (`agetty`, `script*`, `more`, `pg`).
- Run strict placeholder validation (`msgfmt --check-format`) before release.
- Resolve `fuzzy` and empty `msgstr` entries in high-impact commands first.
