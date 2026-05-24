## `sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h` (chunk 1/6)

### Purpose
Auto-generated hardware feature database header for Vivante/NXP GPUs (etnaviv path). It defines a canonical per-chip capability record and a large static table of chip entries (`gChipInfo`) used to map `(chipID, chipVersion, productID, ...)` to feature/capability flags.

### Important symbols and configuration
- `gcsFEATURE_DATABASE`
  - Identity fields: `chipID`, `chipVersion`, `productID`, `ecoID`, `customerID`, `patchVersion`, `productName`, `formalRelease`.
  - Numeric capability fields: shader/thread/cache/memory/pipe limits (e.g., `ThreadCount`, `NumShaderCores`, `NumPixelPipes`, address bits, etc.).
  - Large bitfield block (`gctUINT32 ...:1`) for hundreds of feature toggles and fix/workaround flags:
    - Legacy `REG_*` capability bits.
    - Later generic bits like `SECURITY`, `ROBUSTNESS`, `DEC400`, `MULTI_CLUSTER`, many `*_FIX` flags, NN/TP/VIP/EVIS capability flags.
- `#define FEATURE_BIT_START 119`
- `#define FEATURE_BIT_END 899`
  - Suggests feature-bit index range expected by consumers.
- `static gcsFEATURE_DATABASE gChipInfo[]`
  - In this chunk, entries start with `gc320_5007`, `gc320_5303`, `gc320_5341`, `gc355_v121_rc5`, `gc400_4645`, etc.
  - Initializers are positional and must match struct field order exactly.

### Dependencies
- Uses `gctUINT32` type and C bitfields; these are defined elsewhere (not in this chunk).
- No local includes shown in this section; header relies on prior type definitions from surrounding driver codebase.

### Integration role
This file is effectively the hardware capability truth table for etnaviv’s Vivante/NXP backend. Runtime or init code can select a matching `gChipInfo` entry and gate behavior/features/workarounds based on these flags and numeric limits.

### Risks and maintenance concerns
- **Generated + positional initializer risk**: any struct-order change can silently corrupt all entries.
- **Bitfield portability risk**: C bitfield layout can vary by compiler/ABI; correctness assumes controlled build targets.
- **Staleness risk**: hardware errata/fixes encoded here must stay synchronized with kernel/firmware expectations.
- **Sparse semantics**: many flags are cryptic (`*_FIX`, `*_PHASE*`, typo-like names), increasing misuse risk.
- **Chunk limitation**: this is only part of the file; full chip coverage and any helper macros/functions are not visible here.

### Study notes
- This chunk shows mostly older-class GPU entries where many NN/VIP flags are zero; feature growth appears in later generations.
- Comparing nearby entries (`gc320_5007` vs `gc320_5303/5341`) highlights per-revision toggles (e.g., MMU/HierarchicalZ/MultiSourceBlt differences), reinforcing that revision-level gating is essential.
- License block is dual MIT/GPL with explicit “choose one” guidance; keep that intact when copying/regenerating.
