# Research: sources/base-system/util-linux/po/vi.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/vi.po`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/vi.po/chunk-7e07eeb0db0c-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/vi.po/chunk-7e07eeb0db0c-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/vi.po/chunk-7e07eeb0db0c-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/util-linux/po/vi.po/chunk-7e07eeb0db0c-00004-of-00005_research.md` |
| 5 | 1048576-1147979 | `Docs/researches/chunks/sources/base-system/util-linux/po/vi.po/chunk-7e07eeb0db0c-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7e07eeb0db0c-00001-of-00005`

## `sources/base-system/util-linux/po/vi.po` (CHUNK `chunk-7e07eeb0db0c-00001-of-00005`)

### Purpose
- Vietnamese localization catalog for `util-linux` CLI tools and shared libraries.
- Maps upstream English `msgid` strings to Vietnamese `msgstr` for user-facing output (help text, errors, prompts, warnings).

### Important symbols / configuration in this chunk
- PO header metadata:
  - `Project-Id-Version: util-linux-2.26-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2015-02-15`
  - `Language: vi`, `charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translation state markers:
  - `#, fuzzy` appears often (needs review).
  - Some entries have empty `msgstr ""` (untranslated in this slice).
- Source references (`#:`) span many util-linux components:
  - `disk-utils/*` (`fdisk`, `sfdisk`, `cfdisk`, `mkswap`, `fsck*`, etc.)
  - `libfdisk/src/*`, `libmount/src/*`, `include/*`.
- Format-sensitive strings include C specifiers like `%s`, `%ju`, `%<PRIu64>`, `%d`, requiring exact placeholder compatibility.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) for catalog lifecycle.
- Runtime locale infrastructure (glibc locale selection, message lookup via gettext domains).
- Tight coupling to util-linux source string churn: when upstream changes `msgid`, this file must be merged/reviewed.

### Integration role
- This file is part of util-linux i18n assets used at build/install time.
- It directly affects safety-critical command UX in partitioning/mounting tools by localizing confirmations, warnings, and destructive-operation prompts.
- Acts as one locale variant among many under `po/`, feeding generated `.mo` catalogs.

### Risks observed in this chunk
- Major staleness risk: POT is from 2026 while PO revision is from 2015.
- High fuzzy/untranslated density can cause mixed-language output and ambiguous prompts.
- Placeholder mismatch risk in format strings could cause runtime formatting issues or misleading output.
- Terminology inconsistency across disk/partition concepts may increase operator error risk in destructive workflows.

### Study notes
- Prioritize review of `fuzzy`/empty entries in high-impact tools (`fdisk`, `sfdisk`, `cfdisk`, `mkswap`, `mount` paths in this chunk).
- Run strict checks: `msgfmt --check --check-format`.
- Compare against current POT via `msgmerge` and inspect changed format specifiers first.
- Establish glossary consistency for partition/sector/label/UUID terms before broad translation refresh.

### Chunk 2: `chunk-7e07eeb0db0c-00002-of-00005`

### CHUNK: `sources/base-system/util-linux/po/vi.po` (bytes 262144–524288)

**Purpose**
- This chunk is part of the Vietnamese gettext catalog for `util-linux`.
- It localizes error messages, status text, and `--help` output across many subtools (`libmount`, `login-utils`, `misc-utils`, `schedutils`, `sys-utils`, `lsfd-cmd`, etc.).

**Important symbols / configuration seen**
- `msgid` / `msgstr` translation pairs are the core data model.
- `#:` source references map each string to C source locations (useful for traceability during updates).
- Flags:
  - `#, c-format` indicates printf-style placeholders must remain format-compatible.
  - `#, fuzzy` marks translations needing review/refresh.
- Plural handling appears via `msgid_plural` + `msgstr[0]` entries.
- Translator directives like “Do not translate `e `” appear for classifier-prefixed messages.
- This chunk includes many CLI option/help strings for newer features (JSON output, filters, counters, summary modes, pidfd, zone/block operations, etc.).

**Dependencies**
- Depends on gettext/libintl message lookup in util-linux binaries.
- Indirectly depends on stable format strings from upstream C sources (placeholder shape/order must match).
- Depends on locale selection at runtime (`LANG`/`LC_MESSAGES`) to activate `vi` catalog usage.

**Integration role**
- Acts as i18n content consumed during build-time catalog compilation (`.po` -> `.mo`) and runtime localization.
- Central UX layer for Vietnamese users across many commands; especially important for diagnostics and destructive-operation warnings.

**Risks / quality concerns in this chunk**
- Many `fuzzy` and several empty `msgstr ""` entries suggest incomplete/stale localization.
- High risk of placeholder mismatch in `c-format` strings if untranslated/edited incorrectly.
- Mixed translated/untranslated output likely in real CLI sessions.
- Sensitive operational messages (mount/umount/login/security/device-destructive actions) need accurate Vietnamese phrasing to avoid user mistakes.

**Study notes**
- Prioritize review of:
  - `fuzzy` entries,
  - empty `msgstr`,
  - all `c-format` and plural forms,
  - classifier-prefixed strings (`e ...`) with “do not translate” constraints.
- For full-file assessment, inspect other chunks for header metadata (e.g., plural rules, translator info) and consistency conventions.

### Chunk 3: `chunk-7e07eeb0db0c-00003-of-00005`

**File: `sources/base-system/util-linux/po/vi.po` (chunk `524288-786432`)**

### Purpose
This chunk is a GNU gettext PO segment for Vietnamese (`vi`) localization of util-linux user-facing messages. It maps English `msgid` strings to Vietnamese `msgstr` for many `sys-utils/*` tools.

### Important symbols / configuration
- `msgid` / `msgstr`: source string to translation mapping.
- `#:` source references (for example `sys-utils/mount.c:...`) tie each string to C call sites.
- Flags like `#, fuzzy` mark low-confidence/outdated translations that need review.
- `c-format`, `msgid_plural`, `msgstr[0]` indicate format/plural-sensitive entries.
- Format tokens to preserve exactly: `%s`, `%d`, `%ju`, `%<PRId64>`, positional `%1$s`, newline layout in usage/help text.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgfmt`) and locale runtime loading.
- util-linux source files listed in `#:` comments (for example `dmesg.c`, `mount.c`, `unshare.c`, `setpriv.c`, `lsipc.c`, `lscpu.c`).
- Kernel/feature-dependent wording reflected in strings (namespaces, RTC ioctls, Landlock, idmapped mounts, POSIX IPC, watchdog, zram).

### Integration role
- Provides Vietnamese CLI UX for core base-system utilities.
- Directly affects help output, warnings, and error diagnostics for high-impact admin commands (`mount/umount`, `swapon/swapoff`, `nsenter/unshare`, `hwclock`, `setpriv`, `lscpu`, etc.).
- Keeps translated docs aligned with newly added upstream options/features.

### Risks
- High count of `fuzzy` and empty `msgstr` entries implies stale or incomplete localization.
- Any placeholder mismatch in `c-format` strings can cause runtime formatting errors.
- Outdated option text can mislead operators (especially for destructive/system-level tools).
- Mixed old/new terminology may reduce clarity in incident/debug contexts.

### Study notes
- Prioritize validation of format-safe strings with `msgfmt --check-format`.
- Review fuzzy entries first for critical tools: `mount`, `umount`, `swapon`, `unshare`, `nsenter`, `hwclock`.
- Compare help-text translations against current option sets in referenced C files to catch drift.
- Since this is a partial chunk, keep conclusions scoped to translation quality and coverage, not full-file metadata/completeness.

### Chunk 4: `chunk-7e07eeb0db0c-00004-of-00005`

## `sources/base-system/util-linux/po/vi.po` (chunk `00004/00005`)

**Purpose**
- Vietnamese gettext catalog for `util-linux` user-facing CLI text.
- This chunk is dominated by terminal/text utility strings: `agetty`, `mesg`, `script*`, `setterm`, `wall`, `write`, `bits`, `col*`, `column`, `hexdump`, `more`, `pg`, `rev`, `ul`, plus some `zramctl`.

**Important symbols/configuration in this chunk**
- `msgid` / `msgstr`: source English vs Vietnamese translation.
- `#, c-format`: format-string-bearing entries (`%s`, `%d`, `%ju`, etc.) that must stay placeholder-compatible.
- `#, fuzzy`: translation marked uncertain/outdated; needs review before being considered final quality.
- `msgid_plural` + `msgstr[0]`: plural handling (Vietnamese often single-form in PO setups).
- `#:` source references (e.g., `term-utils/agetty.c:...`) map strings to code callsites.
- `#~`: obsolete/deleted historical translations retained in PO history, not active runtime messages.

**Dependencies**
- GNU gettext toolchain/runtime (`po` compilation to `mo`, locale selection via environment).
- Tight coupling to source string literals in many `util-linux` C files under `term-utils/` and `text-utils/`.

**Integration role**
- Supplies localized help text, diagnostics, prompts, and status lines for many utilities.
- Acts as a cross-cutting UX layer: any CLI option/help change in C sources must be reflected here to avoid stale localization.

**Risks observed in this chunk**
- High number of `fuzzy` entries suggests drift after upstream message changes.
- Some untranslated/empty `msgstr` remain (English fallback likely).
- Format-string safety risk if placeholders diverge from `msgid` (ordering/count/type).
- Option/help text can become semantically inconsistent when flags evolve (`--table-*`, `script` logging options, etc.).
- Large `#~` obsolete block increases maintenance noise and review difficulty.

**Study notes**
- Prioritize auditing `c-format` + `fuzzy` entries first (highest correctness risk).
- Validate command-line option descriptions against referenced source lines for current behavior.
- Review terminology consistency for terminal/session concepts across `agetty`/`script`/`more`/`column`.
- Keep obsolete `#~` content out of active QA scope unless doing cleanup/refactoring of the PO file.

### Chunk 5: `chunk-7e07eeb0db0c-00005-of-00005`

## Chunk `chunk-7e07eeb0db0c-00005-of-00005` (`sources/base-system/util-linux/po/vi.po`, bytes `1048576-1147979`)

### Purpose
This chunk is a **Vietnamese gettext catalog segment** for util-linux, and this specific region is dominated by **obsolete translations** (`#~ msgid` / `#~ msgstr`) of CLI help, usage, warnings, and runtime errors across many utilities (`fsck`, `mount`, `umount`, `fdisk`, `losetup`, `hwclock`, `login`, `shutdown`, etc.).

### Important symbols / configuration
- `#~` prefix: marks entries as **obsolete** (removed from active POT); typically ignored for runtime catalogs.
- `msgid` / `msgstr`: source English string and Vietnamese translation.
- Format placeholders are frequent and critical: `%s`, `%d`, `%ld`, `%m`, `%<PRIu64>`, escaped newlines.
- Content type is mostly:
  - option/help blocks (`Usage:`, `Options:`),
  - safety warnings (partition-table destruction, shutdown notices),
  - syscall/runtime errors (`fork`, `exec`, `ioctl`, `malloc`, `stat`).

### Dependencies
- GNU gettext PO workflow (`xgettext`, `msgmerge`, `msgfmt`).
- util-linux command sources that emit these exact `msgid` strings.
- Locale/NLS runtime (`LANG=vi_*`, compiled `.mo` catalogs).

### Integration role
- Historical translation memory for Vietnamese localization.
- Even though obsolete, these entries can aid translators when strings reappear.
- Active user-facing behavior depends only on non-obsolete entries compiled into `.mo`; this chunk is mostly archival unless reactivated.

### Risks
- Placeholder mismatch risk if obsolete entries are revived without validation.
- Translation quality inconsistency exists (terminology drift, awkward phrasing, occasional typo/grammar issues).
- High-impact warning text (disk/partition/shutdown) may be semantically weakened if reused unreviewed.
- Mixed legacy scope suggests strings may come from deprecated/removed utilities; blindly restoring them can create stale UX.

### Study notes
- This final chunk appears to be a **legacy-heavy tail** of `vi.po`.
- For maintenance, prioritize:
  - placeholder integrity checks (`msgfmt --check-format`),
  - pruning or re-review of obsolete blocks,
  - consistency pass on critical operational/safety messages.
