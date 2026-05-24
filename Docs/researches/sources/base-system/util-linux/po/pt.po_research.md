# Research: sources/base-system/util-linux/po/pt.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/pt.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/pt.po/chunk-66485ef11393-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/pt.po/chunk-66485ef11393-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/pt.po/chunk-66485ef11393-00003-of-00004_research.md` |
| 4 | 786432-870038 | `Docs/researches/chunks/sources/base-system/util-linux/po/pt.po/chunk-66485ef11393-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-66485ef11393-00001-of-00004`

## CHUNK: `sources/base-system/util-linux/po/pt.po` (bytes 0–262144)

**Purpose**
- Portuguese (`pt`) gettext catalog for `util-linux` CLI/UI messages.
- Maps upstream `msgid` strings to localized `msgstr` strings used at runtime.

**Important symbols/configuration**
- PO header metadata:
  - `Project-Id-Version: util-linux 2.42-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2026-04-01`
  - `Language: pt`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses gettext constructs:
  - `msgid` / `msgstr`
  - `msgid_plural` with `msgstr[0]`, `msgstr[1]`
  - source refs `#: path:line`
  - flags like `#, c-format` for format-string validation
- Large coverage of util-linux components in this chunk, especially:
  - `disk-utils/*` (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`, `mkfs.*`, `fsck.*`)
  - `libfdisk/src/*`, `libmount/src/*`, `include/*`, `login-utils/*`, etc.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) for extraction/merge/compile.
- util-linux source string keys must remain in sync with this PO.
- Runtime locale loading via libc/gettext (`LANG`/`LC_MESSAGES`).

**Integration role**
- Built into binary `.mo` catalogs and loaded by util-linux binaries when Portuguese locale is active.
- Directly affects user-facing help, warnings, error text, and interactive prompts in disk/filesystem tools.

**Risks observed in this chunk**
- Format-string safety risk if `%` specifiers drift from `msgid` (many `c-format` entries with `PRI*` macros and positional args).
- Terminology consistency risk across related tools (`fdisk`/`sfdisk`/`cfdisk`) due to shared concepts (boot flags, sectors, labels, UUIDs).
- High-impact UX risk: mistranslations in destructive-operation prompts could mislead users.
- Quality issues visible in some strings (typos/awkward phrasing), which can reduce clarity.
- This is only chunk `1/4`, so completeness and cross-file consistency cannot be fully assessed here.

**Study notes**
- Validate with strict checks: `msgfmt --check --check-format`.
- Prioritize review of `c-format` and confirmation prompts (`write`, `wipe`, `discard`, `delete`, `resize`).
- Run glossary pass for partitioning/storage terms to keep wording stable across utilities.
- After full-file review, compare plural entries and punctuation/case consistency across repeated messages.

### Chunk 2: `chunk-66485ef11393-00002-of-00004`

## `sources/base-system/util-linux/po/pt.po` (chunk `262144-524288`) Research Notes

### Purpose
This chunk is a Portuguese (`pt`) gettext catalog segment for `util-linux`, mapping `msgid` (English source strings) to `msgstr` (localized CLI text). It covers user-facing help, errors, warnings, and status messages across many binaries.

### Important Symbols / Config
- Core gettext entries: `msgid`, `msgstr`, `#, c-format`, `msgid_plural`, `msgstr[0/1]`.
- Source references (`#:`) point to many modules, especially:
  - `login-utils/*` (`login`, `su-common`, `sulogin`, `lslogins`, `last`, etc.)
  - `misc-utils/*` (`blkid`, `findmnt`, `lsblk`, `logger`, `hardlink`, `uuid*`, etc.)
  - `sys-utils/*` (`dmesg`, `blkdiscard`, `blkzone`, `chcpu`, `chmem`, etc.)
  - `schedutils/*` (`chrt`, `coresched`, `ionice`, `taskset`, `uclampset`).
- `#, fuzzy` markers are present, indicating potentially outdated/uncertain translations.

### Dependencies
- Runtime i18n stack: GNU gettext/libintl locale resolution.
- Build/QA tooling: `msgfmt` format validation (especially for `c-format` placeholders).
- Tight coupling to upstream source strings; msgid changes can invalidate translations.

### Integration Role
This file is the Portuguese UX layer for a large portion of `util-linux` commands. It directly affects:
- command help/usage discoverability,
- error clarity during admin and recovery workflows,
- consistency of operational terminology across tools.

### Risks
- Placeholder integrity risk (`%s`, `%d`, `PRI*`, escaped newlines) in many `c-format` entries.
- Fuzzy/unreviewed entries can cause semantic drift or English fallback.
- Visible quality issues in this chunk suggest translation debt (typos/inconsistencies), which can reduce trust in critical messages.
- Option/help text churn in upstream tools may leave stale translations for new flags/semantics.

### Study Notes
- Prioritize QA on:
  - all `#, c-format` entries,
  - all `#, fuzzy` entries,
  - high-impact auth/recovery/storage tools (`login`, `su`, `sulogin`, `blk*`, `findmnt`, `dmesg`).
- Run automated checks (`msgfmt --check-format`) and then manual terminology pass for consistency (e.g., shell/login/session wording).
- Treat this chunk as cross-cutting operational UX infrastructure, not “just text”: mistranslation can mislead real system operations.

### Chunk 3: `chunk-66485ef11393-00003-of-00004`

## `sources/base-system/util-linux/po/pt.po` (chunk `00003/00004`, bytes `524288-786432`)

### Purpose
Portuguese (`pt`) gettext catalog entries for `util-linux` user-facing text: help output, diagnostics, warnings, and status lines for many `sys-utils/*` and `term-utils/*` commands.

### Important symbols / configuration in this chunk
- `msgid` / `msgstr`: source English string mapped to Portuguese translation.
- `#:` comments: source linkage to C files and line numbers (e.g., `sys-utils/mount.c:...`), useful for traceability.
- Flags:
  - `#, c-format`: translation must preserve format placeholders (`%s`, `%d`, `%<PRIu64>`, etc.).
  - `#, fuzzy`: translation is provisional and likely needs review.
- Plurals appear via `msgid_plural` and indexed `msgstr[0]`, `msgstr[1]`.

### Dependencies
- Runtime: GNU gettext/libintl locale machinery.
- Build/translation workflow: PO tooling (`xgettext`, `msgmerge`, `msgfmt`) and util-linux build integration.
- Tight coupling to option/help text in referenced command sources.

### Integration role
This file is the localization layer between util-linux command implementations and Portuguese CLI UX. It directly affects:
- `--help` discoverability,
- operational error clarity,
- automation environments where localized output is parsed/logged by operators.

### Risks observed in this chunk
- High number of `fuzzy` entries indicates potential incompleteness or stale mappings.
- Placeholder safety risk in `c-format` strings if `%` tokens drift from `msgid`.
- Semantic drift risk: several strings show awkward or inconsistent wording/terminology; could mislead users on safety-critical ops (`mount`, `umount`, `swapon`, `setpriv`, `nsenter`, etc.).
- Option-text churn risk: many newly added flags/options are present; translation lag can create mixed-language or confusing help.

### Study notes
- Functional coverage in this chunk is broad: media/eject, file allocation, locking, fs trim/freeze, RTC/hwclock, IPC tools, IRQ/CPU/memory introspection, mount namespaces, privilege/capability controls, swap/zram, watchdog, tty/login/session tools.
- For review priority, focus first on:
  1. `c-format` and plural entries,
  2. `fuzzy` entries in privilege/namespace/mount/swap paths,
  3. consistency of technical terms across related tools (`ipcs`/`lsipc`, `mount`/`umount`, `swapon`/`swapoff`).

### Chunk 4: `chunk-66485ef11393-00004-of-00004`

### `sources/base-system/util-linux/po/pt.po` (chunk `66485ef11393-00004-of-00004`)

**Purpose**
- Portuguese (`pt`) gettext catalog for `util-linux`, mapping English CLI/help/error strings (`msgid`) to localized strings (`msgstr`).
- This chunk is a late-file segment focused on `term-utils/*` and `text-utils/*` user-facing text.

**Important symbols / configuration patterns**
- `#:` source references map each string back to C files (e.g., `term-utils/script.c`, `text-utils/column.c`).
- `#, fuzzy` marks translations needing review/confirmation.
- `msgid_plural` + `msgstr[0/1]` handle plural forms.
- `#~` entries are obsolete/deprecated historical strings retained in PO history.
- Format placeholders appear throughout and must stay exact: `%s`, `%d`, `%zu`, `%<PRIu64>`, escaped `%%`.

**Key functional areas represented**
- `script`, `scriptlive`, `scriptreplay`: session logging/replay options and runtime errors.
- `setterm`: terminal capability/options, powersave, colors, cursor/screen control.
- `wall`, `write`, `ttymsg`: user messaging and session/TTY errors.
- `bits`, `column`, `hexdump`, `more`, `pg`, `rev`, `ul`: text processing/viewing/help/parse diagnostics.

**Dependencies**
- GNU gettext PO toolchain and locale loading at runtime.
- Tight coupling to option/help text in upstream C sources; when source strings change, PO entries can become `fuzzy` or obsolete.

**Integration role**
- Ships as localization data consumed by translated binaries when `LANG/LC_MESSAGES` selects Portuguese.
- Directly impacts UX, CLI discoverability, and correctness of troubleshooting messages.

**Risks observed in this chunk**
- Unreviewed `fuzzy` entries may be semantically stale or partially English.
- Translation quality issues/typos that can mislead users (examples visible here: `diminui 105` for speed text, `predef|>cor>`, `requeridsa`).
- Placeholder/format drift is a high-risk class (runtime formatting issues if specifiers are altered).
- Obsolete `#~` blocks are noisy; useful historically but can hide what is currently active during manual review.

**Study notes**
- Prioritize fuzzy-entry audit for frequently used tools (`script*`, `column`, `more`, `pg`).
- Validate placeholder fidelity mechanically (`msgfmt --check-format`) and do manual pass for CLI option accuracy.
- Normalize terminology consistency (e.g., `ficheiro`, `diário`, `fluxo`, `pré-definição`) across term-utils/text-utils families.
- Treat `#~` entries as migration context only; avoid using them as current behavior references.
