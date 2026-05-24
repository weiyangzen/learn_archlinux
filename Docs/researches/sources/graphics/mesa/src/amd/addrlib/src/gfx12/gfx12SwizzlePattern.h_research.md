# Research: sources/graphics/mesa/src/amd/addrlib/src/gfx12/gfx12SwizzlePattern.h

Source group: `group-020688-31d62310345a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/addrlib/src/gfx12/gfx12SwizzlePattern.h`

- **Purpose**
  - Defines the static GFX12 swizzle pattern data tables used to derive address equations for tiled surfaces (2D/3D, block sizes 256B/4KB/64KB/256KB, MSAA 1x/2x/4x/8x, BPE 1/2/4/8/16).

- **Important symbols/configuration**
  - `GFX12_SW_*_PATINFO[]`: per-mode lookup entries of `ADDR_SW_PATINFO` (indexes into nibble tables).
  - `GFX12_SW_PATTERN_NIBBLE{1..4}`: bit-lane templates using `X*`, `Y*`, `Z*`, `S*` selectors.
  - Pattern indices `0..24` encode different interleavings for 2D/sample and 3D axes.

- **Dependencies**
  - Relies on `ADDR_SW_PATINFO`, `UINT_64`, and symbolic bit constants (`X0`, `Y0`, `Z0`, `S0`, etc.) defined in addrlib core headers.

- **Integration role**
  - Consumed by `Gfx12Lib::GetSwizzlePatternInfo()` and `GetSwizzlePatternFromPatternInfo()` to build full swizzle bit mappings, then transformed into `ADDR_EQUATION` entries for addressing/copy/XOR logic.

- **Risks**
  - Table-driven logic is brittle: wrong index mapping silently corrupts addressing.
  - No local validation here; correctness depends on downstream asserts and comprehensive tests.

- **Study notes**
  - Treat this file as declarative “truth table”; pair with `ConvertSwizzlePatternToEquation()` to understand runtime behavior.


## `sources/graphics/mesa/src/amd/addrlib/src/gfx12/gfx12addrlib.cpp`

- **Purpose**
  - Implements GFX12-specific address library behavior: swizzle mode support, block dimension/equation table init, mip layout/tail math, coord→address mapping, mem↔surface copy, non-BC view mapping, and parameter validation.

- **Important symbols/configuration**
  - `Gfx12HwlInit()` creates `V3::Gfx12Lib`.
  - `SwizzleModeTable`: mode capability flags (linear/2D/3D + block size classes).
  - `InitEquationTable()` + `ConvertSwizzlePatternToEquation()`: precompute `m_equationTable`.
  - `InitBlockDimensionTable()`: precompute per `(swizzle, msaa, bpp)` block extents.
  - Mip/tail pipeline: `GetMipOffset()`, `GetMipOrigin()`, `CalcMipInTail()`, `CalcMipOffset()`, `GetMaxNumMipsInTail()`.
  - Addressing paths: `HwlComputeSurfaceAddrFromCoordLinear()` and `...Tiled()`.
  - Copy paths: `HwlCopyMemToSurface()` / `HwlCopySurfaceToMem()` use `LutAddresser`.
  - Global init sets `m_configFlags.use32bppFor422Fmt = TRUE`.

- **Dependencies**
  - Internal headers: `gfx12addrlib.h`, `gfx12_gb_reg.h`, `addrswizzler.h`, `amdgpu_asic_addr.h`.
  - Heavy reliance on base `Lib` utilities/macros (`Is2dSwizzle`, `GetBlockSizeLog2`, `PowTwoAlign`, `ComputeOffsetFromEquation`, asserts, etc.).

- **Integration role**
  - Core hardware-layer implementation behind AddrLib v3 APIs for GFX12; all client-facing surface layout/address calculations route through this logic.

- **Risks**
  - `HwlCopy*` explicitly does not support `numSamples > 1` (`ADDR_NOTIMPLEMENTED`).
  - Many correctness checks are `ADDR_ASSERT*` (debug-focused); release behavior depends on caller validity.
  - Mip-tail/linear padding code paths are complex and sensitive to custom pitch/height flags and 3D-vs-2D semantics.

- **Study notes**
  - Read in this order: `HwlComputeSurfaceInfo()` → `GetMipOffset()`/`GetMipOrigin()` → `HwlComputeSurfaceAddrFromCoordTiled()`.
  - Then inspect swizzle selection (`HwlGetPossibleSwizzleModes`) and format-specific view remap (`HwlComputeNonBlockCompressedView`).


## `sources/graphics/mesa/src/amd/addrlib/src/gfx12/gfx12addrlib.h`

- **Purpose**
  - Declares `Gfx12Lib`, the GFX12 specialization of `Lib`, and its override surface-addressing contract.

- **Important symbols/configuration**
  - Factory: `CreateObj`.
  - Constants:
    - `NumSwizzlePatterns = 19 * MaxElementBytesLog2`
    - masks: `Blk256KBSwModeMask`, `Blk64KBSwModeMask`, `Blk4KBSwModeMask`, `Blk256BSwModeMask`
    - limits: `MaxImageDim = 32768`, `MaxMipLevels = 16`.
  - Key helpers:
    - `GetSwizzlePatternFromPatternInfo()` (nibble-table assembly),
    - `GetMipExtent()` (mip dimension reduction),
    - `IsInMipTail()` inline predicate.
  - Override surface API hooks: compute surface info, possible swizzles, coord addressing, stereo info, copy paths, pipe/bank xor, etc.

- **Dependencies**
  - Includes `addrlib3.h`, `coord.h`, and `gfx12SwizzlePattern.h`; inherits data structures and virtual interface from addrlib core.

- **Integration role**
  - Defines the full extension points used by the generic AddrLib front-end to delegate GFX12 behavior.

- **Risks**
  - Fixed-size arrays/tables (`m_equationTable`, max mip/image limits) require strict consistency with implementation and hardware assumptions.
  - Inline table-copy helper assumes pattern table dimensions remain stable.

- **Study notes**
  - Use this header as a map of the implementation: each major cpp routine corresponds to a virtual override declared here.

