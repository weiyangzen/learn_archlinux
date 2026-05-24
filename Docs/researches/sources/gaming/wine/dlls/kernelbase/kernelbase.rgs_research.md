# Research: sources/gaming/wine/dlls/kernelbase/kernelbase.rgs

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/kernelbase/kernelbase.rgs`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/kernelbase/kernelbase.rgs/chunk-202dec7115aa-00001-of-00002_research.md` |
| 2 | 262144-362364 | `Docs/researches/chunks/sources/gaming/wine/dlls/kernelbase/kernelbase.rgs/chunk-202dec7115aa-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-202dec7115aa-00001-of-00002`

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

### Chunk 2: `chunk-202dec7115aa-00002-of-00002`

### Chunk Notes: `sources/gaming/wine/dlls/kernelbase/kernelbase.rgs` (bytes 262144-362364)

**Purpose (in this chunk)**
- Defines large registry payloads for Wine’s Windows-compatible environment, mainly:
  - `HKLM\Software\Microsoft\Windows NT\CurrentVersion\Time Zones` entries (tail section, `U...Y` zones shown).
  - `HKLM\Software\Wine\Time Zones\TZ Mapping` mapping IANA TZ IDs (e.g., `Asia/Shanghai`) to Windows TZ names.
  - `HKLM\SYSTEM\CurrentControlSet\Control\Nls` baseline NLS config (code pages, locales, normalization, sorting IDs).

**Important symbols / configuration**
- Time zone key schema repeats:
  - `Display`, `Std`, `Dlt`, `MUI_*`, `TZI`, optional `Dynamic DST`.
  - `Dynamic DST` has per-year binary blobs plus `FirstEntry`/`LastEntry`.
- `TZI`/year blobs are packed binary timezone rules (bias + transition rules), not human-readable.
- `TZ Mapping` is extensive IANA→Windows-name mapping used by Wine compatibility logic.
- NLS section:
  - `Codepage` maps numeric code page IDs to `c_*.nls` files.
  - `Language Groups` and `Locale` tables enable supported locales/sort groups.
  - `Normalization` points to `norm*.nls`.
  - `Sorting\Ids` maps language/script tags to sort GUIDs.

**Dependencies**
- Runtime expects referenced data files/resources to exist:
  - `tzres.dll` string resources (`MUI_*` indirections).
  - `c_*.nls`, `norm*.nls` files for codepage and normalization behavior.
- Consumed by Windows-style APIs in Wine (timezone conversion, locale/collation, codepage operations) that read these registry paths.

**Integration role**
- This chunk is foundational compatibility data, not algorithmic code.
- It bridges Unix/IANA timezone ecosystem to Windows API expectations and provides NLS registry state many apps assume exists.

**Risks**
- **Staleness risk:** timezone law changes can invalidate hardcoded `Dynamic DST` year ranges/rules.
- **Mapping drift risk:** wrong IANA→Windows mapping causes incorrect wall-clock conversions in apps.
- **Opaque binary risk:** `TZI`/DST blobs are hard to review; small byte mistakes create silent time bugs.
- **NLS coverage risk:** missing or mismatched codepage/sort entries can break app text processing or collation assumptions.

**Study notes**
- Verify `TZI` structure decoding and compare against current Windows tz data + IANA updates.
- Audit high-volatility regions (e.g., West Bank, Russia, Yukon) where rules changed frequently.
- Cross-check `TZ Mapping` entries for aliases (`Etc/GMT±N`, legacy zone names) since sign conventions are easy to mis-handle.
- For deeper tracing, follow where Wine reads `...Time Zones`, `...Wine\Time Zones\TZ Mapping`, and `...Control\Nls` during prefix/registry initialization and locale API execution.
