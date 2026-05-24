# Research: sources/graphics/mesa/src/amd/addrlib/src/core/addrlib1.cpp

Source group: `group-020684-03616478c765`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/addrlib/src/core/addrlib1.cpp`
- **Purpose**: Base implementation of `Addr::V1::Lib` (legacy/pre-GFX9 addressing model), providing public API entrypoints, common validation, format expansion/restoration handling, tile-mode optimization, and shared CMASK/HTILE/surface address math.
- **Important symbols/configuration**: `ModeFlags[ADDR_TM_COUNT]`, `ComputeSurfaceInfo`, `OptimizeTileMode`, `DegradeLargeThickTile`, `ComputeHtileInfo`/`ComputeCmaskInfo`, `HwlComputeXmaskAddrFromCoord`/`HwlComputeXmaskCoordFromAddr`, `ComputeMicroTileEquation`, `ComputePixelIndexWithinMicroTile`, `ComputePrtInfo`, and heavy use of `m_configFlags`.
- **Dependencies**: `addrlib1.h` contract, base `Addr::Lib`, `ElemLib` (`GetElemLib()->GetBitsPerPixel/AdjustSurfaceInfo/RestoreSurfaceInfo`), and many HWL virtual hooks (`HwlComputeSurfaceInfo`, `HwlSetupTileCfg`, `HwlComputeMacroModeIndex`, etc.).
- **Integration role**: Acts as the translation layer from stable client-facing `ADDR_*` structs to ASIC-specific HWL implementations; resolves tileIndex→tile config and centralizes common invariants before/after HWL calls.
- **Risks**: 
  - `CombineBankPipeSwizzle` size check compares against FMASK struct sizes, which looks inconsistent with its own input/output types.
  - Many protections are assertion-based; release behavior may continue with reduced diagnostics.
  - Large amount of implicit behavior via flags (`opt4Space`, `pow2Pad`, `tcCompatible`, `qbStereo`) makes regression risk high when changing defaults.
  - Fallback virtuals can return `ADDR_NOTSUPPORTED`, so partial HWL implementations can fail at runtime.
- **Study notes**: Trace `ComputeSurfaceInfo` end-to-end first (input normalization → mip handling → tile cfg/mode selection → HWL compute → output fixups), then study CMASK/HTILE helpers (`ComputeCmaskInfo`, `ComputeHtileInfo`, Xmask addr/coord) as the shared metadata-addressing core.

## FILE: `sources/graphics/mesa/src/amd/addrlib/src/core/addrlib1.h`
- **Purpose**: Declares `Addr::V1::Lib` interface/contract, including legacy tile-mode semantics and required HWL extension points.
- **Important symbols/configuration**: `TileModeFlags`, `SampleSplitSize`, `Block64K`/`PrtTileSize`, `UseTileIndex`, `UseCombinedSwizzle`, static tile-mode predicates (`IsMacroTiled`, `IsPrtTileMode`, etc.), and full set of public `Compute*` API stubs.
- **Dependencies**: Inherits from `addrlib.h` base class/types; assumes HWL subclasses implement many pure virtual functions for architecture-specific equations and layout rules.
- **Integration role**: Defines the boundary between common logic and per-ASIC logic; this header is effectively the V1 ABI contract for all legacy HWL backends.
- **Risks**:
  - Very large virtual surface area; missing a single HWL override can silently drop capability via `ADDR_NOTSUPPORTED`.
  - Behavior depends on shared base state (`m_configFlags`, pipe/bank settings), so init-order/config errors propagate widely.
- **Study notes**: Build a map of pure virtuals vs optional virtuals; that quickly shows what every HWL must implement to make the public API usable.

## FILE: `sources/graphics/mesa/src/amd/addrlib/src/core/addrlib2.cpp`
- **Purpose**: Base implementation of `Addr::V2::Lib` (GFX9+ model), centered on swizzle-mode/block-based addressing, modern surface info flows, metadata (HTILE/CMASK/DCC), and copy helpers.
- **Important symbols/configuration**: `Block256_2d`, `Block1K_3d`, `ComputeSurfaceInfo`, `ComputeSurfaceAddrFromCoord`, `CopyLinearSurface`, `ComputeThinBlockDimension`, `ComputeThickBlockDimension`, `GetMipTailDim`, `ComputeSurface2DMicroBlockOffset`, `ComputeSurface3DMicroBlockOffset`, `GetPipeXorBits`, `FilterInvalidEqSwizzleMode`.
- **Dependencies**: `addrlib2.h` contract, `ElemLib`, common macros/helpers (`Log2`, `Max`, `PowTwoAlign`, bit helpers), and HWL implementations for tiled paths and metadata routines.
- **Integration role**: V2 orchestration layer that normalizes/validates `ADDR2_*` inputs, routes linear vs tiled work, applies shared math for block geometry, and delegates hardware-specific addressing to HWL hooks.
- **Risks**:
  - Several APIs are explicitly not implemented in base (`ComputeCmaskCoordFromAddr`, FMASK addr/coord, tiled coord-from-addr path), so feature completeness depends entirely on subclass coverage.
  - Copy path correctness hinges on region validation (`singleSubres`, pitches, mip/slice bounds); misuse can produce subtle memory corruption.
  - Equation-index filtering can drop modes when component limits are exceeded; callers must tolerate `ADDR_INVALID_EQUATION_INDEX`.
- **Study notes**: Read in three passes: (1) surface info pipeline, (2) linear copy/address paths, (3) block/swizzle math helpers. Then compare which calls are always HWL-only vs shared.

## FILE: `sources/graphics/mesa/src/amd/addrlib/src/core/addrlib2.h`
- **Purpose**: Declares `Addr::V2::Lib` class and swizzle/block model contracts for GFX9+ addressing.
- **Important symbols/configuration**: `SwizzleModeFlags`, `Dim2d/Dim3d`, block size constants (`Size256/4K/64K` and log2 variants), swizzle/resource classification helpers (`IsLinear/IsZOrder/IsThick/IsThin/...`), equation tables (`m_equationTable`, lookup table), and public `ADDR2_*` API surface.
- **Dependencies**: Base `addrlib.h` types and enums; HWL subclasses must provide swizzle semantics and tiled/meta address implementations.
- **Integration role**: Defines V2 capability matrix and all extension hooks; common code depends on this header to query swizzle properties and dispatch to HWL.
- **Risks**:
  - Default virtual implementations return `ADDR_NOTSUPPORTED`/`ADDR_NOTIMPLEMENTED`; incomplete HWL subclassing leads to runtime API holes.
  - Correctness depends on proper initialization of `m_swizzleModeTable`, equation tables, and topology fields (`m_pipesLog2`, `m_seLog2`, etc.).
- **Study notes**: Start from helper predicates (`Is*`) to understand decision branches in `.cpp`; then track which state fields must be initialized before any compute API is safe.

