# Research: sources/base-system/bash/po/tr.po

## Purpose
Turkish GNU gettext translation catalog for Bash runtime messages and builtin help text. It maps English `msgid` strings from Bash source modules to Turkish `msgstr` values and is compiled into locale data (`tr.gmo`) for i18n at runtime.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: bash-5.2-rc1`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2024-02-13 22:49+0300`
  - `Language: tr`
  - `Plural-Forms: nplurals=2; plural=(n != 1)`
- Format flags heavily used: `#, c-format` entries require placeholder/order fidelity.
- Includes singular/plural pair for help keyword output (`msgid` + `msgid_plural`, `msgstr[0]`/`msgstr[1]`).
- Contains obsolete legacy entries marked with `#~` (historical strings no longer in active POT set).

## File Composition Snapshot
- Size: 201,069 bytes; 5,804 lines; UTF-8 gettext text.
- Parsed entry count: 623.
- Entries with source references (`#:`): 621.
- `fuzzy` entries: 79.
- Entries with empty translation (`msgstr ""`): 121.
- `c-format` entries: 246.
- Pluralized entries: 1.
- Obsolete entries (`#~`): 10.

## Dependency Surface
- Upstream sources: references span many Bash files, especially:
  - `builtins.c` (largest share)
  - `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, `parse.y`, `expr.c`, `shell.c`, etc.
- Build/toolchain dependencies:
  - GNU gettext tooling (`msgfmt`, `msgmerge`) and Bash `po/` build rules.
  - Locale runtime loading via system/libc gettext implementation.

## Integration Role
- This file is the Turkish localization source of truth in `sources/base-system/bash/po/`.
- During build, it is converted to binary catalog (`tr.gmo`) consumed by Bash when locale is Turkish.
- It localizes both terse diagnostics and long-form builtin command help blocks, so quality affects CLI usability, troubleshooting, and documentation parity.

## Risks / Quality Concerns
- Translation drift risk: POT date is 2025-04-22 while PO revision is 2024-02-13; there are many untranslated/fuzzy entries indicating lag behind current template.
- Runtime message quality risk: 79 fuzzy entries may ship approximate/older wording if not reviewed.
- Help coverage risk: several long builtin help texts are still empty, which causes fallback to English and inconsistent user experience.
- Formatting risk in `c-format` strings: placeholder mismatch or reorder mistakes can break message rendering.
- Terminology consistency risk: Turkish terminology varies across long-lived catalogs (historical translators across years).

## Study Notes
- Prioritize review queue by impact:
  1. Fuzzy + empty `msgstr` entries in builtins/help paths.
  2. High-frequency runtime diagnostics from `builtins.c`, `variables.c`, `subst.c`.
  3. `c-format` strings with positional args and quoting.
- Validate with gettext checks (`msgfmt --check`) and targeted Bash smoke tests under `LANG=tr_TR.UTF-8`.
- Keep obsolete `#~` entries for translator context only; do not treat as active runtime coverage.
