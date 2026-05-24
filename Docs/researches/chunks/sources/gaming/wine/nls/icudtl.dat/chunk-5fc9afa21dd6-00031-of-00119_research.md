## `sources/gaming/wine/nls/icudtl.dat` (chunk `7864320-8126464`)

- **Purpose**
  - Binary ICU data segment (not source code), likely part of locale/resource bundles used for internationalization.
  - This chunk is dominated by serialized text tables and index blocks, not executable logic.

- **Important symbols/configuration observed**
  - Repeated `ResB` markers and dense offset/index-like numeric blocks suggest internal resource-bundle structures.
  - Large runs of UTF-16 strings in multiple languages/scripts (Cyrillic + Latin locales).
  - Many currency-related names and variants appear, including historical forms and date-ranged labels (examples include patterns like `(... 1973–2017)`, `XBC`, `XBD`, `UVC`, `WIR`, CFA variants).
  - Strong evidence this includes CLDR-style localized currency display names (current + legacy currencies).

- **Dependencies**
  - Consumed by ICU runtime/data loader (via packaged `.dat` bundle format).
  - Indirectly used by Wine/embedded components that call ICU for locale display, currency names, formatting, and likely collation/date data.

- **Integration role**
  - Acts as shared i18n data backing; application/runtime code queries ICU APIs, which resolve into entries stored here.
  - `nls/` placement indicates this is part of language/locale infrastructure rather than feature-specific logic.

- **Risks**
  - Opaque binary blob: hard to diff/review semantically in normal code review.
  - High corruption sensitivity: byte-level edits can invalidate offsets/checksums and break ICU loading.
  - Locale/currency regressions can be silent until specific region/language paths are exercised.

- **Study notes**
  - Treat as generated/vendor data; do not hand-edit.
  - For analysis, use ICU tooling (`icupkg`, `icuinfo`, bundle/resource dump utilities) and UTF-16 string extraction to map offsets to bundle keys.
  - Validate changes with locale/currency regression tests across multiple languages, especially legacy-currency paths.
