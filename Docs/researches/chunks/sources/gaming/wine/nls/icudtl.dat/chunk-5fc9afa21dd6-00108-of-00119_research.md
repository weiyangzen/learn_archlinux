## CHUNK Notes — `sources/gaming/wine/nls/icudtl.dat` (chunk-5fc9afa21dd6-00108-of-00119)

### Purpose
This chunk appears to be **ICU locale resource payload** for **time-zone display names** (standard/daylight/generic forms) used in date/time internationalization.

### Important symbols / configuration seen
- Repeated resource-bundle markers like `ResB` and dense offset/index tables (binary lookup structures).
- Many UTF-16LE strings for timezone labels in multiple locales/scripts, including:
  - South Slavic forms (`vrijeme`, `ljetno`, `standardno`)  
  - Cyrillic timezone text  
  - Romance/Germanic strings (e.g., Catalan/German/Welsh-like localized names)
  - Southeast Asian locale entries (`ceb`, `ccp`, etc. fragments visible)
- Placeholder and format-style tokens:
  - `{0}` substitution patterns
  - `H:mm;-H:mm` style offset formatting pattern
- Many canonical timezone/metazone concepts:
  - Region/city/area names (e.g., Moscow, Vladivostok, Chatham, Falklands, etc.)
  - Antarctic station zones (Davis, Mawson, Vostok, Dumont d’Urville)
  - UTC/Greenwich-style entries

### Dependencies
- Depends on ICU runtime/resource loader semantics (resource key lookup + offset tables).
- Data likely derived from CLDR timezone naming datasets and packaged into ICU binary format.

### Integration role
- Serves as read-only runtime data for components needing localized timezone names:
  - time/date formatting
  - timezone name rendering in UI
  - locale-aware parsing/formatting paths in Wine-linked software

### Risks
- Binary data is highly structure-sensitive; manual edits can break resource offsets and crash/disable lookups.
- Locale regressions are easy to introduce if bundle version mismatches ICU code expectations.
- Large multilingual tables increase size; corruption can remain latent until a specific locale/timezone path is hit.

### Study notes
- Treat `icudtl.dat` as generated/vendor binary, not source-edited content.
- For debugging i18n issues, map symptom locale/timezone to ICU resource keys first, then verify bundle/version alignment.
- If patching is needed, regenerate from upstream ICU/CLDR tooling instead of hex-editing chunks.
