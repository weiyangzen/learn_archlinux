# Research: sources/graphics/mesa/src/amd/addrlib/src/r800/siaddrlib.cpp

Source group: `group-020691-98c9231bf57a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/amd/addrlib/src/r800/siaddrlib.cpp`

**Purpose**
- Implements `Addr::V1::SiLib`, the Southern Islands (SI) hardware-layer address library for AMD R800-era tiling/layout logic.
- Provides concrete algorithms for tile setup, bank/pipe swizzles, equation generation, metadata (CMASK/HTILE) addressing, alignment, and surface mode selection.

**Important symbols and configuration**
- Entry point: `Addr::SiHwlInit()` returns `V1::SiLib::CreateObj`.
- Core SI policy tables:
  - `SiLib::m_EquationSupport[32][5]`: per tile-index/per-bytes-per-element support mask for swizzle equations.
  - `m_tileTable`, `m_equationTable`, `m_equationLookupTable`, `m_blockWidth/Height/Slices`.
- Pipe/bank logic:
  - `HwlGetPipes`, `GetPipePerSurf`, `ComputePipeEquation`, `ComputeBankEquation`, `ComputePipeFromCoord`.
  - Special-case bit rotation for `m_settings.isVegaM` on 16-pipe configs.
- Metadata mapping:
  - `HwlComputeXmaskAddrFromCoord` and `HwlComputeXmaskCoordFromAddr` implement CMASK/HTILE forward/reverse mappings with pipe interleave handling.
- Tile mode/index lifecycle:
  - `HwlSetupTileInfo`, `HwlPostCheckTileIndex`, `HwlSetupTileCfg`, `HwlGetTileIndex`, `ReadGbTileMode`, `InitTileSettingTable`.
- Global init/config decode:
  - `DecodeGbRegs` parses `GB_ADDR_CONFIG` fields and bank/rank counts.
  - `HwlInitGlobalParams` sets pipes by SI ASIC variant and initializes tile/equation tables.
- Equation generation:
  - `InitEquationTable` deduplicates by `ADDR_EQUATION_KEY`, fills lookup table, and adds SI-specific uncompressed-depth entries (`m_uncompressDepthEqIndex`).

**Dependencies**
- Depends on `siaddrlib.h`, `si_gb_reg.h`, `amdgpu_asic_addr.h`.
- Heavy reliance on base-class utilities/macros from `EgBasedLib`/`Lib` (`IsMacroTiled`, `Thickness`, `ComputeMacroTileEquation`, `ComputeCmaskInfo`, `ComputeHtileInfo`, `ADDR_ASSERT`, etc.).
- Uses ASIC revision macros (e.g., `ASICREV_IS_TAHITI_P`) to set chip flags.

**Integration role**
- This is the SI concrete backend under the generic AddrLib interface; higher layers call virtual HWL hooks and receive SI-specific layout/alignment/equation behavior.
- Bridges hardware register programming model (`GB_TILE_MODE`, `GB_ADDR_CONFIG`) to software-visible tile/surface descriptors.

**Risks / fragility points**
- Large switch-heavy bit-manipulation code (`pipeConfig`, banks, macro aspect) is error-prone; small mistakes can silently corrupt addressing.
- Many behavior gates depend on exact flags (`prt`, `depth`, `compressZ`, `pow2Pad`, `needEquation`) and chip-family checks; regressions can be subtle.
- Multiple SI-specific quirks/workarounds (e.g., bankWidth==1 exceptions, linear metadata padding, depth/stencil pitch handling) increase maintenance burden.
- Assertions guard invalid cases, but release behavior may still return fallback paths (`ADDR_NOTSUPPORTED`/invalid equation index) that callers must handle correctly.

**Study notes**
- Read in this order for comprehension: `HwlInitGlobalParams` -> `InitTileSettingTable` -> `HwlSetupTileInfo` -> `HwlComputeSurfaceInfo` -> `InitEquationTable`.
- For metadata debugging, pair `HwlComputeXmaskAddrFromCoord` with `HwlComputeXmaskCoordFromAddr` and track units carefully (pixels vs tiles vs bits/bytes).
- For swizzle/equation issues, focus on `ComputePipeEquation`, `ComputeBankEquation`, and SI gating via `IsEquationSupported` + `m_EquationSupport`.

---

### FILE: `sources/graphics/mesa/src/amd/addrlib/src/r800/siaddrlib.h`

**Purpose**
- Declares `Addr::V1::SiLib`, the SI-specific subclass of `EgBasedLib`, including all overridden hardware-layer hooks and SI-private helpers/state.

**Important symbols and configuration**
- Data structures:
  - `TileConfig { mode, type, info }`.
  - `SiChipSettings` bitfields for SI/CI/VI-family feature flags (including `isVegaM`).
- Key constants/state:
  - `TileTableSize = 32`, `MaxNumElementBytes = 5`, `EquationTableSize = 80`.
  - `SiPrtTileIndexMask` encodes PRT-relevant tile table entries.
  - Tables: `m_tileTable`, `m_equationTable`, `m_equationLookupTable`, block dimensions, `m_uncompressDepthEqIndex`, `m_settings`.
- Public creation:
  - `CreateObj()` allocates and placement-news `SiLib`.
- Virtual overrides span surface info, tile index/cfg mapping, metadata address transforms, pitch/size alignment, tile mode selection/override, fmask handling, equation table exposure.

**Dependencies**
- Includes `addrlib1.h` and `egbaddrlib.h`.
- Type contracts come from shared AddrLib structs/enums (`ADDR_TILEINFO`, `ADDR_COMPUTE_SURFACE_INFO_*`, `AddrTileMode`, `AddrPipeCfg`, etc.).

**Integration role**
- Defines the SI contract boundary between generic AddrLib callers and SI implementation in `siaddrlib.cpp`.
- Establishes which behaviors are SI-customized vs inherited defaults in `EgBasedLib`.

**Risks / fragility points**
- Correctness depends on synchronized assumptions between declared constants (table sizes/index masks) and `.cpp` indexing logic.
- Extensive virtual override surface means interface drift in base classes can break SI behavior if not audited.
- `SiChipSettings` spans multiple generations; mixed flags can create accidental coupling if reused beyond intended families.

**Study notes**
- Use this header as a map: identify override points first, then inspect corresponding `.cpp` definitions.
- Track state fields (`m_noOfEntries`, `m_numEquations`, `m_settings`, `m_uncompressDepthEqIndex`) to understand lifecycle and side effects across initialization and per-surface queries.

