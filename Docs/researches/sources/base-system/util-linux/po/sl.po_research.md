# Research: sources/base-system/util-linux/po/sl.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/sl.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/sl.po/chunk-05332c4c72ae-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/sl.po/chunk-05332c4c72ae-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/sl.po/chunk-05332c4c72ae-00003-of-00004_research.md` |
| 4 | 786432-898032 | `Docs/researches/chunks/sources/base-system/util-linux/po/sl.po/chunk-05332c4c72ae-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-05332c4c72ae-00001-of-00004`

## `sources/base-system/util-linux/po/sl.po` (chunk `05332c4c72ae-00001-of-00004`)

### Purpose
- Slovenian gettext catalog (`.po`) for `util-linux` user-facing text.
- Maps English `msgid` strings from many utilities/libraries to Slovenian `msgstr` translations.
- Covers CLI help text, prompts, warnings, errors, and partition/filesystem terminology.

### Important symbols / configuration in this chunk
- PO header metadata:
  - `Project-Id-Version: util-linux 2.13-pre6` (very old project tag)
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2006-03-05`
  - `Content-Type: ... charset=ISO-8859-2`
- Core PO constructs:
  - `msgid` / `msgstr`
  - Source refs via `#:` (e.g., `disk-utils/*.c`, `libfdisk/src/*.c`, `libmount/src/*.c`, `login-utils/*.c`)
  - Flags like `#, fuzzy` and `#, c-format`
  - Plural entries (`msgid_plural` + `msgstr[0/1]`) appear in several places.
- Scope in this chunk is broad: disk tools (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`, `mkfs*`, `fsck*`), shared libs (`libfdisk`, `libmount`), and login/account tools.

### Dependencies
- Build/runtime i18n flow depends on gettext tooling (`msgfmt`, `xgettext`) and locale loading (`libintl` behavior in util-linux binaries).
- Tight coupling to source message keys: if English `msgid` changes, translation can go stale or drop unless merged/updated.
- `c-format` strings depend on format-placeholder compatibility with C printf semantics.

### Integration role
- Non-code asset, but directly affects operator UX, script readability, and troubleshooting quality in Slovenian locales.
- Centralized translation layer reused by many util-linux binaries; one file influences many commands.
- Critical for safety-sensitive workflows (partitioning/mounting), where prompt clarity matters.

### Risks observed in this chunk
- Many entries are `fuzzy` or empty `msgstr`, implying incomplete or outdated translation coverage.
- Metadata mismatch suggests long-term drift (`PO-Revision-Date` 2006 vs modern `POT-Creation-Date` 2026).
- Visible mojibake (`�`) indicates charset/encoding migration risk (legacy `ISO-8859-2` vs UTF-8 ecosystems).
- `c-format` translations can introduce runtime formatting errors if placeholders diverge.
- Inconsistent terminology across tools can confuse users during destructive operations (write/erase/repartition prompts).

### Study notes
- Treat this file as localization data, not behavior logic; validate with msgfmt checks and runtime locale smoke tests.
- Prioritize review of:
  - `#, fuzzy` entries
  - Empty translations
  - Safety prompts (`write table`, `wipe`, `discard`, `failed to ...`)
  - `c-format` and plural forms
- For modernization, a UTF-8 conversion + normalization pass should be evaluated carefully to avoid breaking historical translations.

### Chunk 2: `chunk-05332c4c72ae-00002-of-00004`

### `sources/base-system/util-linux/po/sl.po` (CHUNK `chunk-05332c4c72ae-00002-of-00004`)

**Purpose**
- This chunk is a Slovenian gettext catalog segment for util-linux CLI tools.
- It localizes help text, errors, warnings, and status output for many binaries (`login-utils/*`, `misc-utils/*`, `sys-utils/*`, `schedutils/*`).

**Important symbols/configuration**
- Core PO constructs in use: `msgid`, `msgstr`, `#, fuzzy`, `#, c-format`, `msgid_plural`, `msgstr[0..]`.
- Source mapping comments (`#: path:line`) tie each string to specific C callsites.
- Heavy option/help coverage (`--json`, `--raw`, `--noheadings`, `--filter`, etc.) means this file is part of user-facing CLI contract.
- Format-sensitive strings include complex specifiers (`%s`, `%d`, `%<PRId64>`, `%ju`) and embedded newlines.

**Dependencies**
- GNU gettext toolchain and locale loading at runtime.
- util-linux command implementations referenced in comments (e.g., `lsfd.c`, `findmnt.c`, `hwclock.c`, `dmesg.c`).
- Correct plural handling depends on Slovenian plural rules plus valid `msgstr[n]` entries.

**Integration role**
- Central localization layer for operational/system tools; impacts usability and safety messaging across account/login, storage, IPC, scheduling, and kernel diagnostics commands.
- Also acts as translation coverage indicator: many entries are still empty or fuzzy, so runtime may fall back to English.

**Risks observed in this chunk**
- Many `fuzzy`/empty translations: potential outdated or incorrect wording.
- Placeholder mismatch risk in `c-format` strings could break output or produce runtime format issues.
- Mojibake/encoding artifacts (`�`) appear in existing `msgstr` text, indicating possible charset/history issues.
- Security-critical messages (`bad security`, destructive ops, auth/session errors) may be mistranslated or untranslated, raising operator error risk.
- Option-description drift risk: translated text may not match current behavior as commands evolve.

**Study notes**
- Prioritize QA for high-impact tools in this chunk: `su/sulogin`, `blkdiscard/wipefs/fstrim`, `findmnt/lsblk`, `dmesg`, `hwclock`.
- Run automated checks for:
  - format specifier parity (`msgid` vs `msgstr`),
  - fuzzy/empty entry counts,
  - encoding validity (UTF-8),
  - plural completeness for `msgid_plural` blocks.
- For follow-up chunks, track whether untranslated/fuzzy density decreases or clusters by subsystem.

### Chunk 3: `chunk-05332c4c72ae-00003-of-00004`

## `sources/base-system/util-linux/po/sl.po` (CHUNK `chunk-05332c4c72ae-00003-of-00004`)

### Purpose
Slovenian gettext catalog for `util-linux` user-facing text.  
This chunk is dominated by translated CLI help, status, and error messages for many utilities (`ipcs`, `lsipc`, `irqtop/lsirq`, `losetup`, `lscpu`, `lsmem`, `lsns`, `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, `zramctl`, `agetty`, `script*`, `more/pg/column/hexdump`, etc.).

### Important symbols/configuration observed
- Gettext units: `msgid` / `msgstr`.
- Metadata flags:
  - `#, fuzzy` (translation uncertain/outdated).
  - `#, c-format` / `#, no-c-format` (format-string handling).
- Source mapping comments: `#: path/file.c:line`.
- Plural handling present: `msgid_plural` with `msgstr[0]`, `msgstr[1]`.
- Obsolete entries present at end (`#~`), indicating retired strings retained for translator history.

### Dependencies
- Build/runtime i18n pipeline: GNU gettext (`xgettext`, `msgfmt`) + libc/libintl locale loading.
- Tight coupling to upstream C source strings and format placeholders from many `util-linux` modules.

### Integration role
- Provides Slovenian UX for command help and diagnostics across core system tools.
- Directly affects operator comprehension for command usage, safety warnings, and error handling in localized environments.

### Risks in this chunk
- High count of `fuzzy` entries and many empty `msgstr ""` entries -> partial localization and potential inconsistency.
- Format-specifier drift risk in `c-format` strings (`%u/%d/%ju/%<PRI...>` changes across upstream updates).
- Evidence of encoding/mojibake-like glyph corruption (`�`) in displayed text; likely charset/path handling issue that should be verified in raw file.
- Some split key/value msgids (`"size="`, `"bytes="`, etc.) increase semantic mismatch risk if translators convert them into full sentences.
- Help text for newer options appears untranslated in many places, reducing usability parity.

### Study notes
- Prioritize QA on:
  1. `c-format` entries (strict placeholder parity).
  2. Plural forms (`msgid_plural` correctness).
  3. `fuzzy` entries tied to safety/privilege tools (`mount`, `nsenter`, `setpriv`, `swapon`).
- Run `msgfmt --check --check-format` on `sl.po` as first validation gate.
- Compare this chunk against current POT for changed option docs in rapidly-evolving utilities (`lscpu`, `nsenter/unshare`, `setpriv`, `zramctl`).

### Chunk 4: `chunk-05332c4c72ae-00004-of-00004`

## `sources/base-system/util-linux/po/sl.po` (chunk `00004/00004`)

- **Purpose**: Slovenian gettext catalog content for `util-linux` command-line tools; this chunk is almost entirely historical localization data (`#~ msgid/msgstr`) rather than currently active strings.
- **What this chunk contains**: Large blocks of old/retired UI and error text for many tools (`fdisk/cfdisk/sfdisk`, `mount/umount`, loop device tooling, login/passwd, shutdown, hwclock, fsck, etc.), with many `#, fuzzy` markers and many printf-style placeholders (`%s`, `%d`, `%llu`, `%m`, etc.).
- **Important symbols/configuration**:
  - `#~` = obsolete entries kept for translator history.
  - `#, fuzzy` = translation marked uncertain/needs review.
  - Format strings indicate runtime interpolation contracts that must stay placeholder-compatible with source strings.
- **Dependencies**: GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`), util-linux per-tool message catalogs, and runtime locale loading (`sl` locale).
- **Integration role**: Acts as localization memory and possibly migration aid when strings reappear; does not strongly indicate active runtime coverage for this chunk because entries are obsolete.
- **Risks**:
  - Placeholder mismatch risk if obsolete/fuzzy entries are revived without `msgfmt --check-format`.
  - Encoding/charset drift risk (visible mojibake like `�`) suggests historical encoding conversion issues in legacy strings.
  - Terminology drift and stale operational guidance in old mount/partition/login messages.
  - Security/UX risk if ambiguous translations are reused in auth/admin prompts.
- **Study notes**:
  - Treat this chunk as **legacy tail data**, not authoritative active translation quality.
  - For quality assessment, inspect non-`#~` entries in earlier file regions and validate with `msgfmt --check` + `--check-format`.
  - If modernizing, prune obsolete volume or keep only entries still useful for translator recall after comparing against current POT.
