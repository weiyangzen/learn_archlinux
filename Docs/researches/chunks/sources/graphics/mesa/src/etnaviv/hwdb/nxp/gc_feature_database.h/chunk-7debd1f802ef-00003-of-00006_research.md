## `sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h` (CHUNK `chunk-7debd1f802ef-00003-of-00006`)

### Purpose
This chunk is part of a large static hardware-capability table: per-chip records map Vivante/NXP GPU IDs/revisions to numeric limits (`gcFEATURE_VALUE_*`) and boolean feature/fix flags (`gcFEATURE_BIT_REG_*`, `gcFEATURE_BIT_*`). It is data-only, used for runtime capability selection.

### Important symbols/configuration seen
- Record identity fields: `ChipID`, `ChipRevision`, `ProductID`, `EcoID`, `PatchVersion`, `FormalRelease`.
- Capacity/architecture values: `ThreadCount`, `NumShaderCores`, `InstructionCount`, `VaryingCount`, cache/local storage sizes, etc.
- Massive feature bitmap sets:
  - Legacy register-level flags: `gcFEATURE_BIT_REG_*` (3D/2D pipeline features, MMU, shader/compiler-era capabilities, bugfix groups).
  - Newer generic flags: `gcFEATURE_BIT_*` (fine-grained fixes/features such as `*_FIX`, fencing, shader behavior, tiling, robustness/security, NN/VIP capabilities).
- Entries visible include:
  - `gc2000_ffff5450`
  - `gc7000L_5514`
  - `gc7000XSVX_6008`
  - `gc7000XSVX_6009` (appears at least twice, including variant with `EcoID = 1`).

### Dependencies
- Strong positional dependency on the struct layout and enum ordering of all `gcFEATURE_VALUE_*` / `gcFEATURE_BIT_*` fields defined elsewhere in the same hwdb subsystem.
- Consumer code in etnaviv must interpret these bits consistently; any enum reorder breaks all entries silently.

### Integration role
This database drives feature gating and workarounds for command stream generation, shader/compiler paths, memory behavior (MMU/fence/cache), and bugfix activation by exact chip revision. It is likely consulted very early during GPU identification.

### Risks
- High maintenance risk: very long positional initializers are error-prone.
- Duplicate-near-duplicate records (e.g., `6009` variants) can drift unintentionally.
- Many NN/VIP fields are zero for these entries; if consumer code assumes nonzero defaults, behavior can regress.
- Bit flips for bugfix flags can cause subtle rendering/correctness issues that are hard to bisect.

### Study notes
- Compare `gc7000XSVX_6008` vs `6009` to isolate revision-introduced fixes/features.
- Track which flags differ between `gc2000` and `gc7000*` to understand generation jumps (MMU/fencing/perf counters/shader features).
- Build a diff script for this header to detect accidental table regressions (especially around repeated SKUs).
