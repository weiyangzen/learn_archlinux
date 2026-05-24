# Research: sources/base-system/util-linux/po/zh_CN.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/zh_CN.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/zh_CN.po/chunk-25e9fb3a96bc-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/zh_CN.po/chunk-25e9fb3a96bc-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/zh_CN.po/chunk-25e9fb3a96bc-00003-of-00004_research.md` |
| 4 | 786432-981237 | `Docs/researches/chunks/sources/base-system/util-linux/po/zh_CN.po/chunk-25e9fb3a96bc-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-25e9fb3a96bc-00001-of-00004`

## CHUNK: `sources/base-system/util-linux/po/zh_CN.po` (bytes 0-262144)

### Purpose
Simplified Chinese gettext catalog for `util-linux`, mapping English UI/CLI strings (`msgid`) to Chinese (`msgstr`) across many components (notably disk/partition tools like `fdisk`, `sfdisk`, `cfdisk`, `partx`, filesystem/swap tooling, `libfdisk`, `libmount`, and login utilities).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: util-linux-2.40.1-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2024-08-27`
  - `Language: zh_CN`
  - `Plural-Forms: nplurals=1; plural=0;`
- Structure and flags:
  - `#: file:line` references tie strings to source locations.
  - `#, c-format` marks format-sensitive strings (must preserve placeholders).
  - `#, fuzzy` indicates potentially outdated/unverified translations.
  - Some entries still have empty `msgstr` (untranslated).

### Dependencies
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and util-linux i18n build pipeline.
- Source message templates (`.pot`) generated from C sources.
- Runtime locale resolution via libc/gettext (`LC_MESSAGES`, textdomain).

### Integration role
- Central localization asset consumed by many util-linux binaries at runtime.
- Affects safety-critical and high-impact command UX (partitioning, wipe/discard, mount/umount, swap setup, fsck prompts, destructive confirmations).
- Also provides translated partition type taxonomies (`pt-gpt-partnames.h`, `pt-mbr-partnames.h`) shown in interactive/list outputs.

### Risks observed in this chunk
- Placeholder safety risk in `c-format` strings (`%s`, `%zu`, `%<PRIu64>`, positional `%1$s`): any mismatch can break output or mislead users.
- `fuzzy` and empty translations can produce mixed-language UX and stale semantics.
- Some likely quality issues/inconsistencies visible in this chunk (terminology drift, typo-like option names, directional/menu wording mismatches) may confuse operators.
- In destructive workflows (write partition table, wipe/discard, resize), ambiguous translation is a usability/safety hazard.

### Study notes
- Treat this file as a high-blast-radius UX layer, not “just text”.
- Prioritize review of:
  1. `fuzzy` entries,
  2. empty `msgstr`,
  3. all `c-format` entries,
  4. confirmation/warning strings in `fdisk/sfdisk/cfdisk/mkswap/libmount`.
- This chunk is a partial view ending mid-entry; full-file validation is required before drawing completeness conclusions.

### Chunk 2: `chunk-25e9fb3a96bc-00002-of-00004`

## `sources/base-system/util-linux/po/zh_CN.po` (chunk `00002/00004`)

### Purpose
This chunk is a **gettext PO localization segment** for util-linux Simplified Chinese (`zh_CN`), mapping English UI/CLI strings (`msgid`) to Chinese (`msgstr`) for many tools (`lslogins`, `su`, `sulogin`, `lsfd`, `findmnt`, `lsblk`, `dmesg`, `eject`, `fallocate`, etc.).

### Important symbols / configuration
- `#: <file>:<line>`: source reference to C files where string is used.
- `msgid` / `msgstr`: original vs translated text.
- `#, fuzzy`: translation marked uncertain/outdated; needs review before final release quality.
- `msgid_plural` + `msgstr[0]`: plural handling entries (present in this chunk).
- Empty `msgstr ""` entries indicate untranslated strings in this segment.
- Many entries are help/usage/options text; exact flag semantics must stay aligned with code.

### Dependencies
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
- util-linux binaries that call translation macros at runtime.
- Locale environment (`LANG=zh_CN.*`) to activate these messages.

### Integration role
- This file is a **shared i18n layer** across util-linux subcommands.
- Changes here directly affect CLI help text, errors, warnings, and diagnostics shown to Chinese users.
- Because one PO file serves many binaries, quality issues propagate broadly across the base system UX.

### Risks observed in this chunk
- **Fuzzy entries** are common; likely stale after upstream msgid changes.
- **Untranslated items** exist (`msgstr ""`), causing English fallback.
- Potential **semantic drift/mismatch** in option text (some msgstr seem copied from old options or wrong flags).
- High chance of **terminology inconsistency** across tools (e.g., shell/context/namespace wording varies).
- Formatting-sensitive strings (placeholders, newlines, `%` specifiers) can break output if edited incorrectly.

### Study notes
- Prioritize review of `#, fuzzy` and empty `msgstr` first.
- Validate placeholders (`%s`, `%d`, `%ju`, `\n`) exactly match `msgid`.
- Re-check option/help lines against current source options to catch stale translations.
- For this file, treat localization QA as functional QA: mistranslation can mislead system administration actions.

### Chunk 3: `chunk-25e9fb3a96bc-00003-of-00004`

## `sources/base-system/util-linux/po/zh_CN.po` (chunk `25e9fb3a96bc-00003-of-00004`)

- **Purpose**
  - This chunk is a mid-file slice of the Simplified Chinese gettext catalog for util-linux.
  - It maps English `msgid` CLI/help/error strings to Chinese `msgstr` for many `sys-utils/*` and `term-utils/*` commands.

- **Important symbols/configuration**
  - PO markers seen: `#, fuzzy`, `#, c-format`, `msgid_plural`, translator comments (`TRANSLATORS:`).
  - Many format-sensitive tokens appear and must stay exact in translation: `%s`, `%d`, `%ju`, `%<PRId64>`, `%<PRIu64>`, escaped newlines, tabular spacing.
  - This chunk contains many newly added or changed option/help texts (for example in `mount`, `nsenter`, `unshare`, `setpriv`, `lscpu`, `irqtop`, `script*`, `wdctl`, `zramctl`).

- **Dependencies**
  - Upstream C sources referenced by location comments (for example `sys-utils/hwclock.c`, `sys-utils/mount.c`, `term-utils/agetty.c`).
  - GNU gettext toolchain (`xgettext`/`msgmerge`/`msgfmt`) validates and compiles this PO into runtime catalogs.

- **Integration role**
  - This file is the i18n layer for util-linux command UX; it affects help output, warnings, and errors when locale is `zh_CN`.
  - The breadth of touched commands shows it is a cross-cutting localization artifact, not command-specific logic.

- **Risks**
  - `fuzzy` entries indicate unreviewed/possibly stale translations.
  - Several `msgstr` are empty or semantically suspicious, which can degrade UX or fall back to English.
  - Format-placeholder drift risk is high in this chunk due to wide migration from `%ld`-style to `%<PRId64>`-style specifiers; mismatches can trigger `msgfmt -c` failures.
  - Terminology consistency risk across System V IPC, POSIX IPC, namespace, and mount-related options.

- **Study notes**
  - High-change domains in this slice: RTC/hwclock enhancements, POSIX IPC support paths, namespace tooling (`lsns/nsenter/unshare`), mount/umount option expansion, terminal/session tooling (`script`, `agetty`, `setterm`).
  - Prioritize QA passes on: all `c-format`/plural messages, all `fuzzy` entries, and lines where command semantics changed (new options, new defaults, new constraints).

### Chunk 4: `chunk-25e9fb3a96bc-00004-of-00004`

### CHUNK: `sources/base-system/util-linux/po/zh_CN.po` (bytes `786432-981237`)

- **Purpose**: This chunk is a Simplified Chinese gettext catalog segment for `util-linux`, translating CLI help, errors, prompts, and interactive pager text across tools like `write`, `bits`, `col*`, `column`, `hexdump`, `more`, `pg`, `rev`, and `ul`.

- **Important symbols/configuration**:
  - Uses standard PO fields: `msgid` (source), `msgstr` (translation), source refs like `#: text-utils/column.c:1026`.
  - Quality/state markers appear heavily: `#, fuzzy` (needs review), empty `msgstr ""` (untranslated), and `#~` (obsolete/removed strings kept as comments).
  - Format-sensitive strings include C placeholders (`%s`, `%02d`, `%zu`, `%d`) and plural pairs (`msgid`/`msgid_plural` + indexed `msgstr[0]`), which must remain placeholder-compatible.
  - Many entries are option/help lines for command flags; these are tightly coupled to exact CLI syntax.

- **Dependencies**:
  - GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and util-linux build i18n integration.
  - Runtime locale selection via standard locale environment (`LANG`/`LC_MESSAGES`) to load this catalog.
  - Tight coupling to upstream source strings in referenced `.c` files; source text drift causes fuzzy/obsolete churn.

- **Integration role**:
  - Provides Chinese UX consistency for interactive and non-interactive utilities.
  - Impacts usability and operator safety in help/error contexts (e.g., paging commands, parsing errors, permission/security-mode messages, column/table option guidance).

- **Risks observed in this chunk**:
  - Multiple untranslated/fuzzy entries in newer areas (`text-utils/bits.c`, parts of `column.c`, `more.c`) may cause mixed-language output.
  - Placeholder mismatch risk is high in fuzzy entries copied from unrelated prior strings (e.g., reused translations originally for different options).
  - Large `#~` obsolete tail suggests ongoing command-option evolution; stale translations can mislead maintainers during future merges if not pruned/reviewed.
  - Pager/help text is dense and command-specific; small translation inaccuracies can change operational meaning.

- **Study notes**:
  - Prioritize reviewing fuzzy/untranslated entries for `bits`, `column` JSON/table options, and `more` secure/help text.
  - Run format checks (`msgfmt --check-format`) to catch `%`-specifier mismatches early.
  - Treat `#~` as historical context only; active runtime strings are non-`#~` entries.
  - For this chunk specifically, focus on correctness of new option descriptions and tree/JSON/table terminology consistency.
