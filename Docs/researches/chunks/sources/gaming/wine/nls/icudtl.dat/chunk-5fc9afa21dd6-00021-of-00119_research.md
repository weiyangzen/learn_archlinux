## CHUNK: `sources/gaming/wine/nls/icudtl.dat` (bytes `5242880-5505024`)

### Purpose
This chunk is binary ICU data, and specifically looks like collation/locale resource content (sorting/comparison behavior), not executable code.

### Important symbols/configuration seen in chunk
- Repeated ICU resource markers/keys:
  - `UCol`, `ResB`, `collations`, `standard`, `search`, `Sequence`, `Version`, `%%CollationBin`, `UCARules`
- Locale registry-like entries:
  - `InstalledLocales`, `AliasLocales`
  - Many locale IDs and aliases (examples visible: `fa_AF`, `qu`, `quc_GT`, `pa_Guru_IN`, `sr_Cyrl_RS`, `zh_Hans_CN`, etc.)
- Tailoring/rule fragments embedded in data:
  - Strings like `[reorder ...]`, `[before 1]`, `[normalization on]`, `[suppressContractions ...]`
- Dependency marker seen:
  - `%%DEPENDENCY`, `depends`, `ucadata.icu`

### Dependencies
- Depends on ICU runtime/resource loaders (the binary format is ICU-specific).
- This data appears to reference/shared-base UCA data (`ucadata.icu`) plus locale-specific tailoring.

### Integration role
- In `wine/nls`, this file likely supplies Unicode collation/normalization tables for locale-sensitive operations (sort/search/compare/case behavior) used by Wine-managed apps.
- This chunk is one internal region of that table set (not standalone).

### Risks
- Any byte-level corruption can silently change locale behavior (wrong sort order, search mismatches, fallback/alias issues).
- ICU version mismatch between runtime and `icudtl.dat` can cause load failures or subtle behavioral drift.
- Binary resource format is hard to review/diff; accidental edits are difficult to validate manually.

### Study notes
- Treat as opaque binary; inspect via ICU tooling (`icupkg`, `icuinfo`) and extraction rather than text editing.
- For research, map offsets to resource bundles, then verify a few locale bundles (`standard` vs `search`) to confirm behavior.
- Validate with locale-specific collation tests (e.g., Arabic/Persian/Quechua aliases visible in this chunk).
