# Research: sources/base-system/util-linux/po/sv.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/sv.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/sv.po/chunk-cc6bac50dd09-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/sv.po/chunk-cc6bac50dd09-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/sv.po/chunk-cc6bac50dd09-00003-of-00004_research.md` |
| 4 | 786432-1003724 | `Docs/researches/chunks/sources/base-system/util-linux/po/sv.po/chunk-cc6bac50dd09-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cc6bac50dd09-00001-of-00004`

## `sources/base-system/util-linux/po/sv.po` (chunk `00001/00004`)

**Purpose**
- Swedish gettext catalog for `util-linux`, mapping English UI/CLI strings (`msgid`) to Swedish (`msgstr`) across many binaries and libraries.
- This chunk is the beginning of the file and includes header metadata plus a large set of translations for disk/partition/fs/mount/login tooling.

**Important symbols and configuration**
- PO header defines localization behavior and provenance:
  - `Project-Id-Version: util-linux 2.41.2-rc1`
  - `POT-Creation-Date`, `PO-Revision-Date`, translator/team fields
  - `Language: sv`, `Content-Type: utf-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Key PO mechanics present:
  - `#, c-format` entries (format-string safety critical)
  - `msgid_plural`/`msgstr[0|1]` plural handling
  - `#, fuzzy` markers (needs review)
  - Source references like `#: disk-utils/fdisk.c:...` linking strings to code locations.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale loading.
- Upstream util-linux source modules (disk-utils, libfdisk, libmount, login-utils, etc.) that emit these message IDs.
- Translator workflow tooling (header shows Poedit usage).

**Integration role**
- Acts as a cross-component localization layer for user-facing errors/help/messages.
- Compiled into Swedish `.mo` catalogs and loaded at runtime when locale is `sv`.
- High coverage in this chunk for partitioning/mount/fsck paths, so translation quality here directly affects safety-sensitive CLI flows.

**Risks observed in this chunk**
- Multiple `fuzzy` entries indicate potentially stale or unverified translations.
- Some `msgstr` values are empty, implying fallback to English at runtime.
- Format-string drift risk in `c-format` messages if placeholders diverge from `msgid`.
- Terminology consistency issues are visible (mixed phrasing for similar operations), which can confuse operators.
- The chunk ends mid-file, so quality/completeness assessment is incomplete until chunks `00002-00004` are reviewed.

**Study notes**
- Most strings here are operational and failure-path text; prioritize QA on destructive/storage commands (`fdisk`, `sfdisk`, `partx`, `mkswap`, `mkfs*`).
- Next pass should focus on:
  - validating all `fuzzy` and empty translations,
  - placeholder parity checks for all `c-format` entries,
  - consistency of key terms (partition, sector, label, mount, swap) across related commands.

### Chunk 2: `chunk-cc6bac50dd09-00002-of-00004`

## CHUNK Notes — `sources/base-system/util-linux/po/sv.po` (bytes 262144–524288)

### Purpose
This chunk is a **Swedish gettext catalog segment** for util-linux, mapping `msgid` (upstream English UI strings) to `msgstr` (Swedish translations) for many commands (`login-utils`, `lsfd-cmd`, `misc-utils`, `schedutils`, `sys-utils`).

### Important symbols / configuration
- `#:` source references (e.g., `login-utils/login.c:1347`) bind each string to exact code locations.
- `#, c-format` marks format-string entries requiring placeholder integrity (`%s`, `%d`, `%ju`, etc.).
- `#, fuzzy` marks translations needing review; these are likely stale after upstream text changes.
- Pluralized entries use `msgid_plural` + `msgstr[0]/msgstr[1]`.
- CLI/help text coverage is broad: options, errors, warnings, and usage blocks.

### Dependencies
- Depends on **gettext/msgfmt** tooling and util-linux i18n build flow.
- Content depends on many util-linux modules (not code in this file, but referenced by path), including:
  - auth/session tools (`login`, `su`, `sulogin`, `newgrp`, `vipw`)
  - inspection/reporting tools (`lsblk`, `findmnt`, `lsfd`, `dmesg`, `lslocks`)
  - scheduler/sysadmin tools (`chrt`, `ionice`, `taskset`, `uclampset`, `blkdiscard`, `blkzone`, etc.)

### Integration role
- This file is a **UI contract layer**: it does not change logic, but directly affects operator-facing behavior, usability, and troubleshooting quality in Swedish locales.
- It tracks upstream feature evolution (new flags, new commands, changed usage syntax) through updated msgids.

### Risks observed in this chunk
- Multiple `fuzzy` and some untranslated/English `msgstr` entries suggest localization lag.
- High risk of **format-specifier mismatch** in `c-format` strings when upstream text changes.
- Help/usage drift risk: translated option descriptions can become semantically outdated (especially for newly added flags like JSON, new argument names, revised syntax).
- Terminology inconsistency across tools (e.g., mixed translations for similar concepts like raw/json/filter/context) can reduce operator clarity.

### Study notes
- Prioritize review of:
  1. all `#, fuzzy` entries,
  2. entries with empty or English `msgstr`,
  3. `c-format` strings for placeholder parity/order.
- This chunk shows significant updates around:
  - modern output modes (`--json`, `--hyperlink`, `--summary`),
  - namespace/process tooling (`getino`, pidfd-related messages),
  - storage/device introspection command help growth.
- For research continuity, compare this chunk with adjacent chunks to identify whether fuzzy/untranslated density is localized or systemic across `sv.po`.

### Chunk 3: `chunk-cc6bac50dd09-00003-of-00004`

## File: `sources/base-system/util-linux/po/sv.po` (chunk `00003/00004`)

### Purpose
This chunk is part of the Swedish gettext catalog for `util-linux`. It localizes CLI help, diagnostics, and runtime status output for many tools (for example `eject`, `fallocate`, `flock`, `hwclock`, `ipc*`, `lscpu`, `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon`, `script`, `agetty`, `setterm`).

### Important symbols/configuration
- `msgid` / `msgstr`: source English strings mapped to Swedish.
- `#:` source references: tie each string to exact C files/lines (for translator traceability).
- `#, c-format`: format-string contract must be preserved (`%s`, `%d`, `PRI*` macros, ordering).
- `#, fuzzy`: marks uncertain/outdated translations needing review.
- Plural entries (`msgid_plural`, `msgstr[0]`, `msgstr[1]`) are present and must align with Swedish plural rules.
- Some entries in this chunk are untranslated (`msgstr ""`) or partially stale.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and locale runtime loading.
- Tight dependency on upstream `util-linux` source strings; option text changes in C code require PO updates.
- Runtime dependency on correct format placeholders and escaping from libc/printf behavior.

### Integration role
- This file is a cross-cutting UX layer for nearly all `util-linux` binaries.
- It affects installer/live-system usability, debugging clarity, and admin safety for Swedish-speaking users.
- Because messages include command usage and operational errors, translation quality directly influences operator actions.

### Risks observed in this chunk
- `fuzzy` entries indicate potential drift from current CLI semantics.
- Empty `msgstr` entries mean fallback to English in localized sessions.
- High-risk areas are `c-format` lines: placeholder mismatch can cause runtime formatting errors or wrong output.
- Terminology inconsistency appears in places (for example mixed wording for similar concepts, and at least one apparent typo like `SCIS-utmatning` where `SCSI` is expected).
- Option/help text evolves quickly (examples: new flags in `mount`, `flock`, `irqtop`, `setpriv`, `unshare`); stale translations can mislead users.

### Study notes
- Prioritize QA on `#, fuzzy` and empty `msgstr` entries first.
- Run `msgfmt --check-format` and targeted smoke tests for commands with many `c-format` strings (`hwclock`, `lscpu`, `mount`, `setpriv`, `script`).
- Compare source-referenced command help blocks against current upstream options to catch semantic drift.
- Normalize repeated technical terms (namespace, mount, lock, timeout, capability) for consistency across tools.

### Chunk 4: `chunk-cc6bac50dd09-00004-of-00004`

### `sources/base-system/util-linux/po/sv.po` (chunk `00004/00004`)

**Purpose**
- Swedish gettext catalog entries for `util-linux`, covering user-facing CLI help/error text for `term-utils/*` and `text-utils/*` (e.g., `setterm`, `wall`, `write`, `column`, `hexdump`, `more`, `pg`, `ul`, etc.).
- This chunk is the tail of the PO file and includes active translations plus a large obsolete history block.

**Important symbols / configuration patterns**
- Standard PO fields: `msgid` (source English), `msgstr` (Swedish translation), source refs (`#: file:line`).
- Flags seen here:
  - `#, c-format` for printf-style placeholders (must preserve `%s`, `%d`, etc.).
  - `#, fuzzy` for uncertain/outdated translations needing review.
  - `msgid_plural` with `msgstr[0]`, `msgstr[1]` plural forms.
  - `#~` obsolete entries (kept for history, not active runtime strings).
- Some active entries remain untranslated (`msgstr ""`), e.g. certain newer `column` options.

**Dependencies**
- Depends on gettext/libintl PO->MO pipeline and runtime locale selection (`sv`).
- Tight coupling to upstream source strings referenced from C files; when source `msgid` changes, PO entries can become fuzzy/obsolete.

**Integration role**
- Feeds localized help, prompts, warnings, and errors across many util-linux binaries.
- Particularly important for command UX consistency in Swedish environments (CLI docs, argument errors, security-mode restrictions, terminal capability failures).

**Risks**
- Placeholder integrity risk in `c-format` entries if `%` tokens drift.
- `fuzzy` or empty `msgstr` can cause mixed-language output or incorrect wording.
- Option/help text formatting is whitespace/newline-sensitive; misalignment can reduce readability.
- Large obsolete section increases maintenance noise and can hide what is actually active.

**Study notes**
- Prioritize review of active `fuzzy` and empty translations in this chunk (`column`, `more`, `wall` examples appear).
- Validate `c-format` entries with automated msgfmt checks.
- Distinguish active vs obsolete blocks during audits; do not “fix” `#~` unless intentionally reviving entries.
- This chunk shows ongoing upstream churn: newer options/messages coexist with legacy retained text.
