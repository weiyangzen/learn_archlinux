# Research: sources/base-system/util-linux/po/gl.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/gl.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/gl.po/chunk-9c11d1054420-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/gl.po/chunk-9c11d1054420-00002-of-00003_research.md` |
| 3 | 524288-717359 | `Docs/researches/chunks/sources/base-system/util-linux/po/gl.po/chunk-9c11d1054420-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9c11d1054420-00001-of-00003`

## `sources/base-system/util-linux/po/gl.po` (chunk 1/3)  

### Purpose
Galician (`gl`) gettext catalog for util-linux user-facing strings. It localizes CLI help text, prompts, warnings, and error messages across many util-linux binaries and libraries.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version: util-linux-ng 2.18-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2010-08-23`
  - `Language: gl`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
- Translation entry structure:
  - `msgid` (source English), `msgstr` (Galician target)
  - Flags like `#, fuzzy` indicate uncertain/outdated translations
  - Source references (`#: path/file.c:line`) map strings to code locations
- This chunk includes many strings from:
  - disk/partition tools (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `blockdev`, `mkswap`, `mkfs.*`, `fsck.*`)
  - login/session tools (`login`, `su`, `sulogin`, `chfn`, `chsh`, `lslogins`, `last`)
  - core libs (`libfdisk`, `libmount`, shared `include/*.h` text)

### Dependencies
- GNU gettext tooling and runtime locale loading.
- Build/update pipeline using POT extraction from util-linux source.
- Tight coupling to upstream C sources via source-line references.

### Integration role
Acts as the Galician localization layer for nearly all util-linux command families. Runtime UX in `LANG=gl*` depends on this file for consistency and safety-critical messaging (especially partitioning and filesystem operations).

### Risks observed in this chunk
- **Staleness mismatch:** POT date is 2026 while PO revision is 2010, suggesting long-lagged maintenance.
- **Coverage gaps:** many `msgstr ""` entries (untranslated strings).
- **Potentially wrong mappings:** numerous `fuzzy` entries, including critical operation messages.
- **Operational clarity risk:** untranslated/incorrect warnings in destructive tools (`fdisk/sfdisk/cfdisk/mkswap`) can increase user error risk.

### Study notes
- Prioritize auditing `fuzzy` and empty translations in high-risk command paths first (partition table writes, wipe/discard, mount/fsck failures).
- Validate pluralized entries and `%` format placeholders for correctness (`%s`, `%ju`, `%<PRIu64>`).
- Because this is chunk `1/3`, final quality assessment (totals, consistency patterns) requires reviewing the remaining chunks.

### Chunk 2: `chunk-9c11d1054420-00002-of-00003`

## `sources/base-system/util-linux/po/gl.po` (chunk `chunk-9c11d1054420-00002-of-00003`)

**Purpose**
- This chunk is a GNU gettext PO localization segment for Galician (`gl`) in util-linux.
- It maps English UI/help/error strings (`msgid`) from many binaries to Galician `msgstr` values.

**Important symbols/configuration seen**
- Standard PO constructs: `msgid`, `msgstr`, source refs (`#:`), flags (`#, fuzzy`), and `c-format`.
- Many entries are currently untranslated (`msgstr ""`) or marked fuzzy, especially for newer command features.
- Includes pluralized entries (`msgid_plural`, `msgstr[0]`, `msgstr[1]`) and many format-heavy strings (`%s`, `%d`, `%<PRId64>`, etc.).

**Dependencies**
- Depends on gettext tooling and runtime locale resolution.
- Tied directly to source callsites across util-linux components (`lsfd`, `blkid`, `findmnt`, `lsblk`, `kill`, `dmesg`, `hwclock`, `ipc*`, schedutils, etc.).

**Integration role**
- Central i18n layer for user-facing CLI text: usage/help output, column descriptions, diagnostics, warnings, and runtime errors.
- This file provides translation coverage across many subcommands, so quality here affects broad UX consistency.

**Risks**
- `fuzzy` entries may be outdated relative to current source semantics.
- Empty `msgstr` values cause fallback to English, producing mixed-language output.
- Format-string mismatches in translated entries can cause runtime formatting issues; `c-format` lines are especially sensitive.
- Terminology consistency risk across many tools (filesystem/device/process/network concepts).

**Study notes**
- Validate with `msgfmt --check` (and ideally `--check-format`) to catch format/plural issues.
- Prioritize high-frequency commands and safety-critical messages (`wipefs`, `blkdiscard`, `mount/findmnt`, `kill`, `dmesg`).
- Review fuzzy/empty entries first; this chunk suggests substantial untranslated surface for newer util-linux features.

### Chunk 3: `chunk-9c11d1054420-00003-of-00003`

## `sources/base-system/util-linux/po/gl.po` (chunk `524288-717359`)

- **Purpose**: Galician (`gl`) gettext catalog entries for `util-linux`, covering user-facing help text, errors, and status output across many tools (`lsipc`, `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, `script*`, `more/pg`, etc.).
- **Important symbols/configuration**: Uses standard PO primitives: `msgid`/`msgstr`, source refs (`#:`), flags like `#, fuzzy` and `#, c-format`, plural handling (`msgid_plural`, `msgstr[0/1]`), and obsolete entries (`#~ ...`) at the end. Empty `msgstr ""` and many `fuzzy` markers indicate incomplete/uncertain translations.
- **Dependencies**: Depends on GNU gettext toolchain and runtime locale selection; entries map directly to strings in referenced C files under `sys-utils/`, `term-utils/`, and `text-utils/`.
- **Integration role**: This file is the localization layer for CLI UX. When locale is `gl`, these strings replace English originals; if missing/fuzzy at build/runtime policy, output may fall back to English.
- **Risks**:  
  - Format-string safety risk if `%` specifiers or plural forms are altered incorrectly in translated `msgstr` for `c-format` entries.  
  - CLI usability risk from untranslated/inaccurate options/help text, especially for complex namespace/mount/security commands.  
  - Quality drift visible from large obsolete (`#~`) block and many fuzzy entries, suggesting sync lag with upstream source strings.
- **Study notes**: Focus next review pass on high-impact command families in this chunk (`mount/umount`, `nsenter/unshare`, `setpriv`, `script*`), validate placeholder parity and newline structure, then triage fuzzy/empty entries before obsolete cleanup.
