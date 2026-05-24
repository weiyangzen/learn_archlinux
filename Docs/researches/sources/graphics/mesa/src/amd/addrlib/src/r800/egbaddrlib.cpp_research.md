# Research: sources/graphics/mesa/src/amd/addrlib/src/r800/egbaddrlib.cpp

Source group: `group-020690-9f1500e4b1e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/addrlib/src/r800/ciaddrlib.cpp`

- **Purpose:** CI/VI-family specialization of `SiLib` address logic, especially tile-index selection, macro-mode selection, DCC/TC compatibility, and CI-specific register-table decoding.
- **Important symbols/config:** `CiHwlInit`, `CiLib::HwlInitGlobalParams`, `HwlSetupTileInfo`, `HwlComputeMacroModeIndex`, `HwlComputeDccInfo`, `HwlComputeMetadataNibbleAddress`, `m_macroTileTable`, `m_noOfMacroEntries`, `m_allowNonDispThickModes`, `SupportDccAndTcCompatibility()`, `AltTilingEnabled()`.
- **Dependencies:** Inherits from `SiLib`; consumes GB register encodings via `si_gb_reg.h`; uses ASIC family/revision macros from `amdgpu_asic_addr.h`; relies on base helpers (`Thickness`, `IsMacroTiled`, `PowTwoAlign`, `HwlGetPipes`, etc.).
- **Integration role:** Main CI/VI hardware layer override for surface layout decisions; feeds/consumes tile tables and macro-tile tables used by core addrlib calls (`ComputeSurfaceInfo`, `ComputeFmaskInfo`, metadata address derivation).
- **Risks:** Heavy reliance on hardcoded tile-table entry indices (e.g., ranges 0–30, fixed fmask indices 14/15); correctness depends on table ordering and row-size assumptions; DCC/TC behavior can silently downgrade compatibility; many paths guarded mainly by `ADDR_ASSERT` (debug-time safety).
- **Study notes:** Track the tile-index mapping comments in `HwlSetupTileInfo`; understand split-factor vs real `tileSplitBytes` dual use; follow metadata nibble math (`GetBits`/`RemoveBits`/`InsertBits`) to reason about CMASK/HTILE address derivation.

## `sources/graphics/mesa/src/amd/addrlib/src/r800/ciaddrlib.h`

- **Purpose:** Declares `CiLib` as CI-specific extension of `SiLib`, defining the override surface/addressing contract for this ASIC generation.
- **Important symbols/config:** Virtual overrides for surface/fmask/DCC/metadata and tile-mode selection (`HwlComputeSurfaceInfo`, `HwlComputeFmaskInfo`, `HwlOptimizeTileMode`, `HwlOverrideTileMode`, `HwlPadDimensions`); constants `MacroTileTableSize`, `PrtMacroModeOffset`, depth index bounds.
- **Dependencies:** Includes `addrlib1.h` and `siaddrlib.h`; exposes behavior toggles through `m_configFlags` (`forceDccAndTcCompat`, `enableAltTiling`).
- **Integration role:** Interface boundary for CI specialization; ties public addrlib entrypoints to CI implementations in `ciaddrlib.cpp`.
- **Risks:** API surface is large and tightly coupled to inherited state (`m_settings`, `m_configFlags`, tile tables), so partial overrides can cause subtle behavior drift.
- **Study notes:** Read alongside `ciaddrlib.cpp`; most semantics are encoded in override implementations, while the header clarifies which decisions are CI-owned vs inherited.

## `sources/graphics/mesa/src/amd/addrlib/src/r800/egbaddrlib.cpp`

- **Purpose:** Implements Evergreen-based generic tiling/addressing engine (linear, micro-tiled, macro-tiled), including size/alignment computation, coord↔addr transforms, swizzle math, and fmask plumbing.
- **Important symbols/config:** `DispatchComputeSurfaceInfo`, `ComputeSurfaceInfoLinear/MicroTiled/MacroTiled`, `ComputeSurfaceAlignments*`, `ComputeSurfaceMipLevelTileMode`, `ComputeSurfaceAddrFromCoord*`, `ComputeSurfaceCoordFromAddrMacroTiled`, `ComputeBankFromCoord`, `ComputePipeRotation`, `ComputeBankRotation`, `ExtractBankPipeSwizzle`, `GetBankPipeSwizzle`, `ComputeMacroTileEquation`.
- **Dependencies:** Uses `EgBasedLib` interface and many base-class utilities/macros from `addrlib1` (`Thickness`, `MicroTileWidth/Height`, `HwlGetPipes`, `PadDimensions`, config flags/state such as `m_pipeInterleaveBytes`, `m_bankInterleave`, `m_rowSize`).
- **Integration role:** Core reusable implementation layer for multiple ASIC-specific subclasses (SI/CI and related) that override only hardware-specific pieces.
- **Risks:** Dense bit-level logic and rotation equations are fragile; many assumptions are power-of-two/valid-enum based; silent fallback paths can change tile mode (macro→micro) and alter performance characteristics; `HwlComputeFmaskAddrFromCoord`/`HwlComputeFmaskCoordFromAddr` are stubs returning `ADDR_OK` without real work in this file, so call-path validation is important.
- **Study notes:** Start with `DispatchComputeSurfaceInfo` call graph, then trace macro-tile address assembly/disassembly paths; keep a map of where swizzle is extracted/combined and where pipe/bank bits are inserted/removed.

## `sources/graphics/mesa/src/amd/addrlib/src/r800/egbaddrlib.h`

- **Purpose:** Defines `EgBasedLib` abstract base class for Evergreen-style addressing, with shared algorithms plus pure-virtual hooks for ASIC-specific constraints.
- **Important symbols/config:** Pure virtual hooks (`HwlSetupTileInfo`, `HwlGetPitchAlignmentLinear`, `HwlGetSizeAdjustmentLinear`, `HwlSanityCheckMacroTiled`, `HwlCheckLastMacroTiledLvl`, `HwlPreAdjustBank`, `HwlComputeSurfaceCoord2DFromBankPipe`); helper struct `CoordFromBankPipe`; protected state `m_ranks`, `m_logicalBanks`, `m_bankInterleave`.
- **Dependencies:** Built on `addrlib1.h`; designed to be subclassed by generation-specific libs (`SiLib`, `CiLib`, etc.).
- **Integration role:** Architectural seam between generic tiling math and per-ASIC policy; ensures downstream classes provide hardware-tuned decisions while reusing common implementations.
- **Risks:** Contract is broad; incorrect subclass implementations can break multiple paths (alignment, coord/address conversion, swizzle); many routines assume fully valid `ADDR_TILEINFO` on entry.
- **Study notes:** Treat this as the class-level map for `egbaddrlib.cpp`; identify which methods are stable shared logic vs required subclass customization before tracing a bug.

