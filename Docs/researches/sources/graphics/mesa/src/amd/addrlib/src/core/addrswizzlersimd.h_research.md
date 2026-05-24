# Research: sources/graphics/mesa/src/amd/addrlib/src/core/addrswizzlersimd.h

Source group: `group-020685-14e6ccbfaa5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/addrlib/src/core/addrlib3.cpp`
- **Purpose:** Core AddrLib v3 API implementation layer. It validates/sanitizes inputs, handles generic format/size transformations, then dispatches HW-specific work to `Hwl*` virtual hooks.
- **Important symbols/config:**
  - `Lib::ComputeSurfaceInfo`, `ComputeSurfaceAddrFromCoord`, `CopyMemToSurface`, `CopySurfaceToMem` are main entrypoints.
  - `GetBlockSizeLog2` encodes swizzle-mode block sizes (linear/256B/4KB/64KB/256KB).
  - `ApplyCustomizedPitchHeight`, `UseCustomPitch/Height`, `CanTrimLinearPadding` govern linear single-mip custom alignment behavior.
  - Equation plumbing: `SetEquationTableEntry`, `SetEquationIndex`, `ComputeOffsetFromEquation`.
- **Dependencies:** Uses base `Addr::Lib` services (`GetElemLib`, fill-size checks, asserts, common helpers) and requires ASIC-specific subclasses to implement `Hwl*` routines.
- **Integration role:** This is the architecture-independent control plane for v3 surfaces; hardware generations plug in via overrides for layout equations, block dims, stereo, copy paths, swizzle validity, etc.
- **Risks / pitfalls:**
  - `ComputeSlicePipeBankXor` can overwrite a prior size-mismatch error due to separate `if` blocks (validation ordering bug risk).
  - `ComputeBlockDimensionForSurf` computes `log2BlkSize` but does not use it (stale/unused logic).
  - Linear copy path trusts region bounds/pitches from caller; misuse could cause out-of-bounds memcpys.
- **Study notes:** Trace `ComputeSurfaceInfo` first, then inspect a concrete `HwlComputeSurfaceInfo` implementation to understand final pitch/height/slice decisions.

### `sources/graphics/mesa/src/amd/addrlib/src/core/addrlib3.h`
- **Purpose:** Declares `Addr::V3::Lib`, the abstract base for v3 addressing logic with API stubs plus HW extension points.
- **Important symbols/config:**
  - Constants: `Size256`, `Size4K`, `Size64K`, `Size256K`, `Addr3MaxMipLevels`.
  - `SwizzleModeFlags` bitfield describes linear/2D/3D and block-size classes per swizzle mode.
  - Tables: `m_equationLookupTable` (non-linear only), `m_blockDimensionTable` (all modes).
  - HW contract methods: `HwlComputeSurfaceInfo`, `HwlGetPossibleSwizzleModes`, `HwlCalcBlockSize`, `HwlValidateNonSwModeParams`, etc.
- **Dependencies:** Inherits from `addrlib.h` (`Addr::Lib`); relies on shared ADDR types (`ADDR3_*` structs, equation types, extent types).
- **Integration role:** Defines stable v3 interface and enforces split between common validation/flow and GPU-family-specific implementations.
- **Risks / pitfalls:**
  - Many default `Hwl*` implementations return `ADDR_NOTSUPPORTED`; incomplete subclass overrides will fail at runtime.
  - Copy ctor/assignment are declared private (legacy non-copyable pattern); modernization must preserve object lifetime assumptions.
- **Study notes:** Map each public API to its `Hwl*` counterpart to identify where generation-specific behavior lives.

### `sources/graphics/mesa/src/amd/addrlib/src/core/addrobject.cpp`
- **Purpose:** Implements base object lifecycle utilities around client-provided alloc/free/debug callbacks.
- **Important symbols/config:**
  - `Object::ClientAlloc/ClientFree`, `Alloc/Free` wrappers.
  - Placement `operator new(size_t, void*)` and custom `operator delete(void*)`.
  - Debug TLS path (`ApplyDebugPrinters`, `DebugPrint`) behind `DEBUG` and `ADDR_ALLOW_TLS`.
- **Dependencies:** `addrinterface.h` callback structs (`ADDR_ALLOCSYSMEM_INPUT`, `ADDR_FREESYSMEM_INPUT`, debug input struct).
- **Integration role:** Centralizes memory ownership and debug routing so all addrlib objects can use client-managed allocation policies.
- **Risks / pitfalls:**
  - `operator delete(void*)` reads `m_client` from object memory; assumes object layout is still accessible and valid.
  - If debug printers are not applied, debug output falls back to stderr only when `ADDR_ALLOW_STDIO` is enabled.
- **Study notes:** Follow how `Client` is propagated into higher-level libs to understand allocator/debug wiring end-to-end.

### `sources/graphics/mesa/src/amd/addrlib/src/core/addrobject.h`
- **Purpose:** Declares base `Object` class and `Client` wrapper used across addrlib.
- **Important symbols/config:**
  - `struct Client { handle, callbacks }`.
  - `Object::Alloc/Free`, static `ClientAlloc/ClientFree`.
  - Debug-only `SetDebugPrinters()` entrypoint hook.
- **Dependencies:** `addrtypes.h`, `addrcommon.h`, callback type definitions.
- **Integration role:** Foundation class for classes needing client callbacks without duplicating callback handling.
- **Risks / pitfalls:** Copy and assignment disabled; code that expects value semantics for `Object`-derived types will break.
- **Study notes:** Verify derived classes call the `Client*` constructor path when callback behavior must be preserved.

### `sources/graphics/mesa/src/amd/addrlib/src/core/addrswizzler.cpp`
- **Purpose:** Implements CPU-side swizzle/unswizzle copy engine using LUT addressing plus optional SIMD-specialized microblock paths.
- **Important symbols/config:**
  - `LutAddresser::{Init, InitSwizzleProps, InitLuts, EvalEquation}`.
  - Copy kernels: `CopyImgUnaligned`, `CopyMemImgMicroblocks`, `CopyMemImgBlocks`, `CopyMemImgHybrid`.
  - Dispatch selectors: `GetCopyMemImgFunc`, `GetCopyImgMemFunc` based on `ADDR_COPY_FLAGS`, CPU SIMD support, and equation key.
- **Dependencies:** `addrswizzlersimd.h` for AVX2/NEON micro-swizzle kernels and fences; shared bit/equation helpers from `addrcommon.h`.
- **Integration role:** Performance-critical bridge for host memory transfers when swizzled GPU layouts must be read/written by CPU.
- **Risks / pitfalls:**
  - Correctness depends on precise alignment/extent handling at boundaries; edge-region logic is complex.
  - Function-pointer dispatch keyed on `GetMicroSwKey` must stay consistent with equation definitions.
  - Non-temporal paths require ordering fences; misuse can cause visibility/ordering issues.
- **Study notes:** Start with unaligned fallback path, then layer in hybrid/block modes and SIMD dispatch conditions.

### `sources/graphics/mesa/src/amd/addrlib/src/core/addrswizzler.h`
- **Purpose:** Declares `LutAddresser` and copy-function ABI for CPU swizzle operations.
- **Important symbols/config:**
  - `UnalignedCopyMemImgFunc` signature (image pointer, buffer pointer, strides, origin/extent, xor, miptail, addresser).
  - LUT members (`m_pXLut/YLut/ZLut/SLut`, masks, `m_lutData`) and swizzle properties (`m_blockSize`, `m_microBlockSize`, `m_maxExpandX`, `m_bpeLog2`).
  - `MaxLutSize = 2100`.
- **Dependencies:** `addrlib.h`, `addrcommon.h` types/macros.
- **Integration role:** Encapsulates equation-to-address translation and runtime copy-path selection used by tiled copy operations.
- **Risks / pitfalls:** LUT sizing/mask assumptions must match equation complexity; regressions here can corrupt address mapping globally.
- **Study notes:** Confirm how `GetAddressX/Y/Z/S` combine via XOR and where absolute vs block-local coordinates are expected.

### `sources/graphics/mesa/src/amd/addrlib/src/core/addrswizzlersimd.h`
- **Purpose:** SIMD backend for swizzle microblock copies, with architecture/OS feature detection and many predefined AVX2/NEON micro-swizzle kernels.
- **Important symbols/config:**
  - Build/runtime feature gates: `ADDR_ALLOW_SIMD`, `ADDR_HAS_AVX2`, `ADDR_HAS_NEON`, `CpuSupportsAvx2`, `CpuSupportsNeon`.
  - `GetMicroSwKey` for equation-class matching.
  - Ordering helpers: `NonTemporalStoreFence`, `NonTemporalLoadStoreFence`.
  - Large set of `MicroSw_*_{AVX2,NEON}` classes defining `MicroEq`, `MicroBlockExtent`, `BpeLog2`, `ExpandX`, `CopyMicroBlock`.
- **Dependencies:** Intrinsics headers (`immintrin.h`, `arm_neon.h`), OS capability APIs (`getauxval`, hwcap flags).
- **Integration role:** Supplies high-throughput fast paths selected by `LutAddresser` in `addrswizzler.cpp`.
- **Risks / pitfalls:**
  - Extremely sensitive to alignment assumptions (many stores require 256B alignment for streaming).
  - Complex macro matrix across compilers/architectures; portability bugs are easy to introduce.
  - Kernel reorder/shuffle logic is hard to audit; small changes can silently break swizzle correctness.
- **Study notes:** Validate one kernel end-to-end against scalar fallback before modifying shared patterns.

### `sources/graphics/mesa/src/amd/addrlib/src/core/coord.cpp`
- **Purpose:** Implements v2 coordinate algebra primitives (`Coordinate`, `CoordTerm`, `CoordEq`) for constructing/solving swizzle/equation systems.
- **Important symbols/config:**
  - `Coordinate` tracks `(dimension, bit-order)` and comparison ordering rules.
  - `CoordTerm` models XOR terms of coordinates (add/remove/filter/getxor).
  - `CoordEq` models full bit equations (`solve`, `solveAddr`, morton helpers, shifts/xor composition).
- **Dependencies:** `addrcommon.h`, `coord.h`; uses addrlib basic types/macros.
- **Integration role:** Foundational math utility for equation manipulation/inversion, especially legacy/v2-style equation workflows.
- **Risks / pitfalls:**
  - `CoordTerm::MaxCoords` is fixed (8); oversized term construction would overflow assumptions.
  - `solveAddr` is iterative and mutation-based; difficult to reason about termination/correctness for unusual equations.
  - `CoordTerm::exceedRange` condition appears semantically suspicious vs function name (worth verifying intent).
- **Study notes:** Use `mort2d/mort3d` plus `solve/solveAddr` as minimal examples to understand representation.

### `sources/graphics/mesa/src/amd/addrlib/src/core/coord.h`
- **Purpose:** Declares v2 coordinate/equation classes and dimension enum.
- **Important symbols/config:**
  - `enum Dim { DIM_X, DIM_Y, DIM_Z, DIM_S, DIM_M, NUM_DIMS }` (typed enum when C++11 available).
  - `CoordTerm::MaxCoords = 8`, `CoordEq::MaxEqBits = 64`.
  - APIs for equation editing (`copy`, `reverse`, `xorin`, `Filter`, `shift`, `mort2d/3d`) and solving.
- **Dependencies:** Relies on global addrlib integer/BOOL typedefs and macros being available from including context.
- **Integration role:** Public internal contract for equation manipulation used by v2-era addressing logic and potentially shared tooling.
- **Risks / pitfalls:** Header depends on external type definitions (`INT_8`, `UINT_32`, etc.) without direct include, so include order matters.
- **Study notes:** Keep in mind this is v2 namespace (`Addr::V2`) while newer surface flow is v3; cross-version interactions should be explicit.

