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
