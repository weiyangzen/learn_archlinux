# Research: sources/base-system/util-linux/po/nl.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/nl.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/nl.po/chunk-bc35d294453d-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/nl.po/chunk-bc35d294453d-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/nl.po/chunk-bc35d294453d-00003-of-00004_research.md` |
| 4 | 786432-978783 | `Docs/researches/chunks/sources/base-system/util-linux/po/nl.po/chunk-bc35d294453d-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bc35d294453d-00001-of-00004`

## `sources/base-system/util-linux/po/nl.po` (chunk `00001/00004`)

### Purpose
Dutch gettext catalog for `util-linux` user-facing strings.  
This chunk covers a large portion of CLI/help/error text for disk, filesystem, mount, and login utilities.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: util-linux-2.41.2-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2025-09-16`
  - `Language: nl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Translation structure:
  - `msgid`/`msgstr` pairs with source refs (`#: path:line`)
  - `#, c-format` entries require strict placeholder parity
  - `#, fuzzy` flags mark uncertain/outdated translations
- Translator guidance embedded in comments:
  - Dutch style convention and domain terminology mappings
  - Multiple `FIXME` notes (capitalization/punctuation/wording consistency)

### Dependencies
- Gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale loading.
- Tight coupling to util-linux source strings across modules (`disk-utils/*`, `libfdisk/*`, `libmount/*`, `login-utils/*`, etc.).
- Depends on stable format specifiers (`%s`, `%ju`, `%<PRIu64>`, plural forms).

### Integration role
- Provides Dutch localization for help output, prompts, warnings, and errors.
- Directly affects UX and operational safety messaging in partitioning/mount/fs tools (`fdisk`, `cfdisk`, `sfdisk`, `mkswap`, `fsck`, etc.).
- Used as one locale catalog among many in util-linux i18n packaging.

### Risks observed in this chunk
- Some entries are still `fuzzy` or untranslated (`msgstr ""`), causing fallback to English or inconsistent UX.
- Placeholder-sensitive strings are high risk: any mismatch can break formatting or produce incorrect runtime output.
- Mixed legacy/new wording and visible `FIXME` comments suggest unresolved quality debt.
- Security/operations-critical prompts are translated; ambiguity here can increase operator error risk.

### Study notes
- Validate `fuzzy`/empty entries in later chunks and prioritize high-impact commands (`fdisk/sfdisk/mount/fsck`).
- Run placeholder parity checks for all `c-format` strings before release.
- Review terminology consistency against top-of-file glossary and existing `FIXME` annotations.
- Track whether header dates/version indicate pending re-sync with newest POT updates.

### Chunk 2: `chunk-bc35d294453d-00002-of-00004`

## Chunk Notes: `sources/base-system/util-linux/po/nl.po` (262144–524288)

### Purpose
This chunk is a Dutch (`nl`) gettext catalog segment for `util-linux`, mapping English runtime/help/error strings (`msgid`) to Dutch translations (`msgstr`) for many tools (`login-utils`, `lsfd-cmd`, `misc-utils`, `schedutils`, `sys-utils`).

### Important Symbols / Configuration
- `#: path:line` links each string to originating C source location.
- `#, c-format` marks format-checked strings with placeholders (`%s`, `%d`, `%ju`, etc.).
- `#, fuzzy` marks tentative/outdated translations needing review.
- Plurals use `msgid_plural` + `msgstr[0]/msgstr[1]`.
- Translator notes and maintenance flags appear (`# FIXME`, old msgid comments).

### Dependencies
- GNU gettext/libintl pipeline (`xgettext`/`msgmerge`/`msgfmt`).
- Runtime locale selection via `LANG`/`LC_MESSAGES`.
- Strict coupling to source-format arguments and CLI option text in corresponding `.c` files.

### Integration Role
- Provides end-user Dutch UX for help screens, warnings, auth/session errors, kernel/sysfs/procfs tooling output, and newer features (JSON output flags, filters, counters, hyperlinks, namespace/scheduler options).
- Acts as a cross-cutting i18n layer over many binaries; translation quality directly affects usability and operator safety.

### Risks Observed in This Chunk
- Multiple `fuzzy` entries suggest drift from updated upstream English strings.
- Several entries are untranslated/empty in this slice, causing English fallback and inconsistent UX.
- High risk of placeholder mismatch in `c-format` strings if edited incorrectly.
- Security/operations-critical messages (auth failure, destructive disk ops, privilege handling) require precise translation; ambiguity can cause operator error.
- CLI help text changes quickly; stale translations can document wrong flags/semantics.

### Study Notes
- This is a mid-file partial view; coverage is broad rather than deep per tool.
- Notable concentration areas in this slice:
  - `login-utils`: `login`, `su`, `sulogin`, `chsh/chfn`, account/session management text.
  - `lsfd`/`lsblk`/`findmnt`: many column-description and option strings.
  - Newer utility surfaces: JSON/hyperlink modes, custom counters, pidfd/waitpid, namespace/scheduling controls.
- For follow-up review, prioritize:
  1. `fuzzy` + empty `msgstr` entries.
  2. `c-format` entries for placeholder parity.
  3. Safety-critical messages in disk/login/scheduler utilities.

### Chunk 3: `chunk-bc35d294453d-00003-of-00004`

## CHUNK Notes — `sources/base-system/util-linux/po/nl.po` (bytes 524288–786432)

### Purpose
This chunk is a Dutch (`nl`) gettext catalog segment for `util-linux`, covering many `sys-utils/*` and `term-utils/*` commands (for example `eject`, `fallocate`, `flock`, `mount`, `umount`, `nsenter`, `unshare`, `script`, `setpriv`, `lscpu`, `swapon`, `agetty`).

### Important symbols/configuration
- `msgid` / `msgstr`: source English string to Dutch translation mapping.
- Source mapping comments like `#: sys-utils/mount.c:560` tie entries to exact C call sites.
- Flags:
  - `c-format`: requires placeholder-safe translations (`%s`, `%ju`, `%<PRId64>`, etc.).
  - `fuzzy`: translation likely stale/unreviewed.
  - plural forms: `msgid_plural` + `msgstr[0|1]`.
- Translator notes and TODO markers appear (`# FIXME: backtick`, punctuation/style consistency notes).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) for extraction/merge/validation/compile.
- `util-linux` C sources that emit these messages.
- Runtime locale selection (`LANG`, `LC_MESSAGES`) determines whether this catalog is used.

### Integration role
- This file feeds localized CLI UX in packaged `util-linux` binaries.
- It is part of release QA for i18n correctness, especially after option/help-text changes in upstream commands.

### Risks observed in this chunk
- Multiple `fuzzy` entries and some empty `msgstr` values indicate incomplete localization.
- Format-string-heavy entries risk runtime format errors if placeholders diverge from `msgid`.
- Several option/help strings changed upstream (`--wait`, `--nb`, new namespace/mount/setpriv options); stale translations may mislead users.
- Inconsistent quoting/terminology and minor typos reduce clarity, even when technically functional.

### Study notes / follow-up
- Prioritize `msgfmt --check --check-format` on `nl.po`.
- Triage all `fuzzy` entries by command criticality (`mount/umount`, `setpriv`, `unshare`, `nsenter` first).
- Review untranslated new feature surfaces (ID-mapped mounts, RTC params, Landlock/setpriv additions, newer `script`/`irqtop` options).
- Normalize translator style issues flagged by `FIXME` comments (quotes/backticks, wording consistency).

### Chunk 4: `chunk-bc35d294453d-00004-of-00004`

## `sources/base-system/util-linux/po/nl.po` (chunk `00004/00004`)

### Purpose
Dutch (`nl`) gettext catalog for `util-linux`, mapping English UI/error/help strings (`msgid`) to Dutch (`msgstr`) for many terminal/text utilities.

### Important symbols/configuration in this chunk
- `#: <source>:<line>` links each string to C source call sites (e.g., `term-utils/wall.c`, `text-utils/column.c`, `text-utils/more.c`, `text-utils/pg.c`).
- Flags:
  - `#, c-format` means printf-style placeholders must stay compatible.
  - `#, fuzzy` marks uncertain/outdated translations needing review.
  - `msgid_plural` / `msgstr[0..]` handles plural forms.
- Translation states present here:
  - Normal translated entries.
  - Empty `msgstr ""` entries (untranslated).
  - Obsolete history entries prefixed with `#~` (very large tail in this chunk).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime `gettext` lookup.
- `util-linux` binaries that emit these strings (`wall`, `write`, `bits`, `column`, `hexdump`, `more`, `pg`, `ul`, etc.).

### Integration role
- This file is part of i18n packaging; compiled into Dutch message catalogs and loaded when locale is Dutch.
- It does not change program logic, but directly affects CLI UX, diagnostics clarity, and option/help discoverability.

### Risks observed
- `fuzzy` entries may be semantically stale after upstream option/help text changes.
- Empty `msgstr` entries cause English fallback/inconsistent language experience.
- `c-format` entries risk runtime formatting issues if placeholders diverge.
- Large `#~` obsolete block increases maintenance noise and can hide active drift.
- A few translations look suspicious linguistically (example: “alle invoerbestandsargumenten zijn patat”), worth QA review.

### Study notes
- Prioritize review of active `fuzzy` + empty `msgstr` entries first.
- Run format checks (`msgfmt --check-format`) to catch placeholder mismatches.
- For option-heavy tools (`column`, `more`, `pg`), diff against current source/help output to confirm translation freshness.
- Treat `#~` entries as historical reference only; do not assume they reflect current behavior.
