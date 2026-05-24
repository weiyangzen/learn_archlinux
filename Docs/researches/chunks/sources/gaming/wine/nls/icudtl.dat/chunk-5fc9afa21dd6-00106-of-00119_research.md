### CHUNK Research Notes — `sources/gaming/wine/nls/icudtl.dat` (bytes `27,525,120–27,787,264`)

**Purpose**
- This chunk is binary ICU data (not source code), containing internationalization resources: locale strings, date/time formats, timezone mappings, and legacy codepage conversion tables.

**Important symbols / configuration visible in chunk**
- `ResB` blocks: ICU resource-bundle sections.
- `cnvt` blocks: character-set converter data, including entries like:
  - `windows-874-2000`
  - `windows-936-2000`
  - `windows-949-2000`
  - `windows-950-2000`
  - `ibm-1386_P100-2001`, `ibm-1363_P11B-1998`, `ibm-1373_P100-2002`
- `mapTimezones` resource:
  - Windows timezone IDs (e.g., `AUS Central Standard Time`, `India Standard Time`, `Turkey Standard Time`)
  - Country codes and mappings to IANA zones (e.g., `Etc/UTC`, `Asia/Tokyo`, `Europe/Paris`, `America/New_York`)
- Locale/script tags and bundle names appear (e.g., `zh_Hans_CN`, `zh_Hant_TW`, `zh_Hant_MO`, `zh_Hans_SG`).
- Large sets of localized calendar/month/day/date pattern strings in multiple languages/scripts.

**Dependencies**
- Consumed by ICU runtime data loader (resource bundle + converter subsystems).
- Depends on CLDR/Unicode-derived data schema used by the ICU version bundled with this repository.

**Integration role**
- Provides runtime NLS/i18n behavior for Wine-side components needing Unicode conversion, locale formatting, and timezone name/ID resolution.
- No callable symbols here; this is pure data backing higher-level ICU APIs.

**Risks**
- Binary corruption can cause widespread runtime failures (bad formatting, bad conversions, timezone mis-mapping, crashes in consumers).
- Stale embedded data can produce incorrect timezone/daylight behavior or outdated locale text.
- Hard to review/audit in diffs due to opaque binary layout.

**Study notes**
- Treat as generated/vendor artifact; avoid manual editing.
- If behavior is wrong, prefer regenerating/replacing from matching ICU release rather than patching bytes.
- For analysis, extract with ICU tools (`icupkg`, `dump`-style utilities) to inspect specific bundles (`mapTimezones`, `cnvt`, locale resources).
