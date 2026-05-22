# Research: `sources/base-system/bash/po/ro.po`

## Purpose
Romanian (`ro`) GNU gettext translation catalog for Bash user-facing strings (runtime diagnostics, builtin help text, option usage lines, parser/runtime errors, and informational output). It localizes messages emitted across core shell codepaths and builtin commands.

## File Profile
- Path: `sources/base-system/bash/po/ro.po`
- Type: UTF-8 text GNU PO file
- Size: 251,855 bytes
- Length: 6,567 lines
- Catalog header declares:
  - Project: `bash 5.3-rc2`
  - POT creation: `2025-04-22 09:37-0400`
  - PO revision: `2025-06-03 19:37+0200`
  - Language: `ro`
  - Plural rule: `nplurals=3` with Romanian-specific expression
  - Generator: `Poedit 3.5`

## Important Symbols / Config
- PO structural symbols used:
  - `msgid`/`msgstr` pairs for source/translation mapping
  - `#, c-format` flags for `printf`-style placeholder safety
  - Source references (`#:`) to Bash implementation files
  - Obsolete translations (`#~`) retained for history/context
- Quantitative structure:
  - Active `msgid`: 613
  - Active `msgstr`: 612 (plus header-style multiline blocks)
  - `msgid_plural`: 1
  - `c-format` entries: 246
  - `fuzzy` entries: 0
  - Obsolete `#~ msgid`: 10

## Dependencies
- Upstream POT extraction from Bash sources (e.g., `builtins.c`, `jobs.c`, `subst.c`, `parse.y`, `shell.c`, etc.).
- GNU gettext toolchain for validation/compilation (`msgfmt`); local check succeeded with `--check --check-format`.
- Runtime dependency is Bash i18n/NLS support (`LC_MESSAGES`/locale selection) when this catalog is installed and compiled into `.mo`.

## Integration Role in Repository
- Acts as localization data, not executable logic.
- Supports packaging/distribution of localized Bash for Romanian-speaking users.
- Broad cross-module linkage via `#:` references; highest reference density appears in:
  - `builtins.c`
  - `siglist.c`
  - `variables.c`
  - `builtins/common.c`
  - `jobs.c`
- Includes extensive translations for `help` text blocks, which are high-visibility UX strings for shell users.

## Risks / Quality Notes
- Translation drift risk against future Bash POT updates (new/changed msgids may appear as untranslated in future syncs).
- `c-format` entries require strict placeholder parity; currently structurally valid per `msgfmt --check-format`.
- A small set of obsolete entries (`#~`) can cause reviewer confusion if not distinguished from active strings.
- Some phrasing/style choices are translator-preference heavy (visible inline translator notes), which may affect consistency across commands.

## Study Notes
- Header comments include translation chronology and maintainership details, useful for provenance and review history.
- Pluralization is explicitly configured for Romanian’s 3-form rule; this is the key locale-specific behavior to preserve.
- File mixes short diagnostics and long multi-paragraph builtin help text; reviewing long blocks is important for formatting fidelity and line-break-sensitive output readability.
- This catalog is structurally healthy at scan time (no fuzzy markers, no `msgfmt` validation errors).
