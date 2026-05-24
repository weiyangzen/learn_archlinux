## `sources/gaming/wine/nls/icudtl.dat` (chunk `10223616-10485760`)

### Purpose
Binary ICU data payload (`icudtl.dat`) used for internationalization at runtime. This chunk is clearly from ICU resource tables, not executable logic.

### Important symbols/configuration seen in this chunk
- Resource markers: repeated `ResB` blocks (ICU resource-bundle structures).
- Currency metadata keys: `CurrencyMap`, `CurrencyMeta`, `tender`.
- Large ISO code sets:
  - Currencies: `USD`, `EUR`, `JPY`, `XDR`, `XAU`, many historic codes (`BYR`, `ZWD`, etc.).
  - Regions: dense country/territory lists (`US`, `GB`, `XK`, `ZZ`, etc.).
- Locale/resource tags in bundle text, e.g. `sr_Latn_ME`, `sr_Cyrl_XK`, and many localized currency-name strings in multiple languages/scripts.
- Historic validity strings/ranges embedded in names (examples include periods like `1991–1998`, `2008–2018`, `1977–2017`).

### Dependencies
- Consumed by ICU runtime APIs (locale/currency/name/plural/date-related lookups).
- Must match the ICU data format expected by the corresponding ICU consumer/library build.

### Integration role
- Acts as a shared runtime data blob for localization behavior in Wine-distributed components.
- Likely loaded early by ICU initialization; resource lookups then resolve currency/locale text and metadata from this file.

### Risks
- Data/library version mismatch can cause lookup failures, bad formatting, or runtime errors.
- Silent localization regressions are easy (currency names, territory mappings, historic currency handling).
- Binary-only diffs are hard to review; accidental corruption is difficult to detect manually.

### Study notes
- This chunk is primarily currency/locale resource content.
- For deeper validation, inspect with ICU tools (`icupkg`, `icuinfo`) and compare against expected CLDR/ICU version metadata.
- Treat as generated/vendor artifact; avoid manual edits and prefer replacement from authoritative ICU build outputs.
