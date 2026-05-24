# Research: sources/base-system/util-linux/po/it.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/it.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/it.po/chunk-b9419ea7e977-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/it.po/chunk-b9419ea7e977-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/it.po/chunk-b9419ea7e977-00003-of-00004_research.md` |
| 4 | 786432-906571 | `Docs/researches/chunks/sources/base-system/util-linux/po/it.po/chunk-b9419ea7e977-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b9419ea7e977-00001-of-00004`

### `sources/base-system/util-linux/po/it.po` (CHUNK `00001/00004`)

**Purpose**
- Italian gettext catalog for `util-linux`, mapping English `msgid` strings to Italian `msgstr`.
- Covers user-facing text across many low-level tools (`fdisk`, `sfdisk`, `cfdisk`, `mkswap`, `mount`/`umount`, `login` utilities, etc.), including warnings and destructive-operation prompts.

**Important symbols / configuration in this chunk**
- PO header metadata:
  - `Project-Id-Version: util-linux-ng 2.13.1-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2008-04-18`
  - `Language: it`, UTF-8 content.
- Standard gettext structure:
  - `#: path:line` source references.
  - Flags like `#, fuzzy` and `#, c-format`.
  - `msgid` / `msgstr` pairs.
- Catalog includes:
  - CLI usage/help text.
  - Error paths and validation messages.
  - Partition type names (GPT/MBR enums from `include/pt-gpt-partnames.h`, `include/pt-mbr-partnames.h`).

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and util-linux NLS build flow.
- Runtime locale selection (`LANG=it*`) and libc gettext lookup.
- Tight coupling to upstream source strings: when `msgid` changes, this catalog must be merged/refreshed.

**Integration role**
- Central Italian localization layer for many binaries in one catalog.
- Affects operator comprehension for storage and system-admin commands, including irreversible actions (partition writes, wipe/discard flows, swap setup, mount errors).

**Risks observed in this chunk**
- High translation drift: POT is 2026, PO revision is 2008.
- Many entries are `fuzzy` or empty `msgstr`, implying fallback to English or potentially incorrect Italian.
- Some fuzzy mappings appear semantically wrong (example pattern: generic “invalid …” mapped to old “id non valido”), risky for diagnostics clarity.
- `c-format` strings require strict placeholder parity; stale translations can cause runtime formatting issues if unchecked.
- This chunk ends mid-entry (partial file view), so completeness cannot be concluded yet.

**Study notes / next checks**
- Run quality passes:
  - `msgfmt -c` for format-string validation.
  - `msgattrib --untranslated --fuzzy` to quantify gaps.
- Prioritize reviewing strings tied to destructive operations and safety prompts (`fdisk/sfdisk/cfdisk/mkswap`).
- Confirm yes/no localized prompts remain compatible with parser behavior (`rpmatch`-style interactions in some tools).

### Chunk 2: `chunk-b9419ea7e977-00002-of-00004`

## `sources/base-system/util-linux/po/it.po` (chunk `b9419ea7e977-00002-of-00004`)

**Purpose**
- Italian gettext catalog for `util-linux` user-facing strings.
- This chunk is mostly CLI help text, diagnostics, and column descriptions for many binaries (`login-utils`, `misc-utils`, `schedutils`, `sys-utils`).

**Important symbols / configuration cues**
- `msgid` / `msgstr`: source English string and Italian translation.
- `#, fuzzy`: translation needs review; often auto-carried and potentially incorrect.
- `msgid_plural` / `msgstr[0|1]`: plural handling (Italian plural forms apply globally via PO header, not visible in this chunk).
- `#, c-format`: format-string contract must preserve placeholders/order/types.
- Inline maintainer notes like `# FIXME UPSTREAM: unqote` indicate known upstream text issues/typos being tracked.

**Dependencies**
- Runtime: GNU gettext/libintl locale loading (`it` locale selection at runtime).
- Build/tooling: gettext pipeline (`xgettext`, `msgmerge`, `msgfmt`) and source references back to C files (e.g., `login-utils/lslogins.c`, `misc-utils/lsblk.c`, `sys-utils/hwclock.c`).

**Integration role**
- Central localization layer shared by many commands (`lslogins`, `su`, `sulogin`, `lsfd`, `findmnt`, `lsblk`, `dmesg`, `fstrim`, `hwclock`, etc.).
- Impacts help UX, safety prompts, error clarity, and script/operator interpretation in Italian environments.

**Risks observed in this chunk**
- High volume of empty `msgstr ""` means fallback to English or untranslated output.
- Many `fuzzy` entries look semantically wrong (some translated with unrelated legacy strings), which can mislead users.
- Security/destructive-path text appears here (`wipefs`, `blkdiscard`, auth/session tools); mistranslation risk is operationally significant.
- `c-format` entries must be validated carefully to avoid placeholder mismatch regressions.
- Chunk ends mid-entry, so local consistency cannot be fully verified from this slice alone.

**Study notes / next checks**
- Prioritize review of `fuzzy` + empty translations for high-impact commands: `su/sulogin`, `wipefs`, `blkdiscard`, `findmnt`, `lsblk`, `dmesg`.
- Run `msgfmt --check` on `it.po` to catch format/plural issues.
- Diff against upstream `util-linux` `po/it.po` to resolve stale fuzzy strings and FIXME comments.
- Spot-check command help for option correctness where source wording changed (many new flags visible in this chunk).

### Chunk 3: `chunk-b9419ea7e977-00003-of-00004`

## `sources/base-system/util-linux/po/it.po` (chunk `524288-786432`)

### Purpose
Italian gettext catalog segment for util-linux. This chunk localizes user-facing CLI/help/error text for many `sys-utils`, `term-utils`, and `text-utils` programs (e.g., `ipcs`, `lsipc`, `lscpu`, `mount/umount`, `nsenter/unshare`, `swapon`, `script`, `more`, `column`).

### Important symbols/configuration in this chunk
- Standard PO keys: `msgid`, `msgstr`, source refs (`#: file:line`).
- Flags that matter for correctness:
  - `#, c-format` and `#, no-c-format` (format specifiers must match exactly).
  - plural entries (`msgid_plural` + `msgstr[0/1]`).
  - many `#, fuzzy` entries (translation marked uncertain/stale).
- Maintenance markers:
  - `# FIXME UPSTREAM: unqote` comments.
  - many obsolete entries prefixed with `#~` (historical strings kept for reference).
- Contains many empty `msgstr ""` (untranslated strings).

### Dependencies
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and locale runtime loading.
- Tight coupling to upstream C sources through source references and format placeholders (`%d`, `%ju`, `%<PRIu64>`, etc.).

### Integration role
- Part of util-linux i18n pipeline: compiled into binary `.mo` and loaded when `LANG/LC_MESSAGES=it*`.
- Affects help output, diagnostics, and machine-readable/legacy-sensitive messages shown by core system tools.

### Risks
- `fuzzy` or empty translations can degrade UX or fall back to English unexpectedly.
- Placeholder mismatch in `c-format` lines can cause runtime format issues.
- Changes to script-consumed output text (notably `ipcs` compatibility comments) can break downstream parsing expectations.
- Obsolete `#~` clutter may hide real gaps during review.
- Terminology inconsistency across many utilities in one catalog increases maintenance burden.

### Study notes
- Prioritize review of:
  - `c-format` + pluralized entries.
  - `ipcs/lsipc/mount/nsenter/unshare/swapon` sections (high operational impact).
- Run translation QA checks (`msgfmt --check-format`, fuzzy/untranslated reports).
- Track upstream TODO/FIXME notes and reconcile with current source strings after msgmerge updates.

### Chunk 4: `chunk-b9419ea7e977-00004-of-00004`

## `sources/base-system/util-linux/po/it.po` (chunk `b9419ea7e977-00004-of-00004`)

**Purpose**
- Italian gettext catalog content for `util-linux` user-facing CLI text.
- This tail chunk is dominated by `#~` obsolete entries and many `#, fuzzy` markers, so it mostly preserves historical translations rather than active strings.

**Important symbols / configuration**
- `msgid` / `msgstr`: source English string to Italian translation mapping.
- `#~`: obsolete translation unit (typically removed from active catalog output).
- `#, fuzzy`: translation uncertain/outdated; requires translator review.
- Heavy use of printf-style placeholders (`%s`, `%d`, `%llu`, `%m`, etc.) and escaped newlines that must stay format-compatible.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale resolution.
- util-linux command set (e.g., `mount`, `umount`, `fdisk`, `sfdisk`, `hwclock`, `login`, `shutdown`) that emits these messages.
- C library formatting behavior for placeholder rendering in translated strings.

**Integration role**
- Provides localized diagnostics/help text for many util-linux binaries in Italian environments.
- Even though this chunk is mostly obsolete/fuzzy material, it is part of translator workflow/history and affects maintenance/merging with upstream POT updates.

**Risks**
- Placeholder mismatches in translations can cause runtime format errors or broken output.
- Stale/obsolete messages can mislead maintainers during grep-based audits if not filtered.
- Inconsistent or old terminology across critical admin commands may reduce operator clarity in failure scenarios.
- Visible typos in historical strings indicate quality drift and potential carryover during merges.

**Study notes**
- Treat this chunk as archival-heavy, not a clean view of currently shipped messages.
- When validating quality, focus on non-obsolete entries and run format checks (`msgfmt --check-format`).
- For cleanup-oriented research, compare against current POT and consider obsolete pruning (`msgattrib --no-obsolete`) in dedicated maintenance workflows.
