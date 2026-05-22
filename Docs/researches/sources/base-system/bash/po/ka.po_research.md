# Research: sources/base-system/bash/po/ka.po

## Purpose
Primary Georgian translation source for Bash user-facing text (errors, warnings, usage strings, help/man-style builtin docs, signal names). This is the authoritative editable catalog used to generate `ka.gmo`.

## Important symbols/config
- Header metadata:
  - `Project-Id-Version: bash-5.3-rc2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2025-07-13 06:08+0200`
  - `Last-Translator: Temuri Doghonadze`
  - `Language: ka`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Poedit 3.6`
- Structural markers heavily used:
  - source references (`#:`) to Bash codebase locations
  - format constraints (`#, c-format`) for printf-style placeholders
  - plural handling (`msgid_plural`, `msgstr[0]`, `msgstr[1]`)
  - obsolete history entries (`#~ msgid`)

## Quantitative profile
- File size: `149,730` bytes
- Lines: `4,284`
- Message stats (`msgfmt --statistics`): `407 translated`, `205 untranslated`
- Raw line-level counts:
  - `msgid`: `613`
  - `msgstr`: `612`
  - empty `msgstr ""`: `210`
  - `#, c-format`: `246`
  - obsolete `#~ msgid`: `8`
  - `msgid_plural`: `1`

## Dependencies
- Upstream Bash POT template updates (source string churn).
- GNU gettext toolchain (`msgfmt`, `msgunfmt`, editors like Poedit).
- Bash source files named in `#:` comments (e.g., `builtins.c`, `parse.y`, `subst.c`, `jobs.c`, `shell.c`).

## Integration role
- Localization source of truth in package sources.
- Feeds packaging build steps to produce `.gmo` deployed into locale directories.
- Provides translated CLI UX for errors/help across a broad Bash surface: parser diagnostics, builtins usage/help, job control, signal text, memory/debug warnings.

## Risks
- Coverage gap: 205 untranslated messages, with concentration in long builtin help blocks and advanced diagnostics.
- Placeholder safety: 246 `c-format` entries require strict `%` token parity; mistranslations can cause runtime formatting issues.
- Drift/maintenance: frequent upstream Bash message updates can quickly invalidate translation completeness.
- Mixed quality risk: some translated lines show minor terminology/grammar inconsistency; requires reviewer pass for user-facing polish.

## Study notes
- Highest reference density is around `builtins.c` (largest share), then `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, and `subst.c`; this indicates builtins/help text dominate remaining work.
- Large portions of detailed builtin documentation (`msgid` multi-line help text) remain untranslated.
- No `fuzzy` markers detected, suggesting untranslated items are explicit empties rather than tentative translations.
- Obsolete (`#~`) entries are present and useful for historical context but not active in runtime catalogs.
