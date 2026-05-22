# Research: `sources/base-system/bash/po/eo.po`

## Purpose
This file is the Esperanto GNU gettext translation catalog (`.po`) for GNU Bash user-facing strings (errors, help text, builtins usage, shell diagnostics, signal names, parser/runtime messages, etc.). It localizes Bash output when locale/language resolve to `eo`.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: GNU bash 5.1`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2020-12-13 10:53+0700`
  - `Language: eo`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Formatting/semantic flags used heavily:
  - `#, c-format` entries require placeholder integrity.
  - `#, fuzzy` entries mark uncertain/stale translations needing review.
- Plural handling is present (e.g., `msgid`/`msgid_plural` with `msgstr[0]` and `msgstr[1]`).
- File includes translator glossary/style notes at top and obsolete entries (`#~`) at end.

## Dependencies
- GNU gettext toolchain semantics (`msgid`, `msgstr`, flags, plural rules, obsolete markers).
- Bash source extraction points (`#:` refs) from modules such as `builtins.c`, `jobs.c`, `parse.y`, `subst.c`, `shell.c`, `variables.c`, `siglist.c`.
- Runtime locale selection and compiled `.mo` generation in downstream build/packaging.

## Integration Role
- Acts as the Esperanto localization source for Bash message catalogs.
- Bridges Bash core/builtins/parser/runtime error emissions to translated user output.
- Coverage is broad: builtin help pages, shell option docs, runtime errors, parsing diagnostics, signal descriptions, and system interaction messages.

## Risks / Quality Findings
- Catalog drift risk: `POT-Creation-Date` (2025) is newer than `PO-Revision-Date` (2020), indicating upstream msgid evolution after last recorded translation revision.
- Fuzzy set is non-trivial (`80` fuzzy entries), which can degrade quality if shipped without review.
- Some untranslated entries remain (empty `msgstr`), including notable runtime strings (e.g., invalid regex and a few newer builtin/help messages).
- Large number of `c-format` entries (`247`) increases risk of placeholder mismatch regressions if edited incorrectly.
- A few translated strings appear to contain minor formatting/text artifacts (example: one wait-help tail ends with `"<"`), worth targeted QA in generated `.mo` output.

## Study Notes
- File facts: UTF-8 text, 216,982 bytes, 6,315 lines.
- Structural counts observed:
  - `entries=623`
  - `fuzzy_entries=80`
  - `plural_entries=1`
  - `obsolete_entries=10`
- Highest-referenced source modules in this catalog include `builtins.c`, `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, and `parse.y`.
- For maintenance, prioritize review of:
  1. fuzzy entries touching command usage/help signatures,
  2. untranslated runtime diagnostics,
  3. `c-format` placeholders and escaping consistency.
