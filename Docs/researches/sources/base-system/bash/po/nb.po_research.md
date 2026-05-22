# Research: sources/base-system/bash/po/nb.po

## Purpose
`nb.po` is the Norwegian Bokmal gettext catalog for GNU Bash user-facing strings (errors, warnings, built-in help text, and runtime diagnostics). It localizes Bash core behavior and builtins for `LANG=nb` environments.

## File Metadata
- Path: `sources/base-system/bash/po/nb.po`
- Type: GNU gettext message catalog, UTF-8 text
- Size: 208246 bytes
- Length: 6108 lines

## Important Symbols and Configuration
- Header metadata:
  - `Project-Id-Version: bash-5.2-rc1`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2022-07-03 20:40+0200`
  - `Language: nb`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Poedit 2.2.3`
- Catalog structure (current, non-obsolete and obsolete mixed in file):
  - `msgid` entries: 613
  - `msgstr` entries: 614 (includes plural-form indexing)
  - pluralized message groups: 1
  - fuzzy entries: 69
  - untranslated entries: 10 (`msgfmt --statistics`)
  - obsolete (`#~`) lines present: 63

## Dependencies
- Build/runtime localization pipeline depends on GNU gettext tooling and Bash i18n loading behavior.
- Primary tooling used for validation in this review:
  - `msgfmt -c --statistics`
  - `msgattrib` (fuzzy/untranslated inspection)
- String provenance references are embedded via `#:` comments pointing to Bash source files (e.g., `builtins.c`, `variables.c`, `shell.c`, `subst.c`, `jobs.c`).

## Integration Role
- This file is part of Bash's `po/` translation set and is compiled into machine-object catalogs (`.mo`) during localization packaging.
- It maps source strings from core interpreter paths and builtins help output into Norwegian Bokmal equivalents.
- Coverage breadth is high: references span parser, execution engine, job control, variable subsystem, and many builtins.

## Key Observations
- Reference density by source indicates strongest coupling to:
  - `builtins.c` (154 refs)
  - `siglist.c` (43)
  - `variables.c` (40)
  - `builtins/common.c` (39)
  - `jobs.c` (37)
  - `subst.c` (36)
- Format-sensitive translations are common (`#, c-format`), so placeholder integrity is critical.
- Fuzzy entries include operationally important strings such as `command not found`, `cannot execute`, and several parser/syntax diagnostics.
- Untranslated current entries include notable diagnostics such as:
  - `%s: builtin names may not contain slashes`
  - `string length`
  - `invalid regular expression ...`
  - `--: assignment requires lvalue`
  - `++: assignment requires lvalue`

## Risks
- Localization drift risk: template date (`2025-04-22`) is newer than translation revision (`2022-07-03`), consistent with fuzzy/untranslated backlog.
- UX consistency risk: untranslated/fuzzy error text can produce mixed-language terminal output.
- Formatting risk: large `c-format` surface area means regressions are possible if `%` placeholders diverge across updates.
- QA noise risk: gettext warnings indicate control-character escapes (`\a`, `\r`, `\v`) in internationalized strings, which may merit review for message hygiene.

## Study Notes
- For maintenance, prioritize resolving the 69 fuzzy entries and 10 untranslated entries before release packaging.
- Re-run `msgfmt -c --statistics` after updates to ensure placeholder correctness and to track completion trend.
- Pay extra attention to high-frequency source domains (`builtins.c`, `variables.c`, `jobs.c`, `subst.c`) where upstream churn likely introduces new msgids.
