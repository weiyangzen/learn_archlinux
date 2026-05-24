## Chunk Notes: `sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h` (chunk-7debd1f802ef-00004-of-00006)

- **Purpose**
  - This chunk is part of a large static hardware capability table: one struct initializer per GPU variant/revision.
  - It maps `(ChipID, ChipRevision, ProductID, EcoID, CustomerID)` to numeric limits (`gcFEATURE_VALUE_*`) and boolean capability/workaround bits (`gcFEATURE_BIT_REG_*`, `gcFEATURE_BIT_*`).

- **Important symbols/configuration**
  - Identity keys: `ChipID`, `ChipRevision`, `ProductID`, `EcoID`, `CustomerID`, `ProductName`.
  - Capacity fields: `gcFEATURE_VALUE_NumShaderCores`, `ThreadCount`, `LocalStorageSize`, `L1CacheSize`, `Streams`, `VIRTUAL_ADDRESS_BITS`, etc.
  - Capability fields:
    - Legacy/register-style flags: `gcFEATURE_BIT_REG_*` (MMU, Halti levels, compression, shader/PE/FE enhancements, etc.).
    - Extended/fix flags: `gcFEATURE_BIT_*` (security/robustness, MSAA/texture behavior, and many errata/workarounds).
  - The table in this chunk covers entries including `gc7000UL_6200`, `GCNANOULTRA31` (multiple ECOs), `gc7000ULN_v122`, and beginning of `gc7000ULN_v123`.

- **Observed integration-relevant patterns**
  - `gc7000UL_6200`: 2 shader cores, larger local/L1 (`0x10`), many 3D features enabled, many newer/NN/VIP fields disabled (`0x0`).
  - `GCNANOULTRA31` variants: 1 shader core, smaller local/L1 (`0x8`), but several newer shader/texture/workaround flags enabled compared with `gc7000UL_6200`.
  - ECO-dependent deltas exist for same product ID/name (notably EVIS-related flags and some fix bits), so matching by full identity tuple matters.
  - `gc7000ULN_v122` vs `v123` are very similar but not identical (e.g., specific fix/fast-clear-related flags differ).

- **Dependencies**
  - Positional dependency is critical: each numeric literal relies on fixed feature-field ordering defined by the surrounding struct/enum declarations in this header or companion headers.
  - Downstream driver capability logic depends on these flags being exact for feature exposure and workaround activation.

- **Risks**
  - High risk of silent misconfiguration from copy/paste drift across near-duplicate entries.
  - Negative/absence-style flags (for example names containing `NO_...`) are easy to misread; `1` can mean “feature absent/disabled.”
  - Wrong bit values can cause incorrect feature enablement, rendering bugs, or GPU hangs.
  - Chunk ends mid-entry (`gc7000ULN_v123`), so this view is incomplete for final flag state verification.

- **Study notes**
  - Treat this as declarative HWDB data, not algorithmic logic.
  - For auditing, diff entries by identity tuple and focus on non-zero deltas in `gcFEATURE_BIT_*`.
  - Build a small parser/script for structured comparison rather than manual scanning; manual review is error-prone at this scale.
