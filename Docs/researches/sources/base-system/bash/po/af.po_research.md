# Research: sources/base-system/bash/po/af.po

## Purpose
Primary editable Afrikaans gettext translation catalog for Bash messages (errors, diagnostics, builtin usage/help text, signal names, and parser/runtime output).

## Important Symbols / Config
- Header highlights:
  - `Project-Id-Version: bash 2.0`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2004-03-17 13:48+0200`
  - `Language: af`
  - `Content-Type: text/plain; charset=ISO-8859-1`
- Catalog structure includes active entries plus many obsolete (`#~`) historical entries.
- Contains plural handling (`msgid_plural`) and many `c-format` messages that require placeholder fidelity.

## Quantitative Profile (full-file pass)
- Total entries: 752
- Fuzzy entries: 342
- Obsolete entries: 139
- Plural entries: 1
- Entries with non-empty translations: 251
- Entries with empty translations: 362
- `c-format` flagged entries: 240
- Most referenced source buckets include `builtins.c`, `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, `parse.y`, `expr.c`, `shell.c`.

## Dependencies
- Updated by gettext tooling (`msgmerge`, `msginit`, `xgettext` pipeline) via `po/Makefile` targets.
- Coupled to file list in `POTFILES.in` and builtins-specific extraction rules.
- Compiles into `.gmo/.mo` runtime catalogs.

## Integration Role
Central translation source for Afrikaans localization quality and coverage across Bash user-visible strings.

## Risks
- Very old PO revision date vs recent POT creation strongly suggests staleness and large untranslated surface.
- High fuzzy/untranslated counts increase risk of mixed-language UX and confusing diagnostics.
- ISO-8859-1 source encoding plus legacy content may create encoding pitfalls in modern UTF-8-heavy workflows.
- `c-format` entries require careful placeholder parity (`%s`, `%d`, etc.); mistranslation can cause runtime format issues.

## Study Notes
- Includes extensive builtin help text blocks and parser/runtime diagnostics; updates should prioritize high-frequency error/help paths.
- Obsolete segment indicates long translation history and potential cleanup opportunities.
