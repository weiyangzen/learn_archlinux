# Research: sources/base-system/util-linux/po/ar.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/ar.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/ar.po/chunk-a9a56911183f-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/ar.po/chunk-a9a56911183f-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/ar.po/chunk-a9a56911183f-00003-of-00004_research.md` |
| 4 | 786432-907370 | `Docs/researches/chunks/sources/base-system/util-linux/po/ar.po/chunk-a9a56911183f-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a9a56911183f-00001-of-00004`

### `sources/base-system/util-linux/po/ar.po` (chunk `00001/00004`)

**Purpose**
- GNU gettext PO catalog for Arabic (`Language: ar`) in `util-linux` 2.42-rc2.
- Maps English UI/CLI strings (`msgid`) to Arabic translations (`msgstr`) for many tools, heavily `disk-utils/*`, `libfdisk/*`, and shared `include/*`/`lib/*` messages.
- This chunk is data-only localization content, not executable logic.

**Important symbols / configuration**
- PO header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator identity, encoding (`UTF-8`), and generator (`Lokalize`).
- Plural rule is critical: `Plural-Forms: nplurals=6; ...` (Arabic-specific 6-form logic).
- Format-sensitive entries are marked `#, c-format`; placeholders like `%s`, `%d`, `%ju`, `%<PRIu64>` must stay structurally consistent with source.
- Source mapping lines (`#: path:line`) link each message to originating C files and help maintainability/debugging.

**Dependencies**
- GNU gettext toolchain (`xgettext/msgfmt/msgmerge`) and runtime locale loading.
- util-linux build/install i18n pipeline (MO compilation and locale directory layout).
- Upstream source strings from many components (fdisk/sfdisk/cfdisk/partx/fsck/mkswap/libfdisk, etc.).

**Integration role**
- Provides Arabic UX for command help, errors, prompts, warnings, partition-type names, and interactive flows.
- Covers both high-level CLI help text and low-level diagnostic text, affecting usability and operational safety in storage/partitioning workflows.

**Risks**
- Placeholder/plural mismatch risk can cause runtime formatting errors or wrong grammar.
- Terminology consistency risk across storage terms (partition/sector/label/signature) can confuse users during destructive operations.
- RTL/bidirectional text and punctuation mixing (Latin flags/options + Arabic) may affect readability in terminals.
- Safety-message quality matters: mistranslation in prompts like write/erase/discard confirmations can increase data-loss risk.
- Chunk is partial (`00001/00004`), so completeness/consistency must be checked against remaining chunks.

**Study notes**
- For deeper review, prioritize:
  1. `#, c-format` entries and pluralized blocks (`msgid_plural` + `msgstr[0..5]`).
  2. High-risk interactive strings around write/wipe/delete/discard.
  3. Consistency of partition-type names across `include/pt-gpt-partnames.h` and `include/pt-mbr-partnames.h`.
- Track any untranslated/fuzzy entries and specifier-order issues in later chunks before concluding localization quality.

### Chunk 2: `chunk-a9a56911183f-00002-of-00004`

## `sources/base-system/util-linux/po/ar.po` (chunk 2/4) — Research Notes

- **Purpose**
  - Arabic localization catalog for util-linux user-facing text (errors, warnings, help/usage output).
  - This chunk is translation data only, not executable logic.

- **Important symbols / structure**
  - `msgid` = original English string; `msgstr` = Arabic translation.
  - `#:` source references map each string to C files/lines (for maintainer traceability).
  - `#, c-format` marks format-string semantics; placeholders like `%s`, `%d`, `%m`, `%<PRId64>` must be preserved.
  - Plural handling appears via `msgid_plural` + `msgstr[0..5]`, showing Arabic multi-form plural support.
  - Translator directives appear (e.g., do not translate classifier prefix `"e "`), which are semantically significant.

- **Dependencies**
  - GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and util-linux i18n runtime (`setlocale`, `bindtextdomain`, `gettext`).
  - Tight coupling to upstream source strings from subsystems referenced here: `libmount`, `login-utils`, `misc-utils`, `schedutils`, `sys-utils`, `lsfd-cmd`.

- **Integration role**
  - Provides localized output across many CLI tools (`mount/umount`, `login/chsh/chfn/su`, `findmnt`, `lsblk`, `wipefs`, `kill`, `uuid*`, scheduling tools, etc.).
  - Operates as a cross-cutting UX layer: improves operator usability without changing behavior.

- **Risks / quality concerns**
  - Format-token mismatch risk in `c-format` entries can cause runtime formatting issues.
  - Translating protected classifier text (like `"e "`) can break message parsing/classification.
  - `#, fuzzy` entries indicate potentially stale/inexact translations.
  - Terminology consistency risk across large command surface (security/login/mount wording).
  - Arabic script + technical tokens can introduce readability/BiDi edge cases in terminals.

- **Study notes**
  - This chunk is heavy on:
    - mount/libmount failure taxonomy,
    - login/account management flows and PAM/SELinux messaging,
    - block/storage inspection tools (`blkid`, `findmnt`, `lsblk`, `wipefs`),
    - process/scheduling utilities.
  - High-value review targets for future passes: all `c-format` strings, plural groups, and translator-comment-constrained lines.

### Chunk 3: `chunk-a9a56911183f-00003-of-00004`

## `sources/base-system/util-linux/po/ar.po` (chunk 3/4)

**Purpose**
- Arabic localization catalog for `util-linux` user-facing text (errors, help, status output), heavily covering `sys-utils/*` tools in this chunk.

**Important symbols / configuration**
- Standard PO structure: `#:` source refs, `msgid` (English), `msgstr` (Arabic).
- Flags observed:
  - `#, c-format` for printf-validated strings.
  - `#, fuzzy` for potentially outdated/unreviewed translations.
- Pluralized entries present (`msgid_plural`, `msgstr[0..5]`), consistent with Arabic plural handling.
- Many format placeholders must stay exact: `%s`, `%d`, `%ju`, `%<PRIu64>`, `%1$s`, etc.
- Contains CLI/help text for many commands (`blk*`, `dmesg`, `eject`, `fallocate`, `flock`, `fstrim`, `hwclock`, `ipc*`, `ls*`, `mount*`, `nsenter`, `setpriv`, `swapon/swapoff`, etc.).

**Dependencies**
- GNU gettext/libintl PO→MO localization pipeline.
- `util-linux` command sources referenced by `#:` comments.
- C printf/inttypes formatting semantics (including `PRI*` macros).

**Integration role**
- Provides Arabic runtime UX for `util-linux` tools: option descriptions, diagnostics, and operational feedback.
- Source references make translation maintenance traceable back to exact C files/lines.

**Risks**
- `fuzzy` entries may lag source meaning.
- High risk of runtime issues if format tokens or positional args are altered.
- Mixed RTL text with code/options/placeholders can reduce readability and is easy to break.
- Terminology consistency risk across many subsystems (storage, IPC, namespaces, capabilities).
- This is a partial chunk; file-level completeness/cross-entry consistency cannot be fully verified here.

**Study notes**
- This chunk is translation-dense for low-level admin tooling; reviewing by subsystem (block/storage, CPU/memory hotplug, IPC, namespaces, privilege/security) is more effective than linearly.
- Prioritize QA on:
  - `c-format` entries,
  - plural blocks,
  - command/option literals that should remain exact.

### Chunk 4: `chunk-a9a56911183f-00004-of-00004`

## `sources/base-system/util-linux/po/ar.po` (chunk-a9a56911183f-00004-of-00004)

**Purpose**
Arabic gettext catalog for util-linux user-facing CLI text. This chunk mainly covers help/error/output strings for `sys-utils`, `term-utils`, and `text-utils` tools.

**Important symbols/configuration observed**
- `msgid`/`msgstr`: English source string to Arabic translation mapping.
- Source references (`#: path:line`) tie each string to C call sites (for traceability during updates).
- `#, c-format`: format-string entries requiring placeholder fidelity (`%s`, `%d`, `%ju`, `%<PRIu64>`, etc.).
- Plural handling via `msgid_plural` + `msgstr[0..5]` (Arabic has multiple plural forms).
- Obsolete history entries marked `#~` are retained for translator context but are inactive.
- One visible untranslated entry: `umount --graceful` has empty `msgstr`.

**Dependencies**
- GNU gettext/libintl runtime (`setlocale`, message catalogs).
- util-linux build/install i18n pipeline that compiles `.po` into binary catalogs (`.mo`).

**Integration role**
- Provides Arabic localization across many commands in this chunk: `swapon`, `switch_root`, `tunelp`, `umount`, `unshare`, `wdctl`, `zramctl`, `agetty`, `mesg`, `script*`, `setterm`, `wall`, `write`, `bits`, `col*`, `column`, `hexdump`, `more`, `pg`, `rev`, `ul`.
- Directly affects `--help`, diagnostics, and interactive prompts shown to Arabic locale users.

**Risks**
- Placeholder/token corruption risk in `c-format` strings (runtime format bugs or mistranslations).
- CLI literals that must stay exact (`on|off`, `always|never|auto`, signal names, option names) can be accidentally localized.
- Empty translation (`--graceful`) causes fallback to English and inconsistent UX.
- RTL/invisible marks and spacing differences may affect readability/alignment in terminal output.
- Obsolete (`#~`) strings can mask drift if translators rely on stale phrasing.

**Study notes**
- Validate catalog integrity with `msgfmt -c` and placeholder checks.
- Review untranslated/fuzzy/stale entries, especially option-help text where correctness is operationally important.
- When syncing with upstream util-linux, prioritize entries with new namespace/security/storage options (`unshare`, `umount`, `zramctl`, `wdctl`).
