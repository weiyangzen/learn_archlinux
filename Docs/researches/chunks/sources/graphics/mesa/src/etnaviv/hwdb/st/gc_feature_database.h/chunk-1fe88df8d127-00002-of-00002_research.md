### CHUNK Notes: `sources/graphics/mesa/src/etnaviv/hwdb/st/gc_feature_database.h` (chunk-1fe88df8d127-00002-of-00002)

**Purpose**
- This chunk is the tail of a large static hardware feature database (`gChipInfo`) plus the lookup routine `gcQueryFeatureDB(...)`.
- It encodes per-chip capability/fix flags and numeric limits used to gate driver behavior for Vivante/GC GPU + VIP/NN blocks.

**Important symbols/configuration**
- `gChipInfo[]` entries include identity keys (`ChipID`, `ChipRevision`, `ProductID`, `EcoID`, `CustomerID`), scalar limits (`gcFEATURE_VALUE_*`), and many boolean switches (`gcFEATURE_BIT_*`).
- The shown full entry `GCNANOULTRA31_VIP2` has mixed 3D and NN/VIP capabilities enabled, with many NN-related perf/bug-fix bits set.
- `formalRelease` is a key selector field controlling lookup preference.
- `gcQueryFeatureDB(...)` matching logic:
  1. Exact match + `formalRelease == true`.
  2. Fallback to non-formal entries with chip-version masked match: `(chipVersion & 0xFFF0)`.

**Dependencies**
- Depends on typedefs/macros and structs defined elsewhere: `gcsFEATURE_DATABASE`, `gctUINT32`, `gctINT`, `gcvNULL`.
- Relies on compile-time static table layout consistency between feature enum ordering and struct fields.

**Integration role**
- Central source of truth for runtime capability/workaround decisions in the etnaviv/Vivante stack.
- Consumers likely query once per detected chip and then branch behavior by `gcFEATURE_BIT_*` / `gcFEATURE_VALUE_*`.

**Risks**
- Order-sensitive first-match behavior: duplicate/near-duplicate entries can silently change selected profile.
- Informal fallback mask (`0xFFF0`) may over-broaden revision matching.
- Very large hand-maintained bit tables are typo-prone; semantic errors are hard to detect (many similarly named FIX flags).
- Capability drift risk if feature enum order changes without regenerating table content.

**Study notes**
- Compare adjacent entries around `GCNANOULTRA31_VIP2`; some bits appear nearly identical with small deltas (e.g., NN border behavior), which likely encode SKU/stepping quirks.
- Trace all call sites of `gcQueryFeatureDB` to see when `gcvNULL` is handled and whether fallback/default behavior is safe.
- Verify how `formalRelease` is authored/generated, since it directly affects profile selection precedence.
