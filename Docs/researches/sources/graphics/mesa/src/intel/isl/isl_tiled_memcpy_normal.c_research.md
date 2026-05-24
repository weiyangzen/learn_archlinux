# Research: sources/graphics/mesa/src/intel/isl/isl_tiled_memcpy_normal.c

Source group: `group-021539-ed13cec95503`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/isl/isl_tiled_memcpy.c`

- **Purpose**
  - Core implementation of ISL texture memory layout conversion between **linear** and Intel tiled formats: `ISL_TILING_X`, `ISL_TILING_Y0`, `ISL_TILING_4`, `ISL_TILING_W`.
  - Handles partial-tile regions, full-tile fast paths, optional address swizzling, and optional pixel-channel swizzle (`RGBA8 -> BGRA8`).

- **Important symbols / configuration**
  - Tile geometry constants: `xtile_*`, `ytile_*`, `wtile_*` (`width`, `height`, `span`).
  - Conversion kernels:
    - Linear -> tiled: `linear_to_xtiled`, `linear_to_ytiled`, `linear_to_tile4`, `linear_to_wtiled`.
    - Tiled -> linear: `xtiled_to_linear`, `ytiled_to_linear`, `tile4_to_linear`, `wtiled_to_linear`.
  - Dispatch wrappers with constant-specialized fast paths: `*_faster`.
  - Region orchestrators: `linear_to_tiled()` and `tiled_to_linear()` split work by tile boundaries and aligned subranges `[x0,x1) [x1,x2) [x2,x3)`.
  - Copy strategy selection: `choose_copy_function(isl_memcpy_type)`:
    - `ISL_MEMCPY` -> `memcpy`
    - `ISL_MEMCPY_BGRA8` -> `rgba8_copy`
    - `ISL_MEMCPY_STREAMING_LOAD` -> SSE4.1 streaming-load helper (when enabled).
  - SIMD helpers:
    - SSSE3/SSE2 paths for 16-byte RGBA/BGRA block conversion.
    - SSE4.1 `_memcpy_streaming_load` path behind `INLINE_SSE41`.
  - W-tile block mapping macros: `wtile_block_id`, `wtile_block_offset`, plus full/partial 8x8 block copy helpers.

- **Dependencies**
  - Mesa utilities: `util/macros.h`, `util/u_math.h`, `util/rounding.h`, `isl_priv.h`.
  - CPU intrinsics via `<tmmintrin.h>` / `<emmintrin.h>` and SSE4.1 when compiled with `INLINE_SSE41`.
  - Relies on `isl_memcpy_type`, `isl_mem_copy_fn`, `enum isl_tiling` definitions from ISL headers.

- **Integration role**
  - This file is included by variant translation units (`normal` and `sse41`) to produce two compiled implementations with shared logic but different capabilities.
  - Provides the heavy-lift algorithms used by exported wrapper functions in sibling files.

- **Risks / caveats**
  - Strong implicit contracts on alignment and ranges; violations can trigger asserts or incorrect copies.
  - `ISL_MEMCPY_STREAMING_LOAD` is only meaningfully handled on selected tiled->linear paths; using it elsewhere reaches `UNREACHABLE`.
  - Pointer arithmetic is extensive (`ptrdiff_t` + pitch math); correctness depends on valid caller bounds and pitches.
  - Swizzling logic is bit-level and tiling-specific; subtle regressions are easy if constants/layout assumptions change.
  - Architecture-dependent performance/correctness behavior due to SIMD codepaths.

- **Study notes**
  - Read in this order: high-level `linear_to_tiled`/`tiled_to_linear` -> per-tiling kernels -> `*_faster` dispatch.
  - Track units carefully: X coordinates are in **bytes**; Y in **rows/pixels**.
  - For W and Tile4, rely on the in-code layout diagrams to map address transforms.


## `sources/graphics/mesa/src/intel/isl/isl_tiled_memcpy_normal.c`

- **Purpose**
  - Builds the **baseline** (non-`INLINE_SSE41`) tiled memcpy implementation by including `isl_tiled_memcpy.c`.
  - Exposes public entry points:
    - `_isl_memcpy_linear_to_tiled`
    - `_isl_memcpy_tiled_to_linear`

- **Important symbols / configuration**
  - No algorithmic logic here; pure wrapper/forwarder TU.
  - Inclusion model (`#include "isl_tiled_memcpy.c"`) materializes static/internal helpers into this object.

- **Dependencies**
  - Depends entirely on symbols and static logic from included implementation file.

- **Integration role**
  - Serves as the always-available implementation linked into `libisl`.

- **Risks / caveats**
  - Inclusion-based compilation can be surprising for tooling/navigation.
  - Must stay ABI-consistent with SSE41 variant wrappers.

- **Study notes**
  - Treat as linkage/packaging glue, not behavior source.


## `sources/graphics/mesa/src/intel/isl/isl_tiled_memcpy_sse41.c`

- **Purpose**
  - Builds SSE4.1-enabled variant by defining `INLINE_SSE41` before including `isl_tiled_memcpy.c`.
  - Exposes SSE41-specific entry points:
    - `_isl_memcpy_linear_to_tiled_sse41`
    - `_isl_memcpy_tiled_to_linear_sse41`

- **Important symbols / configuration**
  - `#define INLINE_SSE41` activates `_memcpy_streaming_load` and related dispatch branches.
  - Same core algorithm as normal variant; only compile-time feature set differs.

- **Dependencies**
  - Same as core file, plus compiler/CPU support flags for SSE4.1.

- **Integration role**
  - Optional accelerated implementation selected/linked when build enables SSE4.1.

- **Risks / caveats**
  - Requires build-time gating and runtime dispatch discipline elsewhere in ISL (this file alone does not runtime-check CPU).
  - Behavior parity with normal implementation must be maintained across both variants.

- **Study notes**
  - Compare symbol names and enabled branches with normal variant to understand exactly what SSE4.1 adds.


## `sources/graphics/mesa/src/intel/isl/meson.build`

- **Purpose**
  - Defines ISL build graph: per-hardware static libs, tiled memcpy libs (normal + optional SSE4.1), final `libisl`, and tests/tools.

- **Important symbols / configuration**
  - Per-GFX-version libraries via loop over versions (`40`..`350`) with `-DGFX_VERx10=<ver>`.
  - Tiled memcpy libs:
    - `isl_tiled_memcpy` from `isl_tiled_memcpy_normal.c` with `sse2_arg`.
    - Conditional `isl_tiled_memcpy_sse41` from `isl_tiled_memcpy_sse41.c` when `with_sse41`, with `sse41_args`.
  - `libisl` links both tiled memcpy libs plus per-hw libs.
  - `isl_format_layout.c` generated from CSV via Python script.
  - Test targets include `isl_tilememcpy` and related ISL validation binaries.

- **Dependencies**
  - `idep_mesautil`, `idep_intel_dev`, `idep_genxml`, optional `idep_gtest`, math dep `dep_m`.
  - Compile/link flags centrally control SIMD availability and symbol visibility.

- **Integration role**
  - This file is where the two tiled memcpy variants are actually composed into the ISL static library and test surface.

- **Risks / caveats**
  - Misconfigured SIMD flags (`with_sse41`, `sse41_args`) can silently drop accelerated path.
  - Inclusion-based dual-compilation of one `.c` file means config divergence here can create subtle behavior mismatches.
  - Per-version lib matrix is dense; easy to regress one generation path if loop entries drift.

- **Study notes**
  - For tiled memcpy behavior questions, correlate runtime symbol selection in ISL code with these two build targets.
  - `isl_tilememcpy` test target is the first place to inspect for expected semantics/perf regressions.

