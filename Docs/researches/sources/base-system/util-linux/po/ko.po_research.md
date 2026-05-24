# Research: sources/base-system/util-linux/po/ko.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/ko.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/ko.po/chunk-e34d01a62b7a-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/ko.po/chunk-e34d01a62b7a-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/ko.po/chunk-e34d01a62b7a-00003-of-00004_research.md` |
| 4 | 786432-862434 | `Docs/researches/chunks/sources/base-system/util-linux/po/ko.po/chunk-e34d01a62b7a-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e34d01a62b7a-00001-of-00004`

## `sources/base-system/util-linux/po/ko.po` (chunk 1/4: bytes 0-262144)

### Purpose
Korean gettext catalog for `util-linux`. This chunk localizes user-facing CLI/help/error text for many low-level tools, especially disk/partition/filesystem paths (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkfs*`, `mkswap`, `fsck*`, `libfdisk`, `libmount`).

### Important symbols and configuration
- PO metadata header:
  - `Project-Id-Version: util-linux 2.42-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2026-03-26`
  - `Language: ko`
  - `Plural-Forms: nplurals=1; plural=0;`
- Core gettext structures:
  - `msgid` / `msgstr`
  - `msgid_plural` with `msgstr[0]` (Korean single plural form)
  - `#, c-format` (format placeholders must stay compatible)
  - source refs like `#: disk-utils/fdisk.c:...`
- High-density domain terms included:
  - partition table operations, safety prompts, ioctl/lock errors, geometry/C-H-S/LBA terms, GPT/MBR/Sun/SGI/BSD labels, mount/umount diagnostics, and large partition-type name tables.

### Dependencies
- Build/runtime i18n stack: gettext tooling (`xgettext`/`msgfmt`) and locale loading in util-linux.
- Tight coupling to C format strings and source call sites across:
  - `disk-utils/*`, `libfdisk/src/*`, `libmount/src/*`, `include/pt-*.h`, plus shared libs.
- Depends on stable placeholder semantics (`%s`, `%ju`, `%<PRIu64>`, etc.) from upstream source strings.

### Integration role
Acts as a cross-cutting UX/safety layer: these translations are what Korean users read before destructive actions (write labels, wipe signatures, repartition, discard sectors, mount/umount failures). It directly affects operator decisions in system administration flows.

### Risks observed in this chunk
- **Format-string risk**: any placeholder mismatch can break output or crash in localized builds.
- **Safety-language risk**: ambiguous/mistranslated warnings/prompts can cause destructive mistakes.
- **Consistency risk**: terminology varies across many subsystems (partition/label/signature/geometry), increasing cognitive load.
- **Quality hotspots visible here**: a few strings read semantically awkward or potentially inverted; these should be reviewed with source-context validation before release.

### Study notes
- Prioritize QA on:
  - destructive confirmation prompts,
  - `c-format`/plural entries,
  - disklabel/GPT/MBR technical wording consistency.
- In later chunks, track whether terminology remains consistent and whether style/meaning drift appears between tool families.

### Chunk 2: `chunk-e34d01a62b7a-00002-of-00004`

## CHUNK Notes: `sources/base-system/util-linux/po/ko.po` (bytes 262144–524288)

### Purpose
This chunk is a Korean gettext catalog segment for `util-linux`, mapping English `msgid` runtime/help strings to Korean `msgstr` text. It localizes CLI UX across many utilities (mount/login/misc/sched/sys tools), including errors, usage text, and option help.

### Important symbols and configuration cues
- PO mechanics present: `msgid`, `msgstr`, `#, c-format`, `msgid_plural`, `msgstr[0]`, `#, fuzzy`.
- Source mapping via `#:` points to many subsystems:
  - `libmount/*` (mount/umount, idmap/loop/verity hooks)
  - `login-utils/*` (`login`, `chfn`, `chsh`, `su`, `sulogin`, `lslogins`, etc.)
  - `misc-utils/*` (`blkid`, `findmnt`, `lsblk`, `wipefs`, `logger`, etc.)
  - `schedutils/*` (`chrt`, `taskset`, `ionice`, `uclampset`, `coresched`)
  - `sys-utils/*` (`dmesg`, `blkdiscard`, `blkzone`, `chcpu`, `chmem`, etc.)
- Translator constraints are embedded and important, e.g.:
  - Do not translate classifier prefixes like `"e "`.
  - Keep format placeholders intact (`%s`, `%d`, `%<PRId64>`, reordered `%2$s` forms).

### Dependencies
- Depends on GNU gettext toolchain and runtime locale loading.
- Strong coupling to upstream source strings: any `msgid` changes in C code invalidate translations.
- Depends on C format-string compatibility rules for safe runtime interpolation.

### Integration role
- Central i18n layer consumed by many binaries in util-linux.
- A single catalog affects user-visible behavior for diagnostics/help across authentication, storage, mounting, process control, and scheduling tools.
- Acts as both UX text and implicit documentation for option semantics (mutual exclusions, required flags, destructive warnings).

### Risks observed in this chunk
- **Format-string risk**: mistranslating/removing placeholders can break runtime output or crash paths.
- **Semantic drift**: security/destructive messages (`wipefs`, `blkdiscard`, auth failures) must remain exact; softened or ambiguous wording can mislead operators.
- **Fuzzy entries** indicate potentially outdated translations.
- **Terminology inconsistency/typos** visible in some Korean strings may reduce clarity in operational scenarios.
- **Partial-file limitation**: this is mid-file; consistency/plural handling must be checked globally.

### Study notes
- Prioritize QA for:
  - `c-format` entries and placeholder order.
  - Auth/security and destructive-operation messages.
  - Option-relationship messages (mutually exclusive, required arguments).
- Run gettext validation (`msgfmt --check`) and targeted runtime smoke tests for high-impact tools (`login`, `su`, `mount/umount`, `lsblk/findmnt`, `wipefs`, `dmesg`).
- Review `#, fuzzy` entries first; they are likely translation debt hotspots.

### Chunk 3: `chunk-e34d01a62b7a-00003-of-00004`

## `sources/base-system/util-linux/po/ko.po` (chunk `e34d01a62b7a-00003-of-00004`)

### Purpose
This chunk is a Korean GNU gettext catalog segment for `util-linux`. It localizes CLI help/error/output strings for many tools in `sys-utils/*` and `term-utils/*` (e.g., `dmesg`, `eject`, `fallocate`, `flock`, `hwclock`, `ipc*`, `mount/umount`, `nsenter`, `unshare`, `swapon`, `zramctl`, `agetty`, `script`, etc.).

### Important Symbols / Localization Mechanics
- `msgid` / `msgstr`: English source string to Korean translation mapping.
- Source anchors like `#: sys-utils/dmesg.c:330` tie each string to exact C file/line.
- `#, c-format`: format-string safety context (`%s`, `%d`, `%<PRIu64>`, positional `%1$s`).
- Plural handling via `msgid_plural` and `msgstr[0]` appears in multiple entries.
- Translator guidance comments exist for strict behavior (e.g., keep specific literals like `on|off`, command names, `strftime` order semantics).
- One `#, fuzzy` entry is present (`prlimit` usage line), indicating potentially unreviewed translation.

### Dependencies
- Build/runtime i18n dependency is GNU gettext (`.po` -> `.mo` flow).
- Hard dependency on upstream C format contracts in referenced files; placeholder count/order must match.
- Semantics depend on CLI parsers in util-linux (some tokens in messages correspond to exact accepted arguments).

### Integration Role
- This file is part of util-linux localization packaging; it does not change program logic but directly affects:
  - user-facing help/usage clarity,
  - diagnostics and operator behavior,
  - script/operator interpretation when reading localized errors.

### Risks Noted in This Chunk
- Format placeholder mismatch risk in `c-format` entries (high impact: runtime formatting issues).
- Option/argument semantic drift risk in translation (e.g., implying behavior different from actual CLI).
- `fuzzy` entries may ship stale text if not finalized.
- Some strings in this slice look linguistically awkward/inconsistent; likely low runtime risk but medium usability risk.
- Mixed translated/untranslated technical tokens can confuse users if not consistently preserved.

### Study Notes
- When reviewing this file, prioritize:
  1. `c-format` parity checks (including positional args and plural forms).
  2. Entries with translator warnings/comments (must preserve exact literals).
  3. `fuzzy`-flagged messages for final validation.
  4. High-frequency operational tools (`mount`, `umount`, `swapon`, `hwclock`, `nsenter`, `unshare`) for clarity and correctness.

### Chunk 4: `chunk-e34d01a62b7a-00004-of-00004`

## CHUNK Note: `sources/base-system/util-linux/po/ko.po` (bytes `786432-862434`)

### Purpose
Korean localization catalog (`.po`) for `util-linux` user-facing strings, especially terminal/text utilities (`script`, `scriptlive`, `scriptreplay`, `setterm`, `wall`, `write`, `column`, `hexdump`, `more`, `pg`, `ul`, etc.).

### Important symbols / configuration
- `msgid` / `msgstr`: source English string and Korean translation.
- `#:` references map strings to C sources (e.g., `term-utils/script.c:...`), helping trace behavior to code.
- `#, c-format`: format-string contract; placeholders like `%s`, `%d`, `%<PRIu64>` must stay intact.
- Plural handling appears (`msgid_plural`, `msgstr[0]`) for count-sensitive UI.
- Obsolete entries prefixed by `#~` are retained history, not active runtime strings.

### Dependencies
- GNU gettext pipeline (`xgettext/msgfmt`) and `util-linux` i18n hooks in C sources.
- Runtime locale selection via `LANG/LC_MESSAGES` controls whether this catalog is used.

### Integration role
Provides localized help text, errors, prompts, and interactive UI messages across many binaries. This chunk is heavily CLI-option/help focused, so it directly affects usability and correctness of command guidance for Korean users.

### Risks observed in this chunk
- Visible translation corruption/inconsistency in at least one entry:  
  `option --command ... cannot be combined` has mixed/broken Korean+English text (`...구분할 ㅅcannot be combined`).
- Terminology inconsistency (e.g., “형식스크립트/타입스크립트”, “정숙 실행”, mixed literal styles) may reduce clarity.
- Format-string safety risk if any `%` token/count/order diverges in translated strings.
- Some translations are awkward or semantically off for technical actions, which can mislead option usage.

### Study notes
- Prioritize QA on:
  1. `#, c-format` entries (placeholder integrity),
  2. interactive tools (`more`, `pg`, `script*`) where prompt wording affects behavior,
  3. corrupted/mixed-language lines.
- Obsolete `#~` blocks are useful for historical context but should not be treated as active coverage.
