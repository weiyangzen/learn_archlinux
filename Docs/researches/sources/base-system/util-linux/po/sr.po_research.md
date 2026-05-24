# Research: sources/base-system/util-linux/po/sr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/sr.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/sr.po/chunk-e71bcc29b38f-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/sr.po/chunk-e71bcc29b38f-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/sr.po/chunk-e71bcc29b38f-00003-of-00004_research.md` |
| 4 | 786432-1039890 | `Docs/researches/chunks/sources/base-system/util-linux/po/sr.po/chunk-e71bcc29b38f-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e71bcc29b38f-00001-of-00004`

### `sources/base-system/util-linux/po/sr.po` (chunk 1/4)

**Purpose**  
Serbian (`sr`) gettext catalog for `util-linux`, mapping English UI/CLI strings (`msgid`) to Serbian translations (`msgstr`) across disk, fsck, mkfs, partitioning, and common utility components.

**Important symbols/configuration**  
- PO header defines locale behavior and provenance: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator identity, UTF-8, and Serbian plural rule (`nplurals=3; ...`).
- Uses source anchors like `#: disk-utils/fdisk.c:...` to tie each string to exact code locations.
- Includes gettext workflow markers: `#, fuzzy` (needs review), `msgid_plural/msgstr[0..2]` (plural handling), and some entries with empty `msgstr` (untranslated in this chunk).
- Large taxonomy sections (`include/pt-gpt-partnames.h`, `include/pt-mbr-partnames.h`) provide localized partition-type names used by fdisk-family tools.

**Dependencies**  
- Runtime: GNU gettext/libintl locale loading for util-linux binaries.
- Build/update pipeline: POT generation from source and PO merge/update tooling (`msgmerge`, Poedit-like workflows).
- Strong coupling to upstream util-linux source paths and format specifiers (`%s`, `%ju`, `%<PRIu64>`).

**Integration role**  
This file is a shared localization surface for many binaries (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`, `fsck*`, `mkfs*`, etc.), so one catalog influences safety-critical disk-operation prompts and diagnostics throughout the suite.

**Risks observed in this chunk**  
- `fuzzy` entries and blank translations indicate incomplete review; user-visible English fallback or stale wording is likely.
- Placeholder-sensitive strings are high risk: any specifier mismatch can break formatting or diagnostics.
- Terminology inconsistency appears in places (e.g., “512-byte sectors” rendered as “512-bit” in one line), which can mislead users in partition/size operations.
- Some translator comments look imported from unrelated projects, suggesting possible catalog-noise and review debt.
- For destructive operations (wipe/write/delete), ambiguous translation quality is a usability/safety concern.

**Study notes**  
- This chunk is heavily concentrated on `disk-utils/*` and `libfdisk/*` messages; next chunks likely continue alphabetically through remaining util-linux domains.
- Prioritize QA on: `fuzzy` entries, empty `msgstr`, and all strings with numeric/size placeholders or destructive confirmations.
- Validate plural forms in real CLI output for Serbian (`1/2-4/5+` forms), especially fsck/mkfs counters.

### Chunk 2: `chunk-e71bcc29b38f-00002-of-00004`

### `sources/base-system/util-linux/po/sr.po` (chunk `e71bcc29b38f-00002-of-00004`)

**Purpose**
- Serbian (`sr`) gettext catalog entries for `util-linux`, mapping English `msgid` strings to localized `msgstr`.
- This chunk is heavily focused on diagnostics/help text for `libfdisk`, `libmount`, `login-utils`, `lsfd`, and `misc-utils` tools.

**Important symbols / configuration patterns**
- `msgid` / `msgstr`: core translation mapping.
- `msgid_plural` + `msgstr[0..2]`: Serbian pluralized forms are present and widely used.
- Flags like `#, c-format`: strings contain printf-style placeholders and must preserve format specifiers.
- Flags like `#, fuzzy`: translation marked as uncertain/stale.
- Source refs `#: path:line`: tie each string to originating C source for context.
- Translator comments include strict instructions (e.g., “translate msgstr, not msgid”) that affect correctness workflow.

**Dependencies**
- Upstream message producers in many modules: `libfdisk/src/*.c`, `libmount/src/*.c`, `login-utils/*.c`, `misc-utils/*.c`, `lsfd-cmd/*.c`, etc.
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) for extraction, merge, and MO compilation.
- Runtime locale loading in util-linux programs (localized CLI output/error text).

**Integration role**
- Provides user-facing Serbian UX for critical system tools (`mount`, `umount`, `login`, `su`, `lsblk`, `findmnt`, `kill`, etc.).
- Directly impacts clarity of operational errors, safety prompts, and command help in admin workflows.

**Risks observed in this chunk**
- `fuzzy` entries may be excluded from compiled catalogs (or effectively stale), causing fallback to English.
- At least some entries appear untranslated/empty (e.g., `msgstr ""`), which also leads to fallback behavior.
- High placeholder density (`%s`, `%d`, `%ju`, `%<PRI...>`) creates format-mismatch risk; bad specifier edits can break runtime formatting.
- Terminology consistency risk across related commands (`mount`/`umount`, filesystem/device wording, security/auth messages).
- This is a partial file view; global metadata (header/plural formula/catalog state) is not visible here.

**Study notes**
- Prioritize QA on security/operations-critical strings: auth (`login`, `su`, `sulogin`), storage (`fdisk`, `mount`), and destructive-action warnings.
- Run format and catalog checks (`msgfmt --check --check-format`) and review `fuzzy`/empty translations before release.
- Verify placeholder parity (`msgid` vs `msgstr`) and plural branch correctness for Serbian forms.

### Chunk 3: `chunk-e71bcc29b38f-00003-of-00004`

## `sources/base-system/util-linux/po/sr.po` (chunk `e71bcc29b38f-00003-of-00004`)

### Purpose
Serbian (`sr`) gettext catalog entries for many util-linux user-facing tools. This chunk is localization data (not executable logic), mapping English `msgid` strings to Serbian `msgstr` for help text, errors, status output, and warnings.

### Important Symbols / Configuration
- PO primitives: `msgid`, `msgstr`, `msgid_plural`, `msgstr[0..2]`.
- Flags and metadata:
  - `#, c-format` for printf-style placeholder validation.
  - `#, fuzzy` marking potentially outdated/unconfirmed translations.
  - Translator comments (`TRANSLATORS:`) and source references (`#: path:line`).
- Format-sensitive placeholders heavily used:
  - `%s`, `%d`, `%u`, `%ju`, `%<PRIu64>`, etc.
- Serbian pluralization is actively used (3 plural forms in entries shown).

### Dependencies
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and PO validation.
- util-linux runtime i18n path (locale resolution via `LANG`/`LC_MESSAGES`).
- Tight coupling to upstream source strings in referenced files (e.g., `misc-utils/*`, `schedutils/*`, `sys-utils/*`).

### Integration Role
This chunk localizes CLI UX across a broad util-linux surface, including:
- process/scheduling tools (`chrt`, `ionice`, `taskset`, `uclampset`, `waitpid`)
- storage/block tools (`wipefs`, `blkdiscard`, `blkzone`, `losetup`, `fallocate`, `fstrim`)
- system/IPC tools (`dmesg`, `hwclock`, `ipcmk/ipcrm/ipcs/lsipc`, `lscpu`, `lsns`, `mount`, etc.)
It ensures Serbian users get translated usage, option docs, diagnostics, and safety warnings.

### Risks
- Many `fuzzy` entries indicate drift against updated English source text.
- Some entries in this chunk appear untranslated (`msgstr ""`) or partially updated.
- Placeholder mismatch risk in `c-format` messages (especially PRI macros and pluralized strings).
- Terminology consistency risk across similar tools/options (e.g., scheduling/IPC/memory wording).
- Chunk ends mid-entry (`mount.c` section), so completeness cannot be assessed here.

### Study Notes
- Prioritize review of all `fuzzy` entries and empty `msgstr`.
- Run strict format checks (`msgfmt --check-format`) to catch placeholder issues.
- Reconcile changed option semantics reflected in updated msgids (examples in this chunk: newer `chrt`, `coresched`, `flock`, `lscpu`, `irqtop` help text).
- Verify Serbian plural handling remains correct for all `msgid_plural` blocks.
- For high-impact destructive tools (`wipefs`, `blkdiscard`, `fallocate`), ensure warning language is precise and unambiguous.

### Chunk 4: `chunk-e71bcc29b38f-00004-of-00004`

## Chunk `chunk-e71bcc29b38f-00004-of-00004` — `sources/base-system/util-linux/po/sr.po`

### Purpose
This chunk is a Serbian (`sr`) gettext catalog segment for `util-linux`, mapping English CLI/help/error strings (`msgid`) to Serbian translations (`msgstr`) for many tools (`mount`, `umount`, `nsenter`, `unshare`, `setpriv`, `swapon`, `agetty`, `script`, `column`, `more`, `pg`, etc.).

### Important symbols/configuration
- `msgid` / `msgstr`: canonical source string and Serbian translation.
- `#:` source references (e.g., `sys-utils/nsenter.c:...`) tie each string to exact C callsites.
- `#, fuzzy`: translation likely outdated after upstream string changes; needs review.
- `msgid_plural` + `msgstr[0..2]`: Serbian plural-form handling is actively used.
- `#~` obsolete entries: retained historical strings, no longer active in current template.
- Several entries in this chunk are still untranslated (`msgstr ""`) for newly added options/messages.

### Dependencies
- GNU gettext/libintl tooling and runtime locale loading.
- Upstream `util-linux` `.pot` updates; this file tracks string drift from C sources.
- Tight coupling to format placeholders (`%s`, `%d`, `%<PRIu64>`, etc.) used by C code.

### Integration role
- Provides Serbian UX for command help, diagnostics, and status output across core base-system utilities.
- Affects both interactive workflows (e.g., `more`, `pg`, `script`) and privileged system ops (`mount`, namespaces, capabilities, swap, watchdog).
- Serves as a compatibility layer during upstream feature growth (many new options appear here first as fuzzy/untranslated).

### Risks
- `fuzzy` strings can misdescribe behavior (especially for security/namespace flags).
- Untranslated `msgstr ""` causes mixed-language output.
- Placeholder mismatches are high-risk in C i18n (`printf`-style formatting correctness).
- Semantic drift in safety-critical help text (`setpriv`, `unshare`, `mount/umount`, Landlock) can mislead operators.
- Obsolete `#~` clutter can hide what is actually live vs deprecated during review.

### Study notes
- High-change areas in this chunk: namespace tooling (`nsenter`, `unshare`), privilege/capability handling (`setpriv`, Landlock), mount/swap CLI expansion, and table/log formatting utilities.
- Prioritize audit passes on:
  - all `fuzzy` entries,
  - all empty `msgstr`,
  - all entries with complex format specifiers/plurals.
- For future research continuity, cross-check these exact referenced C files/options to confirm whether text changes are behavioral or wording-only.
