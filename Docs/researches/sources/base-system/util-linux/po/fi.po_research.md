# Research: sources/base-system/util-linux/po/fi.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/fi.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/fi.po/chunk-54feab36ced9-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/fi.po/chunk-54feab36ced9-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/fi.po/chunk-54feab36ced9-00003-of-00004_research.md` |
| 4 | 786432-927385 | `Docs/researches/chunks/sources/base-system/util-linux/po/fi.po/chunk-54feab36ced9-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-54feab36ced9-00001-of-00004`

## `sources/base-system/util-linux/po/fi.po` (chunk 1/4)

- **Purpose:** Finnish gettext catalog for `util-linux`; maps English UI/CLI strings (`msgid`) to Finnish (`msgstr`) for many tools (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`, `mount/login`-related libs, etc.).
- **Important symbols/configuration:**
  - PO header metadata: `Project-Id-Version: util-linux 2.32-rc2`, `POT-Creation-Date: 2026-04-01`, `PO-Revision-Date: 2018-03-17`, `Language: fi`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Source anchors via `#:` (e.g., `disk-utils/...`, `libfdisk/src/...`, `libmount/src/...`) show where each string is used in code.
  - Many entries marked `#, fuzzy` and several with empty `msgstr ""` indicate untranslated or low-confidence translations.
  - Includes pluralized entries (`msgid_plural` / `msgstr[0..1]`) and many `c-format` strings with printf placeholders.
- **Dependencies:** GNU gettext toolchain (`xgettext/msgmerge/msgfmt`), runtime locale environment (`LANG/LC_MESSAGES`), and exact format-spec compatibility with C source placeholders.
- **Integration role:** This file is loaded at runtime when Finnish locale is active, affecting help text, errors, warnings, and destructive prompts across core disk/filesystem/login utilities.
- **Risks:**
  - **Staleness risk:** POT is from 2026 while translation revision is 2018, so new/changed messages may be untranslated or fuzzy.
  - **Safety/UX risk:** Disk-operation confirmations and warnings rely on precise wording; mistranslation can increase operator error.
  - **Format risk:** Any placeholder mismatch in translated `c-format` strings can cause runtime formatting issues.
  - **Consistency risk:** Mixed untranslated/fuzzy strings produce uneven Finnish UX.
- **Study notes:** Next chunks should be checked for (1) placeholder integrity, (2) destructive-action prompts (`write/wipe/delete`) translation quality, (3) completion status trends (fuzzy/empty counts), and (4) terminology consistency for partition/filesystem vocabulary.

### Chunk 2: `chunk-54feab36ced9-00002-of-00004`

### `sources/base-system/util-linux/po/fi.po` (CHUNK `chunk-54feab36ced9-00002-of-00004`)

- **Purpose**: Finnish gettext catalog segment for `util-linux` user-facing text. This chunk mainly covers help text, column descriptions, and error messages for many tools (`lslogins`, `lsfd`, `blkid`, `findmnt`, `lsblk`, `kill`, `dmesg`, `hwclock`, `ipcmk/ipcrm`, etc.).
- **Important symbols/patterns**:
  - `msgid` / `msgstr` translation pairs.
  - `#, fuzzy` marks uncertain/outdated translations.
  - `#, c-format` marks formatted strings requiring placeholder compatibility.
  - Plurals via `msgid_plural` + `msgstr[0]`/`msgstr[1]`.
  - Many `msgstr ""` entries indicate untranslated strings in this locale file segment.
- **Configuration/behavior relevance**:
  - Strings document CLI options and modes (JSON/raw/output columns/filtering/time formats/security flags).
  - Captures operator-facing warnings for destructive/sensitive actions (`wipefs`, `blkdiscard`, privilege/session handling).
- **Dependencies**:
  - GNU gettext toolchain (`xgettext`, `msgfmt`) and runtime locale resolution (`LANG`/`LC_MESSAGES`).
  - Tight coupling to upstream source references (`#: path:line`) across multiple util-linux subprojects.
- **Integration role**:
  - Central localization layer: commands emit these messages at runtime when Finnish locale is active; untranslated or fuzzy entries fall back or produce lower-quality UX.
  - Acts as a synchronization surface between rapidly evolving command options and translation updates.
- **Risks observed in this chunk**:
  - High translation drift: many fuzzy/untranslated entries, especially for newer features (`lsfd`, `lastlog2`, `cachestat`, `coresched`, advanced filters/counters).
  - Potential placeholder/semantic mismatch risk in `c-format` strings if edited incorrectly.
  - Safety-critical wording quality matters: unclear translation of destructive options can increase operator error risk.
- **Study notes**:
  - This chunk is a good map of util-linux feature breadth (login/session, FS/block, scheduling, IPC, logging, time/RTC).
  - For research follow-up, prioritize: `fuzzy + c-format` entries, empty `msgstr`, and newly added command options where Finnish text is missing or copied from unrelated legacy strings.

### Chunk 3: `chunk-54feab36ced9-00003-of-00004`

## `sources/base-system/util-linux/po/fi.po` (chunk `524288-786432`, `chunk-54feab36ced9-00003-of-00004`)

**Purpose**
- Finnish (`fi`) gettext catalog for `util-linux`, mapping English `msgid` strings to Finnish `msgstr` for many CLI tools.
- This chunk is heavily focused on runtime/help/error text for `sys-utils`, `term-utils`, and `text-utils`.

**Important symbols/configuration**
- PO constructs present: `msgid`, `msgstr`, `msgid_plural` + `msgstr[0]/[1]`, source refs (`#:`), translator flags (`#, fuzzy`, `#, c-format`, `#, no-c-format`), and obsolete entries (`#~`).
- `c-format` strings are common and include placeholders like `%s`, `%d`, `%ju`, `%<PRIu64>`, so format-specifier integrity is critical.
- Several untranslated entries remain (`msgstr ""`), and many entries are marked `fuzzy` (translation needs review).

**Dependencies**
- Depends on GNU gettext workflow (`xgettext`/`msgmerge`/`msgfmt`) and util-linux runtime locale selection (`setlocale` + translated message lookup).
- Source-location references tie strings directly to C sources (for example `sys-utils/ipcs.c`, `sys-utils/mount.c`, `term-utils/agetty.c`, `text-utils/column.c`).

**Integration role**
- Provides localized UX for command help, diagnostics, warnings, status tables, and interactive prompts.
- Covers a broad command surface in this chunk: IPC tools (`ipcrm/ipcs/lsipc`), IRQ/CPU/memory/ns tools (`irqtop`, `lscpu`, `lsmem`, `lsns`), privilege/namespace tools (`setpriv`, `nsenter`, `unshare`), mount/swap tools, and terminal/text utilities (`agetty`, `script*`, `more`, `pg`, `column`, etc.).

**Risks**
- `fuzzy` translations can be stale vs. current semantics/options.
- Empty `msgstr` values cause fallback to English, producing mixed-language output.
- Placeholder mismatch risk in `c-format` entries can break formatting or cause runtime i18n bugs.
- Some strings explicitly note script/backward-compat formatting (for example `ipcs` output); translation changes can impact parser-dependent users.
- Obsolete `#~` entries indicate churn and potential translation drift if cleanup is not maintained.

**Study notes**
- Prioritize review of `fuzzy` and empty translations in high-impact commands (`mount/umount`, `setpriv`, `unshare`, `ipcs/lsipc`).
- Validate all `c-format` entries with `msgfmt --check-format`.
- For script-sensitive outputs, compare translated vs. original wording/structure before accepting updates.
- Since this is chunk 3/4, final quality assessment needs full-file pass (header metadata, plural rules, and cross-chunk consistency).

### Chunk 4: `chunk-54feab36ced9-00004-of-00004`

### `sources/base-system/util-linux/po/fi.po` (chunk `54feab36ced9-00004-of-00004`)

**Purpose**
- Finnish gettext catalog content for util-linux user-facing CLI messages.
- This chunk is dominated by **obsolete translations** (`#~ msgid`/`#~ msgstr`) plus many `#, fuzzy` markers, indicating legacy or not-currently-active translation units.

**Important symbols/configuration**
- `msgid` / `msgstr`: source string to translated string mapping.
- `msgid_plural` with indexed `msgstr[0]`, `msgstr[1]`: plural handling.
- `#, fuzzy`: translation exists but is marked uncertain/outdated.
- `#~`: obsolete entry retained in PO history, typically excluded from compiled MO output.
- Heavy use of printf-style placeholders (`%s`, `%d`, `%ld`, `%llu`, `%m`, positional `%1$s`) and escaped newlines; correctness depends on format compatibility.

**Dependencies**
- GNU gettext PO/MO toolchain (catalog parsing, compile/install).
- util-linux programs emitting these strings (seen in this chunk: `fdisk/sfdisk/cfdisk`, `mount/umount`, `hwclock`, `login/passwd`, `loop` utilities, etc.).
- Runtime locale selection via libc/gettext.

**Integration role**
- Acts as localization source for Finnish messages across many util-linux binaries.
- Obsolete/fuzzy content here suggests the active Finnish UX may rely on newer non-obsolete entries elsewhere in the same file; this chunk still provides historical context and potential reuse text.

**Risks**
- Placeholder mismatch risk in translations (type/order differences) can break runtime formatting in localized output.
- Fuzzy/obsolete coverage implies potential fallback to English for newer strings.
- Security/ops-sensitive messages (partitioning, mount, auth, shutdown) need precise translation; ambiguity can increase operator error.
- Very broad command surface in one catalog increases maintenance churn and stale text risk.

**Study notes**
- Prioritize auditing non-obsolete counterparts of high-impact commands first: disk/partitioning, mount lifecycle, auth/password flows.
- For fuzzy items, verify placeholder parity and semantic accuracy before promoting to active translations.
- Consider scripting checks (`msgfmt --check-format`) and tracking untranslated/fuzzy counts over time.
- This tail chunk is useful mainly for regression/history review rather than current effective locale output.
