### `sources/gaming/wine/dlls/kernelbase/kernelbase.rgs` (chunk 1/2)

- **Purpose**
  - Registry script (`.rgs`) that seeds `HKLM\Software\Microsoft\Windows NT\CurrentVersion\Time Zones` with Windows-compatible timezone definitions for Wine’s `kernelbase` layer.
  - This chunk covers many zones (`Afghanistan Standard Time` through part of `Turks And Caicos Standard Time`).

- **Important symbols/config**
  - Per-zone keys contain:
    - `Display`, `Std`, `Dlt` (human-readable names)
    - `MUI_Display`, `MUI_Std`, `MUI_Dlt` (resource references like `@tzres.dll,-NNN`)
    - `TZI` (binary timezone rule blob: base bias + DST transition rules)
  - Optional `Dynamic DST` subkey contains per-year blobs (`"2000"`, `"2001"`, …) plus `FirstEntry`/`LastEntry` bounds.
  - Structural pattern is highly regular and data-driven; no executable logic in this file.

- **Dependencies**
  - Depends on Wine’s registry initialization/import pipeline for `.rgs`.
  - Depends on Windows timezone registry schema expectations (`Time Zones` + `Dynamic DST` layout and `TZI` blob format).
  - Depends on `tzres.dll` message-resource IDs for localized display name resolution.

- **Integration role**
  - Acts as canonical timezone metadata backing for Win32-compatible time APIs and any app reading Windows timezone registry keys.
  - Enables historical/legal DST behavior via year-specific rules, not just fixed offsets.

- **Risks**
  - **Staleness risk:** timezone law changes frequently; static year tables can become outdated.
  - **Data integrity risk:** binary `TZI` blobs are hard to review manually; one byte error can cause silent clock/DST drift.
  - **Localization/resource risk:** bad `MUI_*` IDs can show wrong names while offsets still work.
  - **Maintenance burden:** very large duplicated data surface, easy for updates to be incomplete/inconsistent across related zones.
  - Chunk is truncated mid-zone (`Turks And Caicos`), so full-file validation requires chunk 2.

- **Study notes**
  - Notable that many zones include long historical windows (often starting at 2000; some extend to 2030 in this chunk).
  - Mix of static-only zones (no `Dynamic DST`) and dynamic zones with legislative transitions (e.g., Mexico, Morocco, Russia-family zones).
  - Good follow-up is cross-checking how `kernelbase` timezone APIs consume `Dynamic DST` precedence versus top-level `TZI`.
