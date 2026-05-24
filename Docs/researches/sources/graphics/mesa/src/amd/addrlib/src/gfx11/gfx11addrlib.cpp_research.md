# Research: sources/graphics/mesa/src/amd/addrlib/src/gfx11/gfx11addrlib.cpp

Source group: `group-020687-cf47bb88de07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/addrlib/src/gfx11/gfx11addrlib.cpp`

**Purpose**
- Implements `Addr::V2::Gfx11Lib`, the GFX11 backend for AddrLib surface layout/addressing.
- Handles tiled/linear surface info, swizzle equation setup, metadata layout (HTILE/DCC), and coordinate-to-address transforms.
- Provides helper logic for preferred/possible swizzle selection and mem<->surface copy via LUT swizzler paths.

**Important symbols / configuration**
- Initialization and identity:
  - `Gfx11HwlInit`, `Gfx11Lib::CreateObj`, ctor/dtor.
  - `HwlInitGlobalParams` parses `GB_ADDR_CONFIG_GFX11` (`NUM_PIPES`, `PIPE_INTERLEAVE_SIZE`, `NUM_PKRS`), computes base indices, sets `m_blockVarSizeLog2=18`.
- Static layout tables:
  - `SwizzleModeTable`, `Block256_3d`, `Block{4K,64K,256K}_Log2_3d`.
- Metadata:
  - `HwlComputeHtileInfo`, `HwlComputeDccInfo`, `HwlComputeHtileAddrFromCoord`, `HwlComputeDccAddrFromCoord`, `HwlSupportComputeDccAddrFromCoord`.
  - `GetMetaBlkSize`, `GetMetaOverlapLog2`, `Get3DMetaOverlapLog2`, `GetMetaElementSizeLog2`, `GetMetaCacheSizeLog2`.
- Equation/swatch mapping:
  - `InitEquationTable`, `ConvertSwizzlePatternToEquation`, `ComputeOffsetFromEquation`, `GetSwizzlePatternInfo`.
- Surface sizing/addressing:
  - `HwlComputeSurfaceInfo{Linear,Tiled}`, `ComputeSurfaceInfo{MicroTiled,MacroTiled}`.
  - `HwlComputeSurfaceAddrFromCoordTiled`, `{Micro,Macro}Tiled` variants.
- Policy/validation:
  - `ValidateNonSwModeParams`, `ValidateSwModeParams`, `HwlComputeSurfaceInfoSanityCheck`.
  - `HwlGetPreferredSurfaceSetting`, `HwlGetPossibleSwizzleModes`, `HwlGetAllowedBlockSet`, `HwlGetAllowedSwSet`.
- Copy paths:
  - `HwlCopyMemToSurface`, `HwlCopySurfaceToMem` (via `LutAddresser`/`UnalignedCopyMemImgFunc`).

**Dependencies**
- Base AddrLib infrastructure (`Lib`, `addrlib2.h`, element-format helpers, utility macros/functions like `PowTwoAlign`, `Log2`, `ShiftCeil`).
- GFX11 register and swizzle pattern data (`gfx11_gb_reg.h`, `gfx11SwizzlePattern` arrays/macros, `GFX11_*_PATINFO`).
- ASIC/family helpers (`amdgpu_asic_addr.h`), swizzler implementation (`addrswizzler.h`).

**Integration role**
- This is the core HWL implementation for GFX11 in Mesa’s AMD AddrLib path; higher layers call generic AddrLib APIs and dispatch here through virtual overrides.
- Exposes equation indices/tables and deterministic layout rules consumed by image allocation, metadata allocation, and CPU-side swizzle copies.

**Risks / caveats**
- Explicit unsupported/not-implemented paths:
  - `HwlComputeHtileCoordFromAddr` not implemented.
  - MSAA copy in `HwlCopyMemToSurface` / `HwlCopySurfaceToMem` returns `ADDR_NOTIMPLEMENTED`.
  - Variable block (256KB worst-case LUT) copy path marked TODO.
- Strong assumption/assertion: pipe interleave expected to be 256B (`ADDR_ASSERT(m_pipeInterleaveBytes == ADDR_PIPEINTERLEAVE_256B)`), with comments indicating limited SW equation support otherwise.
- Several correctness-critical branches rely on dense bit math and pattern tables; table/index mismatch would be high impact.
- `HwlComputePipeBankXor` currently returns zero in all branches (stub-like behavior), so any expected dynamic PB XOR generation is absent here.
- Contains TODO/uncertainty comments (e.g., column bits, restriction checks), signaling potential future behavior adjustments.

**Study notes**
- Read flow in this order: `HwlInitGlobalParams` -> validation (`Validate*`) -> surface info (`ComputeSurfaceInfo*`) -> addr-from-coord (`ComputeSurfaceAddrFromCoord*`) -> metadata (`Htile/Dcc`).
- For debugging mismatches, focus on:
  - swizzle mode masks + `GetSwizzlePatternInfo` selection,
  - equation lookup (`m_equationLookupTable`) and conversion,
  - mip-tail transitions in `ComputeSurfaceInfoMacroTiled`,
  - PB XOR interaction in macro-tiled address generation.

---

## `sources/graphics/mesa/src/amd/addrlib/src/gfx11/gfx11addrlib.h`

**Purpose**
- Declares GFX11-specific AddrLib class contract (`Gfx11Lib`) and the mask/constants defining valid swizzle/block/type capabilities.
- Encodes GFX11 policy surface: allowed swizzle modes by resource type, MSAA/display subsets, and helper traits (thin/thick, RB-aligned).

**Important symbols / configuration**
- Capability/mask constants:
  - Block masks: `Gfx11LinearSwModeMask`, `Gfx11Blk{256B,4KB,64KB,256KB}SwModeMask`.
  - Type masks: `Gfx11{Z,Standard,Display,Render,X,T,Xor}SwModeMask`.
  - Resource masks: `Gfx11Rsrc{1d,2d,3d}SwModeMask`, PRT masks, 3D thin/thick split masks.
  - Display set baseline: `Dcn32SwModeMask`.
- Limits/constants:
  - `Size256K`, `Log2Size256K`, `ColumnBits=2`, `BankBits=4`, `UnalignedDccType=3`.
- Chip flags:
  - `Gfx11ChipSettings` (`isStrix`, `isPhoenix`, `isGfx1170`).
- Main class API:
  - Overrides for all GFX11 HWL paths (surface info, addressing, metadata, swizzle selection, copy helpers).
  - Private helpers for equation/table/meta computations and validation.
- Inline behavior:
  - `HwlIsThin`/`HwlIsThick` derive layout class from resource type + swizzle table flags.
  - `GetEffectiveNumPipes`, `GetBankXorBits`, `IsInMipTail`, `GetSwizzlePatternFromPatternInfo`.

**Dependencies**
- Public AddrLib interfaces/types (`addrlib2.h`, `coord.h`).
- GFX11 swizzle pattern definitions (`gfx11SwizzlePattern.h`).
- Inherits from generic `Lib` and uses shared enums/structs (`ADDR2_*`, `AddrSwizzleMode`, `AddrResourceType`).

**Integration role**
- Defines the GFX11 specialization boundary used by AddrLib factory/init and virtual dispatch.
- Centralizes compile-time swizzle capability matrices that cpp logic filters and narrows at runtime.

**Risks / caveats**
- Mask correctness is foundational; any constant mismatch can invalidate entire swizzle-selection behavior.
- `ColumnBits` comment indicates unresolved hardware detail (“TODO”), so bank/pipe XOR math may need revision.
- Thin/thick classification hinges on swizzle-table flags; future mode additions must keep table + masks consistent.

**Study notes**
- Treat this header as the policy map and the `.cpp` as execution.
- When auditing bugs, first verify the mask family (`Rsrc*`, `*SwModeMask`) and thin/thick split; many downstream checks depend on these booleans.

