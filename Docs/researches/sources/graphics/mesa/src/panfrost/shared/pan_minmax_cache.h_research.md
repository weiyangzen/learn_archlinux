# Research: sources/graphics/mesa/src/panfrost/shared/pan_minmax_cache.h

Source group: `group-021745-311fccb544eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/shared/meson.build`
- **Purpose**: Defines `panfrost_shared` as a non-default static helper library for shared Panfrost logic (`pan_minmax_cache*`, `pan_tiling*`) and wires a gtest unit test for tiling.
- **Important build symbols/config**:
  - `libpanfrost_shared_files`: source/header set.
  - `static_library('panfrost_shared', ...)` with `gnu_symbol_visibility: 'hidden'`.
  - `c_args`: `no_override_init_args` plus forced `-O3` (performance bias).
  - `build_by_default: false` (consumed by other targets; not standalone default artifact).
  - Conditional `with_tests` creates `panfrost_tiling` test executable, `suite: ['panfrost']`, `protocol: 'gtest'`.
- **Dependencies**: `idep_mesautil` for library; tests add `idep_gtest`; include dirs `inc_include`, `inc_src`, `inc_panfrost`.
- **Integration role**: Packaging boundary for shared CPU-side helpers used by Panfrost codegen/driver paths and test harness.
- **Risks**:
  - `-O3` may hide UB-sensitive bugs and complicate debugging reproducibility.
  - Hidden visibility can break external symbol expectations if reused incorrectly.
  - `build_by_default: false` can mask breakages until dependent targets/tests are built.
- **Study notes**: Trace where `libpanfrost_shared` is linked from in parent Meson to understand runtime call paths and test coverage reach.

## `sources/graphics/mesa/src/panfrost/shared/pan_minmax_cache.c`
- **Purpose**: Implements a fixed-size, ring-evicted cache of index-buffer `(start,count,index_size) -> (min,max)` results to avoid expensive recomputation at draw time.
- **Important symbols/logic**:
  - `pan_calc_cache_key(...)`: packs `count` (30 bits), `index_size` (2 bits), `start` into `uint64_t`; returns `0` to disable caching on invalid/unwanted cases.
  - `PANFROST_MINMAX_SIZE`-bounded linear probe (`O(n)`, tiny `n`).
  - `pan_minmax_cache_get/add`: read/write packed `uint64_t` value (`min` low 32, `max` high 32).
  - `pan_minmax_cache_invalidate`: removes entries overlapping a written byte range, normalizing by index element size.
- **Dependencies**: `pan_minmax_cache.h`; Mesa `util/macros.h` (`UNREACHABLE`, `MAX2`, `MIN2`).
- **Integration role**: Draw-time performance helper likely used when indexed draws need min/max index bounds for validation/hardware programming.
- **Risks**:
  - No synchronization; unsafe for concurrent mutation/read unless externally serialized.
  - Invalidation resets `cache->index = 0`, changing replacement pattern after partial compaction.
  - Large `count > 0x3FFFFFFF` silently disables caching (correct but non-obvious perf cliff).
  - `UNREACHABLE` on unexpected `index_size`; caller contract must enforce `{1,2,4}`.
- **Study notes**: Verify caller lifecycle (allocation/zero-init, per-buffer vs per-context ownership) and frequency of invalidation under streaming index updates.

## `sources/graphics/mesa/src/panfrost/shared/pan_minmax_cache.h`
- **Purpose**: Public interface and storage layout for the min/max cache.
- **Important symbols/config**:
  - `#define PANFROST_MINMAX_SIZE 64` fixed capacity.
  - `struct pan_minmax_cache { keys[64], values[64], size, index; }`.
  - APIs: `pan_minmax_cache_get`, `..._add`, `..._invalidate`.
- **Dependencies**: standard headers only (`stdbool.h`, `stdint.h`, `stddef.h`).
- **Integration role**: Lightweight embedded cache struct intended for by-value embedding in Panfrost state objects.
- **Risks**:
  - Capacity hardcoded; tuning requires rebuild and may shift perf/memory tradeoff.
  - API does not expose init helper; consumers must ensure zero initialization.
- **Study notes**: Search for all struct instantiations to confirm zero-init discipline and thread ownership.

## `sources/graphics/mesa/src/panfrost/shared/pan_tiling.c`
- **Purpose**: Software tile/untile/copy implementation for Panfrost “u-interleaved” texture layout, including Z24S8 depth/stencil aspect interleave handling.
- **Important symbols/logic**:
  - Lookup tables: `bit_duplication[16]`, `space_4[16]` encode per-tile Morton-like addressing transform.
  - Tile geometry constants: `TILE_WIDTH/HEIGHT = 16`, `PIXELS_PER_TILE = 256`.
  - `pan_get_interleave_zs(...)`: maps format/aspect request to `PAN_INTERLEAVE_*`.
  - Fast paths:
    - `pan_access_tiled_image_generic_aligned` + `pan_access_tiled_image_aligned` for tile-aligned, power-of-two bpp.
    - `pan_copy_tiled_image` direct `memcpy` when src/dst regions are tile-aligned.
  - Fallbacks:
    - `pan_access_tiled_image_generic` / `_unaligned` macros cover many bpp values, compressed blocks (`desc->block.width > 1`), and non-power-of-two cases.
    - Chunked copy path allocates 64KiB temp via `ralloc_size` and stages load/store.
  - Public entry points: `pan_store_tiled_image`, `pan_load_tiled_image`, `pan_copy_tiled_image`.
- **Dependencies**:
  - Local header `pan_tiling.h` (`pan_access_image_pixel` inline helper).
  - Mesa util: format descriptions, math/macros, power-of-two checks, `ralloc`.
  - libc: `memcpy`, `sqrtf`.
- **Integration role**: Core CPU-side layout conversion used for transfers, staging, and tiled-to-tiled copies when hardware/direct paths are unavailable or suboptimal.
- **Risks**:
  - Heavy macro specialization can hide unsupported bpp silently (no final `else` error path).
  - Many pointer arithmetic operations rely on caller-provided alignment/stride correctness; asserts may be compiled out in release.
  - `ralloc_size` result not null-checked before use.
  - Performance sensitivity to region alignment; non-aligned copies pay extra detile/retile cost.
- **Study notes**: Correlate with tiling unit tests and Panfrost transfer paths; inspect whether compressed formats and Z/S split copies are fully covered.

## `sources/graphics/mesa/src/panfrost/shared/pan_tiling.h`
- **Purpose**: Declares tiling API and inlined per-pixel access/interleave primitives shared by C and C++ users.
- **Important symbols/config**:
  - `enum pan_interleave_zs`: `NONE`, `DEPTH`, `STENCIL`.
  - API declarations for load/store/copy and interleave mode selection.
  - `assume_pixel_aligned(...)`: uses `__builtin_assume_aligned` for `{1,2,4,8,16}`.
  - `pan_access_image_pixel(...)`: performs copy or Z24S8 aspect interleave/deinterleave logic with alignment hints.
- **Dependencies**:
  - Mesa format and bitscan utilities.
  - C++ compatibility via `extern "C"`.
  - Relies on `memcpy`, `assert`, `UNREACHABLE` through transitive includes/caller context.
- **Integration role**: Public contract for shared tiling routines; inline helper centralizes byte-level semantics used by the C implementation fast paths.
- **Risks**:
  - `assume_pixel_aligned` UB risk if callers violate alignment assumptions.
  - Interleave code assumes `PIPE_FORMAT_Z24_UNORM_S8_UINT` semantics; misuse with other formats can corrupt data.
  - Header inlines couple correctness to compile flags/assert behavior across translation units.
- **Study notes**: Validate all call sites pass block-size-aligned regions/strides and correct `interleave` mode derived from format/aspect selection.

