### Chunk Notes: `sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h` (chunk-7debd1f802ef-00002-of-00006)

**Purpose**
- This chunk is a large, static hardware capability table: per-chip records with scalar `gcFEATURE_VALUE_*` fields and many boolean `gcFEATURE_BIT_*` / `gcFEATURE_BIT_REG_*` flags.
- It encodes GPU SKU/revision behavior for runtime capability gating (3D/2D paths, formats, bug fixes, optional blocks).

**Important symbols/configuration seen**
- Identity keys per record: `ChipID`, `ChipRevision`, `ProductID`, `EcoID`, `CustomerID`, `PatchVersion`, `FormalRelease`.
- Capacity/config values: `gcFEATURE_VALUE_ThreadCount`, `NumShaderCores`, `InstructionCount`, `NumberOfConstants`, `NumPixelPipes`, `Streams`, `VaryingCount`, etc.
- Feature families:
  - Core register capabilities: `gcFEATURE_BIT_REG_*` (e.g., `Pipe3D`, `Pipe2D`, `MMU`, `MSAA`, `Texture8K`, `Halti*`).
  - Extended/fix flags: many `*_FIX` bits (shader, USC, cacheline, tensor/NN, TP, burst collector, etc.).
  - NN/VIP/TP feature bands: extensive `gcFEATURE_BIT_NN_*`, `gcFEATURE_BIT_TP_*`, `gcFEATURE_BIT_VIP_*` (mostly `0x0` in this chunk’s entries).

**Notable entries in this chunk**
- `gc520l_5341_rc1b` and `gc520l_5341_rc1i`:
  - Mostly 2D-oriented (`REG_Pipe2D=1`, `REG_Pipe3D=0`), many classic Vivante 2D/legacy bits enabled.
  - `rc1i` differs by customer/patch IDs and toggles some fix/enhancement flags (example: some DE/fast-clear/fix bits change).
- `gc7000nanoultra_4_6_5_rc3a` and `rc3e`:
  - 3D path enabled (`REG_Pipe3D=1`, `REG_Pipe2D=0`) with modern baseline bits and many optional/future flags disabled.
  - Variant-level bit differences exist despite same ChipID/Revision/ProductID family.
- `gc880_5106` and start of `gc2000_5108`:
  - Older 3D-class records with higher stream/varying/thread/core counts than gc520l; `gc2000` shows larger shader/pixel resources.

**Dependencies / integration role**
- This table depends on a strict, shared ordering of `gcFEATURE_VALUE_*` and `gcFEATURE_BIT_*` definitions (defined elsewhere in this header/source set).
- Integration is index-driven: driver/hwdb selection logic matches chip identity, then consumes these values/flags to enable code paths and apply hardware workarounds.

**Risks**
- High risk of silent misconfiguration if field order changes or a row is edited with wrong positional alignment.
- Variant rows are highly repetitive; copy/paste drift across near-identical SKUs is likely.
- Large number of always-zero NN/TP/VIP flags in these records can hide meaningful future toggles if reviews are shallow.

**Study notes**
- Track diffs by `{ChipID, ChipRevision, ProductID, CustomerID, PatchVersion}` as a composite key.
- For auditing, focus on nonzero `*_FIX` and pipeline-selection bits first; they are most likely to affect correctness/perf.
- Verify whether this file is generated from an upstream DB; if generated, edits should target the generator/source schema rather than manual row editing.
