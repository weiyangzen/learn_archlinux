# Research: sources/base-system/util-linux/po/et.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/et.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/et.po/chunk-90dcba745de9-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/et.po/chunk-90dcba745de9-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/et.po/chunk-90dcba745de9-00003-of-00004_research.md` |
| 4 | 786432-821683 | `Docs/researches/chunks/sources/base-system/util-linux/po/et.po/chunk-90dcba745de9-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-90dcba745de9-00001-of-00004`

## Chunk: `sources/base-system/util-linux/po/et.po` (bytes 0–262144)

**Purpose**
- Estonian (`et`) gettext catalog for `util-linux` user-facing messages.
- Maps English `msgid` strings to Estonian `msgstr` used by many CLI tools.

**Important symbols / configuration**
- PO header metadata is present:
  - `Project-Id-Version: util-linux 2.11r`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2002-05-19`
  - `Language: et`
  - `Content-Type: text/plain; charset=ISO-8859-15`
- Entry structure uses standard gettext markers:
  - Source refs: `#: path:line`
  - Flags: `#, c-format`, `#, fuzzy`
  - Singular/plural blocks: `msgid` / `msgid_plural` with `msgstr[0]`, `msgstr[1]`
- This chunk includes a very large cross-module surface: `disk-utils/*`, `libfdisk/*`, `libmount/*`, `login-utils/*`, `sys-utils/*`, `misc-utils/*`, `include/*`.

**Dependencies**
- Build/runtime localization stack: gettext tools (`msgfmt`, `msgmerge`) and libintl-compatible runtime lookup.
- Tight coupling to upstream source strings: any changed `msgid` requires merge/update.
- Encoding-dependent rendering because file declares `ISO-8859-15`.

**Integration role**
- Provides localized diagnostics/help for critical system utilities (`fdisk`, `sfdisk`, `mount` paths in `libmount`, `fsck`, `mkfs*`, `login/chsh/chfn`, etc.).
- Affects UX, error comprehension, and operator safety for storage/admin commands.
- Used at runtime when locale selects Estonian.

**Risks observed in this chunk**
- High staleness risk: revision date is old (2002) while POT is recent (2026).
- Many untranslated entries (`msgstr ""`) and many `fuzzy` entries indicate uncertain/obsolete translations.
- Semantic mismatch examples exist (e.g., English “not enough arguments” mapped to Estonian “too many arguments”), which can mislead users.
- Encoding mismatch/mojibake risk is visible in text artifacts, likely from legacy charset handling.
- `c-format` entries require placeholder parity; bad translations can cause runtime formatting issues or incorrect output.

**Study notes**
- Prioritize QA on safety-critical strings (partitioning, wiping, mount/fsck warnings).
- Run gettext validation (`msgfmt -c`) and placeholder checks.
- Consider charset modernization to UTF-8 with careful conversion/testing.
- Because this is chunk `1/4`, conclusions are partial; remaining chunks may define additional headers/forms or newer entries.

### Chunk 2: `chunk-90dcba745de9-00002-of-00004`

## CHUNK Research Notes — `sources/base-system/util-linux/po/et.po` (bytes `262144-524288`)

- **Purpose**
  - This chunk is part of the Estonian gettext catalog for util-linux (`et.po`).
  - It localizes runtime messages, errors, and `--help` text for many tools (notably `login-utils/*`, `lsfd-cmd/*`, `misc-utils/*`, `schedutils/*`, `sys-utils/*`).

- **Important symbols / configuration in this chunk**
  - `msgid` / `msgstr`: source English string and Estonian translation.
  - Source references (`#:`) map each string to exact C files/lines (for example `login-utils/su-common.c`, `misc-utils/lsblk.c`, `sys-utils/dmesg.c`).
  - Flags:
    - `#, c-format`: translation must preserve printf placeholders and types.
    - `#, fuzzy`: translation is tentative/outdated and needs review.
  - Plural handling appears via `msgid_plural` + `msgstr[0]`, `msgstr[1]`.
  - Many entries are currently untranslated (`msgstr ""`) in this slice.

- **Dependencies**
  - Depends on GNU gettext tooling and runtime locale loading.
  - Tied to util-linux command sources referenced in comments; string changes in C files drive PO updates.
  - Formatting safety depends on `msgfmt` checks (`c-format`, plural form consistency).

- **Integration role**
  - Acts as a shared localization layer across many executables; one PO file feeds user-visible text for broad command surface.
  - Critical for CLI UX parity: option descriptions, diagnostics, and security-relevant warnings (`su`, `sulogin`, `wipefs`, `blkdiscard`, etc.) are translated here.

- **Risks observed in this chunk**
  - High count of `fuzzy` and empty `msgstr` means mixed-language output and potentially stale wording.
  - `c-format`/plural mismatches are a correctness risk (broken formatting or runtime issues if placeholders diverge).
  - Apparent mojibake in excerpted `msgstr` content suggests encoding/display-path risk during editing/review.
  - Help text/options are dense; minor translation mistakes can mislead operational commands.

- **Study notes**
  - Prioritize review of:
    - `c-format` and plural entries first.
    - Security/operational messages (`su`, `sulogin`, destructive storage commands).
    - Option help blocks where mutual exclusivity/constraints are documented.
  - For this file, useful follow-up checks are `msgfmt --check` and targeted grep of `#, fuzzy` / empty `msgstr` to quantify remaining translation debt.

### Chunk 3: `chunk-90dcba745de9-00003-of-00004`

## CHUNK: `sources/base-system/util-linux/po/et.po` (bytes `524288-786432`)

### Purpose
This chunk is part of the Estonian gettext catalog for `util-linux`. It localizes CLI help text, diagnostics, and status output for many binaries (not source logic), notably `losetup`, `lscpu*`, `lsipc`, `lsmem`, `lsns`, `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, `zramctl`, `agetty`, `script*`, `setterm`, `wall/write`, `column`, `more`, `pg`, etc.

### Important symbols/configuration seen
- `msgid` / `msgstr`: source English string to Estonian translation mapping.
- `#:` references (e.g., `sys-utils/lscpu.c:1201`): exact producer callsites in code.
- Flags:
  - `#, c-format`: translation must preserve format specifiers (`%s`, `%d`, `%<PRIu64>`, positional `%1$s`).
  - `#, fuzzy`: translation is tentative/outdated and may be ignored or require review.
- Plurals: `msgid_plural` with `msgstr[0]`, `msgstr[1]`.
- Obsolete history: `#~ msgid` / `#~ msgstr` entries at end (retained old strings).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and libc locale runtime (`setlocale`, `gettext`).
- Tight coupling to upstream util-linux source string stability; line references and exact format tokens matter.

### Integration role
This file is a distribution-facing UX layer: it controls localized output quality for core system tools without changing behavior. It is consumed at build/install time into binary `.mo` catalogs and used at runtime when locale is Estonian.

### Risks
- Many untranslated/empty `msgstr` entries in this chunk reduce localization coverage.
- Heavy presence of `fuzzy` entries risks stale or semantically wrong messages.
- Encoding artifacts (visible mojibake in old Estonian text) suggest charset/history issues.
- Any `c-format` placeholder mismatch can cause runtime formatting errors or broken messages.
- Option/help text translation must avoid altering literal tokens users type.

### Study notes
- Prioritize QA on `c-format` and plural entries first.
- Run `msgfmt --check-format` and fuzzy review passes before release.
- Obsolete `#~` content indicates churn; useful for history, but should not be treated as active translations.

### Chunk 4: `chunk-90dcba745de9-00004-of-00004`

### CHUNK Notes: [sources/base-system/util-linux/po/et.po](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/po/et.po)

**Purpose**
This chunk is part of the Estonian (`et`) gettext catalog for `util-linux`, containing CLI/help/error strings for many tools (`fdisk`, `hwclock`, `login`, `shutdown`, `fsck`, etc.). In this specific range, most entries are marked obsolete (`#~`) and many are flagged `fuzzy`, so it reads as historical translation residue rather than active, cleanly maintained strings.

**Important symbols/configuration**
- `msgid` / `msgstr`: source-to-translation mapping units.
- `#~`: obsolete entries retained by gettext history; generally not active output strings.
- `#, fuzzy`: translation exists but is unverified/outdated versus current source text.
- Format placeholders are dense and critical: `%s`, `%d`, `%1$s`, escaped newlines, multi-line usage blocks.
- Manpage references in help text (`swaplabel(8)`, `findmnt(1)`, `lsblk(8/1)`, `mount(8)`) indicate wide command coverage.

**Dependencies**
- GNU gettext toolchain (`msgmerge`, `msgfmt`) for merge/validation/compilation.
- `util-linux` runtime i18n path via locale/libintl.
- Locale environment (`LANG`, `LC_MESSAGES`) determines whether these strings are used.

**Integration role**
- Provides localized operator-facing UX across system-critical commands (partitioning, auth/login flow, clock/time, mount/shutdown).
- Even though this chunk is mostly obsolete/fuzzy, it reflects prior message inventory and can affect translator workflow during future merges.

**Risks**
- Placeholder mismatch risk in translations (`%` tokens) can break formatting or cause runtime warnings/errors.
- Visible mojibake-like characters (`�`) suggest encoding/history issues; could degrade readability for Estonian users.
- High stale-content density (`#~`, `fuzzy`) increases maintenance overhead and can hide real untranslated regressions.
- Critical-command messaging quality matters operationally (e.g., shutdown/login/fdisk warnings).

**Study notes**
- Treat this chunk as largely archival; prioritize review of non-obsolete entries in other chunks.
- Verify header metadata elsewhere in file (`Content-Type` charset, plural forms) before judging encoding issues conclusively.
- Run validation checks when possible: `msgfmt --check --check-format` on `et.po`.
- Audit format-heavy entries first (usage/help/warnings) due to highest breakage risk.
