## Chunk Notes: `sources/gaming/wine/nls/icudtl.dat` (bytes `26476544-26738688`)

- **Purpose (inferred from visible content):** This chunk is ICU locale/resource payload data, mainly localized unit labels and formatting patterns (for example `{0}` placeholders) across many languages/scripts.
- **Important symbols/configuration visible here:** Repeated ICU resource markers like `ResB`; placeholder templates like `{0}` / `{1}`; large multilingual unit vocab (temperature, distance, volume, force, speed, pixel density, etc.); locale tables including `InstalledLocales` and `AliasLocales` with entries such as `en_*`, `zh_*`, `sat_Olck_IN`, `quc_GT`, etc.
- **Dependencies:** Consumed by ICU resource-loading code (not source-defined logic in this chunk). Data clearly aligns with CLDR-style locale/unit formatting resources and pluralized forms.
- **Integration role:** Provides runtime i18n text/format data for unit formatting, locale fallback/alias resolution, and script/region-specific display strings in Wine’s bundled ICU data (`icudtl.dat`).
- **Risks:** Binary corruption risk is high (non-text format, structured offsets); wrong encoding assumptions (UTF-16-like sequences shown) can break extraction; locale alias/list drift can cause fallback mismatches; difficult to diff/review semantically in raw form.
- **Study notes:** Treat as generated/vendor binary, not hand-edited. For deeper analysis, inspect via ICU tooling (`icupkg`, ICU resource dump tools) and compare against CLDR/ICU versioned source data rather than raw byte-level edits.
