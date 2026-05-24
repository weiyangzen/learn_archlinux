# Research: sources/base-system/util-linux/po/ru.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/ru.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/ru.po/chunk-b8cceb40b85f-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/ru.po/chunk-b8cceb40b85f-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/ru.po/chunk-b8cceb40b85f-00003-of-00004_research.md` |
| 4 | 786432-891653 | `Docs/researches/chunks/sources/base-system/util-linux/po/ru.po/chunk-b8cceb40b85f-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b8cceb40b85f-00001-of-00004`

## `sources/base-system/util-linux/po/ru.po` (chunk `00001/00004`)

### Purpose
Russian localization catalog for `util-linux` user-facing strings.  
This chunk is a gettext `.po` partial containing translated CLI help/error/status text for many tools (`fdisk`, `sfdisk`, `cfdisk`, `mkswap`, `fsck*`, `partx`, `blockdev`, etc.).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: util-linux 2.27-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2015-12-29`
  - `Language: ru`, `charset=UTF-8`
  - `Plural-Forms: nplurals=3; ...` (critical for Russian plural selection)
- Standard gettext entries:
  - `msgid` (source English), `msgstr` (Russian translation)
  - Source references like `#: disk-utils/fdisk.c:...`
  - `#, c-format` indicates format-string-sensitive translation
  - `#, fuzzy` marks possibly stale/unreviewed translations
- Contains many translated partition type names from `include/pt-gpt-partnames.h` and `include/pt-mbr-partnames.h`.

### Dependencies
- GNU gettext tooling/runtime (`msgfmt`, locale loading).
- util-linux binaries compiled with NLS support.
- Source string stability in referenced C files and headers.

### Integration role
- Provides runtime Russian UI/CLI output across util-linux commands.
- Supports man/help UX consistency for Russian users, including diagnostics, prompts, and safety warnings.
- Acts as a cross-cutting localization layer over many subsystems (disk utils, libfdisk, sys-utils, misc-utils).

### Risks / quality concerns seen in this chunk
- Clear staleness signal: POT date (2026) vs PO revision (2015) suggests drift.
- Many `fuzzy` entries imply incomplete review after upstream string changes.
- Some translations appear inconsistent/awkward or possibly incorrect in technical context.
- High `c-format` density means placeholder/order mismatches can cause runtime formatting issues if not validated.
- Chunk is partial and ends mid-entry, so completeness cannot be assessed from this segment alone.

### Study notes
- Treat this file as data, not control logic; behavior impact is UX/text correctness.
- Prioritize auditing:
  1. `fuzzy` entries,
  2. `c-format` entries,
  3. safety-critical prompts/warnings (partitioning/wipe operations),
  4. pluralized messages (`msgid_plural` + 3-form Russian rules).
- Compare with current `.pot` to quantify untranslated/obsolete/fuzzy coverage before deeper semantic review.

### Chunk 2: `chunk-b8cceb40b85f-00002-of-00004`

## CHUNK Notes: `sources/base-system/util-linux/po/ru.po` (bytes 262144–524288)

### Purpose
This chunk is a Russian gettext catalog segment for util-linux. It localizes user-facing strings (errors, warnings, prompts, and CLI help) across many subsystems, not code logic itself.

### Important symbols/configuration
- `msgid` / `msgstr`: source English string and Russian translation.
- `#:` references map each string to C sources (for traceability), e.g.:
  - `libfdisk/src/sgi.c`, `libfdisk/src/sun.c`
  - `libmount/src/context_mount.c`, `context_umount.c`
  - `login-utils/*`, `misc-utils/*`, `schedutils/*`, `sys-utils/*`
- `#, fuzzy`: translation marked uncertain/outdated.
- `msgid_plural` + `msgstr[0..2]`: Russian plural forms are actively used.
- `#, c-format`: placeholders (`%s`, `%d`, `%ju`, etc.) must stay format-safe.
- Translator directives appear (e.g., do not translate classifier prefix `"e "`), which are semantically important for logging/parsing.

### Dependencies
- GNU gettext ecosystem (`.po` -> compiled `.mo`), locale runtime (`LC_MESSAGES`, `setlocale`).
- Tight coupling to util-linux message IDs emitted in C code.
- Format compatibility depends on libc `printf`-style handling and exact placeholder preservation.

### Integration role
This chunk feeds localized UX for:
- Disk/partition tooling (SGI/Sun labels, overlap/gap diagnostics).
- Mount/umount error normalization (libmount mapping from errno/state to readable text).
- Authentication/account tools (`login`, `su`, `chsh`, `chfn`, `sulogin`, `lslogins`).
- Device/filesystem utilities (`blkid`, `lsblk`, `findmnt`, `wipefs`, `uuid*`, `kill`, etc.).
- Scheduler tools (`chrt`, `taskset`, `ionice`, `uclampset`, `coresched`).

It is high-impact because these strings appear during system administration, recovery, and security-sensitive workflows.

### Risks observed in this chunk
- Multiple empty `msgstr ""` entries (untranslated output).
- Many `fuzzy` entries: likely stale after upstream msgid changes.
- Potential format-string drift risk in `c-format` entries (placeholder count/order/type must match exactly).
- Some wording inconsistencies/transliteration noise in help text and capitalization (may reduce operator clarity).
- Security/ops critical prompts (login/sulogin/mount errors) require precise translation; ambiguity can cause wrong operator action.
- Special classifier prefixes (`"e "`) must remain untouched or downstream parsing/severity handling can break.

### Study notes
- Prioritize QA on:
  1. `fuzzy` entries,
  2. empty translations,
  3. all `c-format` messages,
  4. security/recovery prompts.
- Validate with gettext checks (`msgfmt` format checks) and compare against current POT for drift.
- Review consistency of option/help terminology across related commands (`--json`, `--output`, `--noheadings`, etc.).
- Treat this as an operational reliability surface: translation quality here directly affects troubleshooting and incident response speed.

### Chunk 3: `chunk-b8cceb40b85f-00003-of-00004`

## Chunk Research Notes: `sources/base-system/util-linux/po/ru.po` (bytes `524288-786432`)

### Purpose
- This chunk is part of the Russian gettext catalog for util-linux (`ru.po`), mapping English `msgid` strings to Russian `msgstr` translations.
- It mainly covers CLI help/error/output text for many `sys-utils` tools (for example `blk*`, `dmesg`, `eject`, `fallocate`, `flock`, `hwclock`, `ipc*`, `lscpu`, `mount/umount`, `nsenter/unshare`, `swapon/swapoff`, `wdctl`, `zramctl`).

### Important Symbols / Configuration Signals
- `#: path:line` references link each message to originating C sources (traceability for translators/maintainers).
- `#, c-format` marks strings with printf-style placeholders; these must preserve specifiers exactly (`%s`, `%d`, `%<PRIu64>`, etc.).
- `#, fuzzy` indicates potentially outdated/uncertain translations requiring review.
- Pluralized entries (`msgid`/`msgid_plural`) appear and depend on Russian plural-form rules defined elsewhere in the PO header.
- Many strings are usage/help text; option spellings (`--foo`, `-x`) are part of command UX contract and must remain exact.

### Dependencies
- Runtime i18n stack: gettext/libintl message lookup using locale.
- Build-time extraction/merge pipeline from upstream C sources (`xgettext`, `msgmerge`-style workflow implied by PO structure).
- Tight coupling to util-linux source strings in referenced `sys-utils/*.c` files; source churn can invalidate existing translations.

### Integration Role
- Provides localized CLI experience for Russian users across core system utilities.
- Affects both interactive/operator output and script-visible error/help text.
- High-impact areas in this chunk include storage ops (`blkdiscard`, `blkzone`, `losetup`, `swapon`), namespace/process tools (`nsenter`, `unshare`, `setpriv`), and system introspection tools (`dmesg`, `lscpu`, `lsipc`, `lsns`).

### Risks
- `fuzzy` or empty `msgstr` entries can cause mixed-language output or fallback to English.
- Placeholder mismatch in `c-format` entries can cause malformed output or runtime format issues.
- Terminology inconsistency across related tools (IPC, namespace, mount, CPU/memory hotplug) can reduce operator clarity.
- Multi-line help text formatting/alignment drift can make `--help` output harder to parse.
- Translation of safety-critical warnings (destructive ops, privilege/capability behavior) must stay semantically precise.

### Study Notes
- Prioritize auditing `c-format` + `fuzzy` entries first; they are correctness-critical.
- Validate command option tokens are untouched and punctuation/newlines mirror source intent.
- For this chunk specifically, focus review on dense operational/safety messages in `dmesg`, `mount/umount`, `swapon`, `hwclock`, and namespace tooling.
- Because this is a partial chunk, cross-check against PO header/plural rules and adjacent chunks before final quality conclusions.

### Chunk 4: `chunk-b8cceb40b85f-00004-of-00004`

## CHUNK Notes: `sources/base-system/util-linux/po/ru.po` (chunk `00004/00004`)

### Purpose
This chunk is the tail of the Russian gettext catalog for `util-linux`. It localizes CLI help, runtime errors, and status messages for many terminal/text utilities (`agetty`, `script*`, `setterm`, `wall`, `write`, `column`, `more`, `pg`, etc.), plus some `zramctl` messages.

### Important symbols / configuration in this chunk
- `msgid` / `msgstr`: source English string to Russian translation mapping.
- `#, fuzzy`: translation is marked uncertain/outdated and needs review.
- `#: path:line`: source code references to C files (integration traceability).
- `msgid_plural` + `msgstr[0..2]`: Russian plural-form variants are present (e.g., `"%d user"`).
- `#~` obsolete entries: old/removed strings retained for translator history, not active at runtime.
- Many `msgstr ""` entries remain untranslated in this section.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) for extraction/merge/compile.
- Runtime locale loading by libc/gettext (`LANG/LC_MESSAGES=ru_*`).
- Tight coupling to format strings in upstream C sources (e.g., `%s`, `%d`, `%m`, `%ju`, `%<PRIu64>`).

### Integration role
- Provides Russian UX for util-linux commands and errors.
- Covers option/help text heavily, so it affects discoverability and command usability.
- Source references show wide cross-component coverage, especially `term-utils/*` and `text-utils/*`.
- As final chunk, it also includes legacy/removed translations (`#~`) indicating ongoing upstream churn.

### Risks
- `fuzzy` entries may ship as low-quality/stale translations or fall back to English.
- Empty `msgstr` values create mixed-language output in Russian locale.
- Format-string mismatch risk in translated messages (critical for `%` placeholders).
- Obsolete strings can add maintenance noise and hide true translation debt.
- CLI option help drift: if English changed and Russian wasn’t fully updated, flags/descriptions may be misleading.

### Study notes
- Prioritize review of `fuzzy` + empty `msgstr` entries in high-traffic tools (`agetty`, `script`, `setterm`, `column`, `more`).
- Validate with `msgfmt --check --check-format` to catch placeholder/plural issues.
- Compare source line refs against current C files to identify stale mappings after upstream updates.
- If this repo tracks packaging quality, track untranslated ratio and fuzzy ratio as release gates.
