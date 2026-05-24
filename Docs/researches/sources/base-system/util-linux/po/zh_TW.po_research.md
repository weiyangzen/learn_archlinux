# Research: sources/base-system/util-linux/po/zh_TW.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/zh_TW.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/zh_TW.po/chunk-f8b465fa3273-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/zh_TW.po/chunk-f8b465fa3273-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/zh_TW.po/chunk-f8b465fa3273-00003-of-00004_research.md` |
| 4 | 786432-978895 | `Docs/researches/chunks/sources/base-system/util-linux/po/zh_TW.po/chunk-f8b465fa3273-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f8b465fa3273-00001-of-00004`

### `sources/base-system/util-linux/po/zh_TW.po` (chunk `f8b465fa3273-00001-of-00004`)

**Purpose**
- Traditional Chinese (`zh_TW`) gettext catalog for `util-linux` CLI messages.
- Maps English `msgid` strings to localized `msgstr` used by many utilities (`fdisk`, `sfdisk`, `cfdisk`, `mount`, `login`, etc.).

**Important symbols / configuration in this chunk**
- PO header metadata:
  - `Project-Id-Version: util-linux 2.23.1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2013-06-07`
  - `Language: zh_TW`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translation units use:
  - `msgid` / `msgstr`
  - flags like `#, fuzzy` and `#, c-format`
  - source references (`#: disk-utils/...`, `libfdisk/...`, `libmount/...`, etc.)
- Large catalog coverage in this chunk includes disk partitioning, filesystem tools, mount/login flows, and partition-type name tables (`include/pt-gpt-partnames.h`, `include/pt-mbr-partnames.h`).

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgfmt`, `msgmerge`) and locale runtime (`LC_MESSAGES`, `LANG`).
- Tight coupling to exact source strings from many util-linux subprojects; changed `msgid` values require merge/update.

**Integration role**
- Acts as a cross-cutting UX layer for nearly all user-facing diagnostics/help text in util-linux.
- Critical for safety-sensitive commands (partitioning, swap, mount) because warning clarity directly affects operator decisions.

**Risks observed in this chunk**
- Many entries are marked `fuzzy` or have empty `msgstr`, so runtime may fall back to English or stale wording.
- Header shows very old translation revision date vs recent POT date, implying likely drift.
- `c-format` messages are high risk if placeholders become mismatched during updates.
- Some translated wording appears awkward/inconsistent for destructive operations; this can reduce warning clarity.

**Study notes**
- For maintenance, prioritize:
  - safety/confirmation prompts (`write partition table`, `wipe`, `discard`, `mount` failures),
  - `c-format` entries,
  - fuzzy/untranslated entries.
- Because this is chunk `1/4`, final quality judgment needs remaining chunks before completeness/consistency conclusions.

### Chunk 2: `chunk-f8b465fa3273-00002-of-00004`

### [sources/base-system/util-linux/po/zh_TW.po](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/po/zh_TW.po) (chunk `262144-524288`)

- **Purpose**: Traditional Chinese (`zh_TW`) gettext catalog for util-linux CLI text, especially help text, diagnostics, and status output across many tools (`login-utils`, `lsfd`, `findmnt`, `lsblk`, `dmesg`, `hwclock`, `ipc*`, `schedutils`, etc.).
- **Important symbols/configuration**: Uses standard PO structures (`msgid`, `msgstr`, `msgid_plural`, `msgstr[0]`), source mapping comments (`#:`), translator state flags (`#, fuzzy`), and format-safety markers (`c-format`). This chunk has many `fuzzy` or empty `msgstr`, indicating incomplete or stale localization.
- **Dependencies**: Tied to source strings extracted from C files in util-linux; runtime depends on gettext/libintl locale loading. Format tokens (`%s`, `%d`, `%<PRId64>`, `%ju`, etc.) must stay compatible with upstream C format expectations.
- **Integration role**: Central i18n layer for Traditional Chinese CLI UX; affects command help/usage and operational errors. Broad cross-subsystem coverage means one PO file quality issue can impact many binaries.
- **Risks**:  
  - Placeholder/order mismatches can cause malformed output or runtime formatting issues.  
  - `fuzzy` translations may be semantically wrong for newer options/behaviors.  
  - Empty `msgstr` entries fall back to English, creating mixed-language UX.  
  - Safety-relevant warnings (destructive ops like `blkdiscard`, `wipefs`, `fstrim`) may be mistranslated or unclear.
- **Study notes**: Prioritize review of `fuzzy` and blank entries for high-impact tools and destructive commands; verify plural handling and all `c-format` placeholders against referenced source lines before accepting translation updates.

### Chunk 3: `chunk-f8b465fa3273-00003-of-00004`

## CHUNK Notes: `sources/base-system/util-linux/po/zh_TW.po` (bytes 524288–786432)

### Purpose
This chunk is a Traditional Chinese (`zh_TW`) GNU gettext catalog for `util-linux` CLI text: help output, status labels, error messages, and interactive prompts across many utilities.

### Important symbols / structure
- `#: path:line` maps each message to C sources (e.g., `sys-utils/ipcs.c`, `lscpu.c`, `mount.c`, `unshare.c`, `term-utils/*`, `text-utils/*`).
- `msgid` = original English string; `msgstr` = zh_TW translation.
- `#, fuzzy` marks uncertain/outdated translations needing review.
- `msgid_plural` / `msgstr[0]` handles plural forms.
- `#~` entries are obsolete/deprecated historical translations.
- Some `msgstr ""` are empty (untranslated), meaning fallback behavior is likely needed at runtime.

### Dependencies
- Built/validated via gettext toolchain (`msgfmt`-style format checks).
- Strong runtime coupling to util-linux format strings in C (`%d`, `%u`, `%ju`, `%<PRIu64>`, tabs/newlines, etc.).
- Depends on locale selection at runtime (`LANG`/`LC_MESSAGES`) for activation.

### Integration role
- Provides localization for a very broad surface:
  - IPC tools: `ipcs`, `lsipc`
  - Interrupt/CPU/memory/ns tools: `irqtop`, `lsirq`, `lscpu`, `lsmem`, `lsns`
  - Mount/namespace tools: `mount`, `umount`, `nsenter`, `unshare`
  - Privilege/process tools: `setpriv`, `setarch`, `setsid`, `renice`, `prlimit`
  - Swap/zram/loop/watchdog: `swapon`, `swapoff`, `losetup`, `zramctl`, `wdctl`
  - Terminal/text tools: `agetty`, `script*`, `more`, `column`, `hexdump`, `pg`, etc.
- This file directly affects user-facing UX and script-consumed output in zh_TW environments.

### Risks
- High volume of `fuzzy` entries indicates drift from upstream English text.
- Potential placeholder/type mismatches in fuzzy entries (`%lu` vs `%ju`, spacing/tab/newline changes) can cause runtime formatting issues or broken output.
- Script-sensitive strings (explicitly noted in comments for `ipcs`) can break automation if wording/format shifts.
- Security/admin guidance text (`mount`, `nsenter`, `setpriv`, `swapon`) being mistranslated or stale can mislead operators.

### Study notes
- Prioritize review of:
  1. `fuzzy` + format-specifier-bearing strings.
  2. Empty `msgstr` in operational/error/help paths.
  3. Script-stable outputs (`ipcs` blocks) where format compatibility matters.
- Run strict format validation after edits and spot-check key utilities in a zh_TW locale.

### Chunk 4: `chunk-f8b465fa3273-00004-of-00004`

## `sources/base-system/util-linux/po/zh_TW.po` (chunk `f8b465fa3273-00004-of-00004`)

### Purpose
This chunk is Traditional Chinese (`zh_TW`) localization data for util-linux, in GNU gettext PO format.  
It is dominated by **obsolete entries** (`#~`) and many **fuzzy** translations, covering legacy/help/error strings for many tools (`mount`, `umount`, `fdisk/sfdisk/cfdisk`, `swapon/swapoff`, `hwclock`, `logger`, `hexdump`, etc.).

### Important symbols / configuration
- `msgid` / `msgstr`: source string and translated string.
- `#~`: obsolete/deactivated translation entries retained for history.
- `#, fuzzy`: translation marked uncertain/outdated by gettext workflow.
- Format placeholders (`%s`, `%d`, `%llu`, `%1$s` etc.) and escaped newlines are heavily used and must stay structurally aligned.
- Numerous CLI usage blocks and manpage refs (`foo(1)`, `foo(8)`), including option lists.

### Dependencies
- GNU gettext PO toolchain (extract/update/merge/compile flow).
- util-linux command sources that emit these message IDs.
- Locale loading at runtime via standard libc/gettext mechanisms.

### Integration role
- Provides zh_TW user-facing text for util-linux binaries.
- This chunk appears to be largely archival compatibility text rather than active strings, but still important for translation history and merge behavior.

### Risks
- High chance of stale/inaccurate UX due to many `fuzzy` + obsolete entries.
- Placeholder mismatch risk can cause runtime formatting issues if reactivated incorrectly.
- Some translations appear linguistically awkward or machine-like; potential clarity problems if promoted to active entries.
- Legacy option/help text may not match current command behavior if reused.

### Study notes
- Treat this chunk as mostly **historical translation residue**.
- If modernizing zh_TW locale quality, prioritize:
  1. Active (non-`#~`) entries first.
  2. Placeholder validation (`msgfmt --check-format`).
  3. Consistency pass for command options/manpage references.
- Useful signals for future cleanup: repeated legacy fdisk/mount messaging blocks and deprecated command usage text.
