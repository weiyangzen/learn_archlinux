## `sources/gaming/wine/nls/icudtl.dat` (chunk `5fc9afa21dd6-00078-of-00119`, bytes `20185088-20447232`)

- **Purpose**
  - This chunk is part of ICU’s compiled data bundle (`icudtl.dat`), not source code.
  - It stores internationalization resources: localized date/time formats, relative-time phrases, script names, calendar era labels, and rule-based number formatting text.

- **Important symbols / configuration observed**
  - Repeated resource section markers and tables (e.g., `ResB` blocks).
  - ICU RBNF resource labels: `RBNFRules`, `OrdinalRules`, `SpelloutRules`.
  - Many CLDR-like pattern fragments:
    - Date/time skeletons and format tokens (`d`, `MMM`, `y`, `G`, `h:mm`, etc.).
    - Relative-time phrases (“in {0}…”, “last …”, “next …” equivalents in many languages).
    - Name-format templates (`{prefix} {surname}`, `{given} {surname}`, initials/monogram variants).
  - Calendar/era strings (notably many Japanese era names and year spans).

- **Dependencies**
  - Depends on ICU runtime data loading and CLDR-derived locale content.
  - Consumed by higher-level i18n APIs (formatting/parsing/collation/locale display), rather than directly by application logic.

- **Integration role**
  - Acts as a shared data backend for locale behavior in the Wine/Chromium i18n stack.
  - This specific byte range is heavily locale-text/rules focused (format strings + number spellout grammars), so it directly affects user-visible localization output.

- **Risks**
  - Binary artifact: manual editing is unsafe and non-reviewable at text diff level.
  - Any corruption/mismatch can break formatting/parsing across many locales at runtime.
  - Generated-data drift risk: updating ICU/CLDR changes outputs and may affect tests/snapshots.

- **Study notes**
  - Treat as generated vendor data; trace behavior via ICU APIs and locale IDs, not by patching this file.
  - For debugging localization differences, map output back to:
    1. locale data (CLDR),
    2. ICU version,
    3. RBNF rule set selection (`spellout`/`ordinal` paths).
