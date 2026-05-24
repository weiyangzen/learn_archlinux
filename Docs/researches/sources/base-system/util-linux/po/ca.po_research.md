# Research: sources/base-system/util-linux/po/ca.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/ca.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/ca.po/chunk-0340da513976-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/ca.po/chunk-0340da513976-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/ca.po/chunk-0340da513976-00003-of-00004_research.md` |
| 4 | 786432-935813 | `Docs/researches/chunks/sources/base-system/util-linux/po/ca.po/chunk-0340da513976-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0340da513976-00001-of-00004`

## `sources/base-system/util-linux/po/ca.po` (chunk 1/4)

### Purpose
Catalan gettext catalog for `util-linux` user-facing text. This chunk mainly covers disk/partitioning and filesystem tooling messages (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkfs*`, `mkswap`, `fsck*`, `libfdisk` internals).

### Important symbols/configuration
- Header metadata:
  - `Project-Id-Version: util-linux 2.38-rc4`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2022-08-18`
  - `Language: ca`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Many entries are marked `#, fuzzy`, indicating tentative/outdated translations.
- Format-sensitive entries use C placeholders (`%s`, `%d`, `%ju`, `%<PRIu64>`, etc.) and plural blocks (`msgid`/`msgid_plural`).

### Dependencies
- GNU gettext PO workflow (`msgid`/`msgstr`, fuzzy flags, plural rules).
- String extraction from many util-linux modules (`disk-utils/*`, `libfdisk/src/*`, `include/*`, etc.).
- Runtime locale selection in util-linux binaries (via libc/gettext stack).

### Integration role
- Provides localized CLI help, warnings, and interactive prompts for high-impact storage operations.
- Strongly coupled to upstream source line references (`#:`) and evolving command UX text.
- Influences operator decisions (confirmation prompts, destructive action warnings).

### Risks
- `fuzzy` backlog + older `PO-Revision-Date` vs newer POT date suggests translation drift.
- Any placeholder mismatch can break formatting or produce misleading output.
- Mistranslation in destructive-path prompts (`write`, `wipe`, `delete`, `discard`) is operationally risky.
- Inconsistent terminology across related tools (`fdisk`/`sfdisk`/`partx`) may confuse users.

### Study notes
- Prioritize review of all `fuzzy` entries tied to partition-table writes and signature wiping.
- Validate placeholder parity for each translated string (count/order/specifier type).
- Cross-check pluralized diagnostics and unit suffix guidance (`KiB/MiB/...`) for correctness.
- Later chunks should be checked for consistency with this chunk’s disk/partition vocabulary.

### Chunk 2: `chunk-0340da513976-00002-of-00004`

### File: [sources/base-system/util-linux/po/ca.po](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/po/ca.po) (chunk `0340da513976-00002-of-00004`)

**Purpose**
- Catalan (`ca`) gettext catalog for `util-linux` runtime/help/error strings.
- This chunk is heavily focused on storage/mount/login/process tooling messages (not code logic), mapping `msgid` (English source) to `msgstr` (Catalan).

**Important symbols/configuration**
- Core PO units: `msgid`, `msgstr`, `msgid_plural`, `msgstr[0..]`.
- Flags matter:
  - `#, fuzzy` indicates tentative/outdated translations.
  - `#, c-format` indicates printf-style placeholders must stay compatible.
- Translator directives appear in comments, including strict non-translation markers like classifier prefix `"e "` in some `libmount` messages.
- Source mapping via `#:` ties each string to exact C locations across modules.

**Dependencies**
- Depends on gettext PO pipeline (string extraction/merge/compile) and format validation tooling.
- Indirectly depends on many util-linux components referenced here: `libfdisk`, `libmount`, `login-utils`, `misc-utils`, `schedutils`, `sys-utils`, `lsfd-cmd`.

**Integration role**
- Provides localized UX for CLI help, warnings, and failures across many binaries/libraries (e.g., `mount/umount`, `findmnt`, `lsblk`, `chfn/chsh/login/su`, `wipefs`, `uuid*`, `kill`, `hardlink`, `cal`).
- This file is a shared localization surface; edits affect broad command output consistency.

**Risks in this chunk**
- High count of `fuzzy` and several empty `msgstr ""` entries implies translation lag and English fallback.
- Placeholder-risk strings are common (`%s`, `%d`, `%ju`, `%<PRId64>`, plural forms); mismatch can break formatting at runtime.
- Multi-line/help-text entries and punctuation-sensitive prompts can regress usability if wrapped/escaped incorrectly.
- Special classifier tokens (`"e "`) and translator notes must be preserved exactly.

**Study notes**
- Prioritize validation of:
  - `fuzzy` entries for semantic correctness vs updated `msgid`.
  - `c-format` entries with plural handling.
  - Untranslated empty `msgstr` entries.
- Good verification pass: `msgfmt --check --check-format` plus targeted review of critical paths (`mount`, `login`, `su`, `findmnt`, `lsblk`, `wipefs`).

### Chunk 3: `chunk-0340da513976-00003-of-00004`

### `sources/base-system/util-linux/po/ca.po` (CHUNK `00003/00004`)
Partial Catalan gettext catalog for `util-linux`, focused on `schedutils/*` and `sys-utils/*` CLI text (usage/help/errors).

- **Purpose**
  - Localizes user-facing strings for many utilities (`chrt`, `coresched`, `taskset`, `blkdiscard`, `dmesg`, `mount`, `nsenter`, `setpriv`, `lscpu`, IPC tools, etc.).
  - Acts as translation data only; behavior is implemented in referenced C files.

- **Important symbols/configuration**
  - `msgid` / `msgstr`: source English vs Catalan translation.
  - `#, fuzzy`: translation is uncertain/stale and needs review.
  - `#, c-format`: string contains printf-style placeholders; strict specifier compatibility required.
  - Source references `#: path/file.c:line` tie each string to implementation call sites.
  - Includes pluralization patterns (`msgid_plural`) and many format macros (`%<PRIu64>`, `%<PRId64>`, `%ju`, `%s`, `%d`).

- **Dependencies**
  - GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime i18n lookup (`libintl` / `_()` calls in C sources).
  - Tight coupling to option names and diagnostics in upstream C files under `schedutils/` and `sys-utils/`.

- **Integration role**
  - Provides translated UX for help text, warnings, and failures across core low-level admin tools.
  - Falls back to English when `msgstr` is empty or invalid; otherwise feeds localized output at runtime.

- **Risks observed in this chunk**
  - High density of `fuzzy` entries implies potential drift from current code/semantics.
  - Some entries appear untranslated (`msgstr ""`) for newer commands/options (e.g., portions of `coresched`, `blkpr`), causing mixed-language output.
  - Format-string mismatch risk is significant due to complex specifiers/macros; bad translations can break output or produce runtime formatting issues.
  - Safety-critical messages (destructive ops like `blkdiscard`, privilege/namespace tools) require accurate translation to avoid operator mistakes.

- **Study notes**
  - This chunk is useful for tracking feature surface growth in util-linux (core scheduling, uclamp, JSON output modes, namespace/capability options).
  - Validation priorities: run `msgfmt --check-format`, review all `fuzzy`, and verify placeholder parity for `c-format` entries.
  - Since this is chunked mid-file, global metadata (`Plural-Forms`, headers, translator info) is not visible here and must be checked in full-file context.

### Chunk 4: `chunk-0340da513976-00004-of-00004`

## `sources/base-system/util-linux/po/ca.po` (CHUNK 4/4, partial tail)

- **Purpose**: Catalan gettext catalog for `util-linux` user-facing strings. This tail segment maps `msgid` (English source text) to `msgstr` (Catalan), mostly for `sys-utils`, `term-utils`, and `text-utils` commands.
- **Important symbols/configuration**: Uses standard PO constructs: source refs (`#: file:line`), `#, fuzzy` markers (translation needs review), `#, c-format` (format-string safety), plural blocks (`msgid_plural`/`msgstr[0..]`), translator notes, and obsolete entries (`#~`).
- **Feature coverage visible in this chunk**: Messages for `setpriv`/Landlock, `unshare`, `swapon/swapoff`, `umount`, `zramctl`, `agetty`, `script/scriptreplay/scriptlive`, `setterm`, `wall/write`, `column`, `bits`, `more/pg`, etc. This indicates broad CLI/help/error localization coverage.
- **Dependencies**: GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`), libc locale runtime (`setlocale`, `gettext`), and translation loading via locale env (`LANG`/`LC_MESSAGES`).
- **Integration role**: Central localization layer consumed by many binaries; affects help text, diagnostics, and option guidance for privileged/system tools.
- **Observed risks in this chunk**: Many `fuzzy` entries and some clearly wrong/empty translations (for example mismatched option names or unrelated messages), which can mislead users; untranslated `msgstr ""` leaves mixed-language UX.
- **Format-safety risk**: `c-format` entries must preserve placeholders/specifiers and plural structure exactly; mistakes can produce broken output or runtime formatting issues.
- **Operational/security risk**: Mislocalized options in tools like `setpriv`, `unshare`, `umount`, `swapon`, `wdctl` can cause incorrect operator actions in sensitive contexts.
- **Study notes**: Prioritize review of `fuzzy` + empty translations, especially for new Landlock/unshare/script options; run `msgfmt --check --check-format` and spot-check high-impact admin commands first.
