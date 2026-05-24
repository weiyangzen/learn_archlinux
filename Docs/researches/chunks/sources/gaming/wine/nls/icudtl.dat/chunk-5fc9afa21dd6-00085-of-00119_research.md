### `sources/gaming/wine/nls/icudtl.dat` (chunk `22020096-22282240`)

- **Purpose**
  - This chunk is binary ICU data, not source code. It appears to store locale/resource bundle content used for internationalization (date/time/number/unit/currency/message formatting).

- **Important symbols / configuration seen in this chunk**
  - Repeated bundle-like markers and binary table blocks (e.g., `ResB`, `SPRP`, dense offset/value arrays).
  - Readable ICU path-style keys such as:
    - `LOCALE/NumberElements/latn/...`
    - `patterns/currencyFormat`, `decimalFormat`, `percentFormat`, `scientificFormat`
  - Localized strings for weekdays/months/relative-time phrases in multiple languages (including Romance-language-looking data).

- **Dependencies**
  - Consumed by ICU runtime (and any embedding runtime expecting ICU dat payloads).
  - Strongly coupled to the exact ICU build/version expected by the loader.

- **Integration role**
  - Acts as a shared runtime data blob for locale-sensitive behavior in the Wine/Chromium stack (formatting, collation, calendar/number symbols, plural/relative text).

- **Risks**
  - **Version mismatch risk:** wrong `icudtl.dat` vs ICU library can break formatting/features.
  - **Corruption risk:** binary mutation causes hard-to-diagnose runtime i18n failures.
  - **Reviewability risk:** changes are opaque in text diffs; requires binary-aware validation.

- **Study notes**
  - Treat as generated/vendor artifact; avoid manual edits.
  - For deeper inspection, use ICU tooling (`icupkg`, `uresdump`) or `strings` + offset mapping to confirm bundle structure and locale coverage.
  - If this file changes, validate by smoke-testing locale/date/number formatting paths rather than line-based review.
