# Research: sources/graphics/mesa/src/etnaviv/hwdb/st/gc_feature_database.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/etnaviv/hwdb/st/gc_feature_database.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/etnaviv/hwdb/st/gc_feature_database.h/chunk-1fe88df8d127-00001-of-00002_research.md` |
| 2 | 262144-343344 | `Docs/researches/chunks/sources/graphics/mesa/src/etnaviv/hwdb/st/gc_feature_database.h/chunk-1fe88df8d127-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1fe88df8d127-00001-of-00002`

## CHUNK Notes — `sources/graphics/mesa/src/etnaviv/hwdb/st/gc_feature_database.h` (bytes 0–262144)

### Purpose
- Auto-generated hardware capability database header (timestamp in file: `2024-12-23`).
- Defines a single, very large per-chip record type and initializes a static table of chip capability profiles.
- Intended to let driver/runtime logic select behavior from chip ID/revision/product metadata plus feature bits.

### Important symbols/configuration
- `gcsFEATURE_DATABASE`:
  - Identity fields: `chipID`, `chipVersion`, `productID`, `ecoID`, `customerID`, `patchVersion`, `productName`, `formalRelease`.
  - Numeric capability fields (thread counts, caches, shader/core counts, NN/VIP limits, SRAM/bus widths, etc.).
  - Large feature-bit block stored as C bitfields (`gctUINT32 ... :1`) covering graphics, 2D/VG, memory/MMU, security/robustness, and many NN/VIP features/fixes.
- `FEATURE_BIT_START 123`, `FEATURE_BIT_END 936`:
  - Marks the contiguous feature-bit region in the struct (likely for indexed access/serialization logic elsewhere).
- `static gcsFEATURE_DATABASE gChipInfo[]`:
  - Main lookup table.
  - In this chunk, entries include `gc7000nano_0x4652`, `gc600L_0x465x`, `GC8000NANOULTRA31_vip1`, `GCNANOULTRA31_VIP2` variants.

### Dependencies
- Relies on external typedefs like `gctUINT32` (not defined in this chunk).
- Pure data header; no functions in this section.
- Must stay synchronized with any enum/indexing logic that maps symbolic feature names to offsets.

### Integration role
- Acts as a canonical source of per-SKU feature gating data for etnaviv/Vivante paths.
- Likely consumed during chip probe/init to enable/disable code paths and apply hardware workaround flags.
- Bridges old graphics-centric features and newer VIP/NN accelerator capability matrices in one schema.

### Risks
- C bitfield layout and packing can be compiler/ABI-sensitive if code assumes raw memory layout.
- Extremely large generated table is high-risk for silent drift if generator/versioning is mismatched with consumers.
- Many similarly named fix flags and occasional spelling inconsistencies increase mapping/maintenance error risk.
- Duplicate product names with differing IDs/revisions require strict matching order/keys to avoid wrong profile selection.
- Chunk is partial (cut mid-entry), so completeness and terminal declarations cannot be validated from this view alone.

### Study notes
- Trace where `gChipInfo` is searched (matching key: likely `chipID/chipVersion/productID/...`) and confirm precedence.
- Verify how `FEATURE_BIT_START/END` are used; check for assumptions about struct packing.
- Identify generated-source pipeline for this file to understand update safety and reproducibility.
- Audit consumers for fallback behavior when unknown chip IDs or missing flags are encountered.

### Chunk 2: `chunk-1fe88df8d127-00002-of-00002`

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
