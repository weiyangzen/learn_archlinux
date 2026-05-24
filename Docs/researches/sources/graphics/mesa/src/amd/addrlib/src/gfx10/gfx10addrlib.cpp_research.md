# Research: sources/graphics/mesa/src/amd/addrlib/src/gfx10/gfx10addrlib.cpp

Source group: `group-020686-0faee024561a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/amd/addrlib/src/gfx10/gfx10addrlib.cpp`

- **Purpose:** Core GFX10 AddrLib implementation. It computes surface layouts, swizzle addressing, metadata (HTILE/CMASK/DCC), swizzle-mode selection, and CPU-side tiled copy paths.
- **Important symbols/configuration:**
  - `Gfx10HwlInit` creates `V2::Gfx10Lib`.
  - Static tables: `SwizzleModeTable`, `Block256_3d`, `Block64K_Log2_3d`, `Block4K_Log2_3d`.
  - Hardware init: `HwlInitGlobalParams` decodes `GB_ADDR_CONFIG_GFX10` (`NUM_PIPES`, `PIPE_INTERLEAVE_SIZE`, `MAX_COMPRESSED_FRAGS`), sets base indices for pattern lookup, enables VAR sizing when RB+ is present.
  - Chip tuning: `HwlConvertChipFamily` toggles settings (`supportRbPlus`, `isDcn20`, `dsMipmapHtileFix`, `dccUnsup3DSwDis`) by ASIC family/revision.
  - Metadata math: `GetMetaBlkSize`, overlap helpers, `HwlComputeHtileInfo`, `HwlComputeCmaskInfo`, `HwlComputeDccInfo`.
  - Addressing: `ConvertSwizzlePatternToEquation`, `InitEquationTable`, `HwlGetEquationIndex`, `ComputeOffsetFromEquation`, coord→addr for surface/htile/cmask/dcc.
  - Surface layout: `HwlComputeSurfaceInfoLinear`, `ComputeSurfaceInfoMicroTiled`, `ComputeSurfaceInfoMacroTiled`, mip-tail packing logic.
  - Swizzle choice: `Validate*Params`, `HwlGetPreferredSurfaceSetting`, `HwlGetPossibleSwizzleModes`.
  - Copy engine: `HwlCopyMemToSurface` / `HwlCopySurfaceToMem` through `LutAddresser`.
- **Dependencies:**
  - Internal AddrLib framework (`Lib`, helpers like `IsThin`, `PowTwoAlign`, `FilterInvalidEqSwizzleMode`).
  - Swizzle/pattern data and patidx tables from `gfx10SwizzlePattern.h` and `gfx10_gb_reg.h`.
  - ASIC revision macros from `amdgpu_asic_addr.h`.
  - `addrswizzler.h` (`LutAddresser`) for optimized region copies.
- **Integration role:** This is the GFX10 hardware backend used by generic AddrLib entry points; it bridges API-facing surface requests to hardware-specific layout/equation/metadata rules.
- **Risks / caveats:**
  - Several paths are intentionally unsupported or stubbed (`HwlComputeHtileCoordFromAddr`, MSAA/VAR copy TODOs, limited DCC addr-from-coord support).
  - Strong dependence on table/index arithmetic (`m_*BaseIndex`, patidx arrays); off-by-one mistakes would silently corrupt addressing.
  - Hard assert that SW AddrLib assumes `PIPE_INTERLEAVE_SIZE == 256B`.
  - Large duplicated filtering logic between preferred/possible swizzle selection can drift.
- **Study notes:**
  - Trace flow in this order: `HwlInitGlobalParams` → `InitEquationTable` → `ComputeSurfaceInfo*` → `*AddrFromCoord`.
  - When debugging mismatches, compare `GetSwizzlePatternInfo` selection + computed equation index + pipe/bank xor composition.
  - Mip-tail behavior (especially 3D + `dsMipmapHtileFix`) is a high-value area for targeted tests.

### FILE: `sources/graphics/mesa/src/amd/addrlib/src/gfx10/gfx10addrlib.h`

- **Purpose:** Declares the GFX10-specific `Gfx10Lib` class, chip settings, swizzle/block/type masks, and helper contracts used by the `.cpp` implementation.
- **Important symbols/configuration:**
  - `Gfx10ChipSettings` bitfields (`isDcn20`, `supportRbPlus`, `dsMipmapHtileFix`, `dccUnsup3DSwDis`).
  - `Gfx10DataType` enum (`Color`, `DepthStencil`, `Fmask`).
  - Comprehensive mode masks (`Gfx10*SwModeMask`, resource-specific masks, DCN2.0/DCN2.1 display masks, XOR/MSAA masks).
  - `Gfx10Lib` overrides all major `Lib` hooks for surface info, metadata, addr/coord conversion, pipe-bank XOR, swizzle selection, and copy.
  - Private helpers for pattern→equation conversion, metadata block sizing, mip-tail checks, and validation.
- **Dependencies:**
  - Base interfaces/types from `addrlib2.h`, `coord.h`.
  - Swizzle pattern descriptors from `gfx10SwizzlePattern.h`.
- **Integration role:** Defines the ABI/override surface for GFX10 within AddrLib V2; all generic callers rely on these virtual hooks through `Lib`.
- **Risks / caveats:**
  - Mask constants are tightly coupled to `AddrSwizzleMode` enum values; enum changes require synchronized updates.
  - Inline classification (`HwlIsThin/HwlIsThick`, `IsRbAligned`) encodes subtle policy that affects many downstream paths.
  - Static assumptions (`ColumnBits`, `BankBits`, `UnalignedDccType`) are architectural constants that can become stale for future ASIC variants.
- **Study notes:**
  - Treat this header as the policy map: swizzle/resource legality is mostly encoded here and consumed by `.cpp`.
  - For changes, verify both virtual override declarations and associated mask definitions stay consistent.

