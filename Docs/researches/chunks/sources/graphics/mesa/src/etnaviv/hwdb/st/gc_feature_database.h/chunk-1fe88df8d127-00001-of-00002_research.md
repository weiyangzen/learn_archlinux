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
