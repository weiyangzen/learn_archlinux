### CHUNK: `sources/gaming/wine/nls/icudtl.dat` (bytes `9437184-9699328`)

- **Purpose:** This slice is binary ICU data (resource bundle payload), not source code. It contains locale/NLS tables for currency display and formatting.
- **Important symbols/configuration observed:** `ResB` bundle headers; `Currencies`, `Currencies%narrow`, `Currencies%variant`, `CurrencyPlurals`, `CurrencyUnitPatterns`, `currencySpacing`, `beforeCurrency`, `afterCurrency`, `currencyMatch`, `surroundingMatch`, `insertBetween`, `Version`; plural keys (`one`, `other`, `few`, `many`, `two`, `zero`); many ISO currency codes (current + historic, e.g. `USD`, `EUR`, `JPY`, `XAF`, `ADP`, `AFA`, etc.); locale tags (e.g. `en_001`, `sr_Cyrl_RS`, `pa_Arab_PK`) and many UTF-16 localized currency names across scripts.
- **Dependencies:** Consumed by ICU runtime APIs (currency names, pluralized units, spacing rules). Correct behavior depends on compatibility between this data blob and the ICU library version loading it.
- **Integration role:** Provides the lookup data used by locale-aware number/currency formatting in Wine-distributed components; applications relying on ICU currency formatting resolve names/symbols/plurals from this blob.
- **Risks:**  
  - Binary corruption or truncation can break ICU resource loading.  
  - Data/ICU-version mismatch can cause missing-resource fallbacks or wrong formatting.  
  - Manual editing is unsafe; structure is packed binary with internal offsets/tables.
- **Study notes:**  
  - Treat as generated artifact, not hand-maintained text.  
  - For deeper inspection, use ICU tooling (`icupkg`, `icuinfo`) or controlled extraction/`strings` with UTF-16 awareness to map bundle paths and locale entries.
