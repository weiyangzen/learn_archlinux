# Research: sources/base-system/bash/po/insert-header.sin

## Purpose
Sed script template used to inject a header file before the first PO header entry (`msgid ""`) during special English catalog generation flows.

## Important symbols and config
- File type: ASCII text script (`672` bytes, `23` lines).
- Core control pattern: `/^msgid /{ ... }`.
- Uses sed hold space to distinguish first vs later `msgid` occurrences:
  - Empty hold space => first match => execute `r HEADER`.
  - Non-empty hold space => later matches => no-op.
- Includes label flow (`:a`, `:b`, branch commands) to preserve current line while inserting file content.
- `HEADER` is a literal token placeholder meant for substitution by calling Make rules.

## Dependencies
- Referenced by `sources/base-system/bash/po/Rules-quot`:
  - Generates `en@quot.insert-header` and `en@boldquot.insert-header` from this template via:
    - comment stripping (`sed -e '/^#/d'`)
    - `HEADER` token replacement with concrete header filenames.
- Consumed in a gettext pipeline (`msginit | sed -f ... | msgconv | msgfilter`) for `en@quot` variants.

## Integration role
- Small but critical preprocessing utility in i18n build automation.
- Ensures language-variant headers are inserted exactly once at the top of generated PO content for quotation-style variants.

## Risks
- Assumes PO structure where first `msgid` is the header entry; malformed inputs could produce misplaced insertion.
- Reliance on literal token replacement (`HEADER`) means caller-side substitution must remain exact.
- Script logic depends on sed hold-space semantics; portability is generally good but brittle if heavily modified.

## Study notes
- Keep this script as template-only; variant-specific behavior should stay in `Rules-quot` substitutions.
- If debugging generated `en@quot.po` headers, inspect generated `*.insert-header` scripts first.
