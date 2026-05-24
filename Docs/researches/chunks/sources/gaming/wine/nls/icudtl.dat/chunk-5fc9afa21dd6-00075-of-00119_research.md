### CHUNK Notes — `sources/gaming/wine/nls/icudtl.dat` (bytes `19398656-19660800`)

**Purpose**
- This chunk is binary ICU/CLDR payload data (not source code), containing localization resources used at runtime for formatting, collation, aliases, and timezone behavior.
- Evidence in-chunk: repeated `ResB` blocks (ICU resource bundles), `cnvt` blocks, Unicode copyright text, and many locale/timezone string tables.

**Important symbols/configuration observed**
- Timezone mapping tables and IDs:
  - `mapTimezones`, `metazoneIds`, `metazoneInfo`, `primaryZones`
  - Many IANA IDs (`America:*`, `Europe:*`, `Asia:*`, `Pacific:*`, etc.)
  - Historic transition timestamps (e.g., many `YYYY-MM-DD HH:MM` records).
- Locale alias/normalization tables:
  - `alias`, `language`, `script`, `territory`, `subdivision`, `variant`, `defaultContent`, `deprecated`, `replacement`.
- Resource/format metadata:
  - `ResB` entries and `cnvt` entries with tags like `macos-0_2-10.2`, `macos-29-10.2`, `macos-35-10.2`.
  - Large UTF-16 string pools with date/time/unit patterns and localized names (multiple languages visible).

**Dependencies**
- Requires ICU runtime/resource-loader compatibility with this binary layout/version.
- Depends on Unicode/CLDR data model semantics (aliases, metazones, calendar/time formatting rules).

**Integration role**
- Serves as runtime data backend for internationalization in Wine-side components that embed/use ICU (`icudtl.dat` packaging style).
- Enables locale-aware formatting, timezone conversion/display, and language/script/territory canonicalization.

**Risks**
- Binary is opaque/difficult to diff-review; corruption or version mismatch can break i18n globally.
- Timezone/political rule staleness risk if data isn’t refreshed.
- Alias/deprecation behavior can change output unexpectedly across locales.

**Study notes**
- Best analyzed with ICU tooling (`icupkg`, `icuinfo`) rather than raw hex/string dumps.
- For change tracking, focus on extracted bundle keys (`metazone*`, alias tables, transition records) instead of full binary diffs.
