# Research: `sources/base-system/bash/po/et.po`

## Purpose
Estonian (`et`) GNU gettext translation catalog for Bash diagnostics, builtin help text, and runtime status/error strings. This is the editable source (`.po`) used to produce a binary message catalog for locale-aware output.

## Important Symbols and Config
- Header metadata:
  - `Project-Id-Version: bash 5.3-rc2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2025-06-24 12:49+0300`
  - `Language: et`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Content-Type: text/plain; charset=UTF-8`
- Entry shape:
  - Standard `msgid`/`msgstr` pairs with source anchors (`#:`) to Bash C/def/y files.
  - One pluralized entry (`msgid_plural` + indexed `msgstr[n]`).
  - Heavy use of `#, c-format` entries (format placeholder-sensitive).
- Structural metrics from full-file parsing:
  - `613` `msgid` entries detected.
  - `238` `c-format` flagged entries.
  - `0` fuzzy flags, `0` obsolete lines.
  - `msgfmt --statistics`: `344 translated`, `268 untranslated`.

## Dependencies
- GNU gettext tooling (`msgfmt`, `msgattrib`, `msgmerge`) for validation/compile/merge workflows.
- Bash source string inventory (references point into files like `builtins.c`, `variables.c`, `parse.y`, `subst.c`, etc.).
- Runtime locale environment (`LANG`, `LC_MESSAGES`, installed locale data) for activation.

## Integration Role
- Localization source artifact in Bash build and packaging pipeline.
- During build/package, this `.po` is compiled to machine-object form (`.mo`/`.gmo`) and installed under locale trees.
- At runtime, Bash resolves translated messages via gettext domain lookup when Estonian locale is selected.

## Risks
- Coverage gap: `268` untranslated messages means partial English fallback in Estonian UI/diagnostics.
- Format-string safety: high `c-format` density increases risk of placeholder order/type mismatches during updates.
- Upstream churn risk: frequent Bash string updates can age this catalog quickly without regular `msgmerge`.
- Terminology drift risk across builtins/help text when untranslated/new strings accumulate.

## Study Notes
- Source-reference concentration is strongest in core Bash files (`builtins.c` highest reference volume, then `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`), indicating broad command-surface impact.
- Catalog metadata indicates very recent translator activity (2025-06-24), but translation completeness is still in-progress.
- No fuzzy entries suggests unresolved items are primarily untranslated rather than marked for review.
