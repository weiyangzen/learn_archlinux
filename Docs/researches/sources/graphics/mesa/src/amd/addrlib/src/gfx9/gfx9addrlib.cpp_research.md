# Research: sources/graphics/mesa/src/amd/addrlib/src/gfx9/gfx9addrlib.cpp

Source group: `group-020689-c82b30f2d948`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/addrlib/src/gfx9/gfx9addrlib.cpp`

**Purpose**
- Implements `Addr::V2::Gfx9Lib`, the GFX9 hardware layer for AMD Address Library surface layout and metadata addressing.
- Computes layout/alignment/sizes for color/depth/fmask surfaces plus metadata planes (`HTILE`, `CMASK`, `DCC`).
- Generates and applies address equations for coord↔address mapping, including pipe/bank XOR behavior.

**Important symbols and configuration**
- `Gfx9HwlInit`: entry factory returning `Gfx9Lib::CreateObj`.
- Static tables:
- `SwizzleModeTable`: canonical swizzle capability flags (linear/4KB/64KB/Z/S/D/R/X/T, etc.).
- `MipTailOffset256B`, `Block256_3dS`, `Block256_3dZ`: mip-tail offsets and 3D block dimensions used in layout math.
- Metadata compute entrypoints:
- `HwlComputeHtileInfo`, `HwlComputeCmaskInfo`, `HwlComputeDccInfo`.
- Address conversion entrypoints:
- `HwlCompute*Cmask/Htile/Dcc*AddrFromCoord`, `HwlComputeHtileCoordFromAddr`.
- Equation pipeline:
- `GetDataEquation` → `GetPipeEquation`/`GetRbEquation` → `GenMetaEquation`.
- `GetMetaEquation` caches two recent `MetaEqParams` (`MaxCachedMetaEq = 2`).
- ASIC/init flow:
- `HwlConvertChipFamily` sets fixup flags (`metaBaseAlignFix`, `htileAlignFix`, `applyAliasFix`, `depthPipeXorDisable`, etc.).
- `HwlInitGlobalParams` decodes `GB_ADDR_CONFIG_GFX9` register fields into runtime topology (`m_pipes`, `m_se`, `m_rbPerSe`, interleave size, compressed frag limit), then calls `InitEquationTable`.
- Validation/selection:
- `ValidateNonSwModeParams`, `ValidateSwModeParams`, `HwlGetPreferredSurfaceSetting`, `IsValidDisplaySwizzleMode`.

**Dependencies**
- Local headers: `gfx9addrlib.h`, `gfx9_gb_reg.h`, `amdgpu_asic_addr.h`.
- Base library APIs/types from `Lib`/`addrlib2` and equation primitives (`CoordEq`, `CoordTerm`, `Coordinate`).
- Extensive helper calls assumed from base class/util layer: swizzle classifiers (`IsXor`, `IsThin`, etc.), math (`Log2`, `PowTwoAlign`, `MortonGen*`, `FoldXor*`), equation filtering, and format helpers.

**Integration role**
- This file is the operational core behind public AddrLib v2 compute APIs on GFX9.
- Driver clients pass resource flags/dimensions; this layer chooses legal swizzle/layout, computes padded dimensions and memory footprint, and guarantees metadata/data addressing coherence constraints.
- It also provides explicit equation objects/indexes for clients that need programmable address decoding/encoding.

**Risks and sharp edges**
- Feature limitations are hard-coded: multi-mip HTILE coord conversion is `ADDR_NOTIMPLEMENTED`; linear metadata paths assert as unsupported on GFX9.
- Many correctness paths depend on chip-specific fix flags set in `HwlConvertChipFamily`; wrong family/revision mapping can silently skew alignments/equations.
- Assumes/guards around pipe interleave (`ADDR_ASSERT(m_pipeInterleaveBytes == 256B)` for certain xor helpers) indicate fragile coupling to expected HW configs.
- Heavy reliance on bit-level transforms and implicit invariants (`ADDR_ASSERT_ALWAYS`) means release builds may not fail loudly if invalid combinations slip through.
- Cache size for meta equations is tiny (`2`), so high-variance workloads may regenerate often; correctness is fine, but this is a potential perf sensitivity.

**Study notes**
- Read in this order: `HwlConvertChipFamily`/`HwlInitGlobalParams` → validation functions → `HwlGetPreferredSurfaceSetting` → `HwlComputeSurfaceInfo{Linear,Tiled}`.
- Then follow equation path: `GetDataEquation`, `GetPipeEquation`, `GetRbEquation`, `GenMetaEquation`.
- For metadata understanding, compare `HwlCompute*Info` outputs with corresponding `*AddrFromCoord` usage of `MetaEqParams`.
- Watch special-case logic around `applyAliasFix`, `htileAlignFix`, and `metaBaseAlignFix`; these alter both sizes and alignment guarantees.

---

## FILE: `sources/graphics/mesa/src/amd/addrlib/src/gfx9/gfx9addrlib.h`

**Purpose**
- Declares the GFX9 AddrLib specialization (`Gfx9Lib`) and the mask/config constants that drive swizzle legality and selection.
- Encodes hardware/driver policy knobs and exposes virtual overrides consumed by the generic AddrLib framework.

**Important symbols and configuration**
- `Gfx9ChipSettings`: packed flags for ASIC family/display IP and behavior fixes (`metaBaseAlignFix`, `depthPipeXorDisable`, `htileAlignFix`, `applyAliasFix`, `htileCacheRbConflict`).
- Swizzle-mask constants:
- Global groups (`Gfx9LinearSwModeMask`, `Gfx9Blk4KBSwModeMask`, `Gfx9XorSwModeMask`, etc.).
- Resource-specific and PRT-specific filters (`Gfx9Rsrc*SwModeMask`, `Gfx9Rsrc*PrtSwModeMask`).
- Display-engine constraints (`Dce12*`, `Dcn1*`, `Dcn2*` masks).
- `MetaEqParams`: full key for metadata equation generation/caching.
- `Gfx9Lib` API surface:
- Overrides for all core compute paths (surface info, metadata info, equation generation, addr↔coord, preferred swizzle, sanity checks, pipe/bank xor).
- Helpers for block/swizzle filtering (`GetAllowedBlockSet`, `GetAllowedSwSet`) and mip-tail/major-mode decisions.
- Static limits/tables declarations (`Block256_3dS/Z`, `MipTailOffset256B`, `SwizzleModeTable`, `MaxCachedMetaEq`).

**Dependencies**
- Includes `addrlib2.h` and `coord.h`; relies on base `Lib` virtual interface and common AddrLib types/enums/flags.
- Implementation expects additional constants/tables from shared AddrLib code (e.g., `Block256_2d`, block type enums, equation structs).

**Integration role**
- Serves as the contract between generic AddrLib entrypoints and GFX9-specific behavior.
- Defines the policy boundaries for which swizzle/resource/format combinations are considered valid and which equations/alignments get produced.

**Risks and sharp edges**
- Large bitmask matrix is easy to mis-edit; one mask change can affect preferred mode selection, validation, and display compatibility.
- Packed bitfield settings are compact but brittle for portability/maintenance if extended.
- Small meta-equation cache (`MaxCachedMetaEq = 2`) is intentionally minimal; any future scaling assumptions should be reviewed.

**Study notes**
- Start with constants/masks to understand legal swizzle space before reading `.cpp` decision trees.
- Map each virtual method in the class to its implementation to see how policy declarations become concrete layout math.
- `MetaEqParams` and `GetMetaEquation` linkage is central to metadata addressing behavior.

