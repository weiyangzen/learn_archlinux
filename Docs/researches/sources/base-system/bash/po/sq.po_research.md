# Research: sources/base-system/bash/po/sq.po

## Purpose
Albanian (`sq`) GNU gettext translation catalog for Bash messages and builtin help text. This file localizes runtime diagnostics, parser errors, signal names, usage lines, and long-form `help` output strings used by Bash.

## Important symbols and configuration
- Catalog header:
  - `Project-Id-Version: bash 5.2-rc1`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2022-11-01 22:19-0400`
  - `Language: sq`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `Content-Type: text/plain; charset=UTF-8`
- Structural metrics observed in file:
  - Size: `119044` bytes
  - Lines: `4374`
  - `msgid` entries: `613`
  - `msgid_plural` entries: `1`
- Translation coverage snapshot:
  - Non-empty single-line `msgstr`: effectively only one visible translated entry (`"bad array subscript"`)
  - Most `msgstr`/`msgstr[n]` entries are empty placeholders.
- Content scope includes:
  - Core runtime errors (`execute_cmd.c`, `parse.y`, `subst.c`, `variables.c`, etc.)
  - Builtin synopsis strings (`builtins.c` command signatures)
  - Full builtin help paragraphs (very long multi-line doc strings)
  - Signal descriptions (`siglist.c`)

## Dependencies
- GNU gettext tooling and runtime locale loading (`msgfmt`, `.mo` generation).
- Bash source string extraction pipeline (references in comments like `#: builtins.c:...`, `parse.y:...`).
- Locale/plural behavior depends on correct interpretation of `Plural-Forms` for Albanian.

## Integration role
- Lives under Bash `po/` localization tree (`sources/base-system/bash/po`).
- Serves as source for compiled Albanian message catalog consumed when Bash runs under `LANG=sq*`.
- Directly affects UX for shell errors/help in Albanian environments in this repository’s base-system Bash stack.

## Risks and maintenance concerns
- High incompleteness risk: the catalog appears largely untranslated, so Albanian users will mostly see English fallbacks.
- Staleness mismatch: template date is 2025 while revision date is 2022, implying likely drift against current message set.
- Placeholder safety risk for future edits: many entries are `c-format`; incorrect `%` placeholder handling can break formatting or produce runtime translation warnings.
- Long help blocks are sensitive to whitespace/newline preservation; careless edits can degrade readability or parser expectations in generated catalogs.

## Study notes
- This is a text, readable GNU gettext catalog (`file` reports ASCII gettext text).
- The first translation entry contains a probable typo (`"is vargut"` likely intended as Albanian possessive form).
- Priority improvement path: run `msgmerge` against current POT, then fill high-frequency diagnostics and builtin usage/help strings first.
