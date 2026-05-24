# Research: sources/graphics/mesa/src/asahi/layout/tests/test-generated.cpp

Source group: `group-020801-c64cfe0c4f2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/asahi/layout/tests/miptree.txt`

- **Purpose**
  - Golden test vectors for 2D mip-level byte offsets across many formats/sizes.
  - Encodes expected `level_offsets_B` behavior from real-world dumps (per comment in adjacent test harness).

- **Important symbols/configuration**
  - Tuple shape: `{ format, width, height, levels, {offsets...} }`.
  - Heavy coverage of `PIPE_FORMAT_R8G8B8A8_UNORM`, plus `R8_UNORM`, `R16G16B16A16_UNORM`, `ETC2_RGB8`.
  - Includes edge thresholds (e.g. 1024/1023/961/960, 64/65, odd sizes, very large non-power-of-two sizes).
  - Explicit note: unaligned dimensions are aligned first, then mip chain is laid out.

- **Dependencies**
  - Parsed as C initializer data and included by `test-generated.cpp` (`miptests[]`).

- **Integration role**
  - Drives `Generated.Miptree2D` regression checks against `ail_make_miptree` + `ail_get_level_offset_B`.

- **Risks**
  - Manual golden data is brittle if layout policy intentionally changes.
  - High density of magic hex offsets makes review/debug difficult.
  - Fixed-length consumer buffer (`offsets[16]`) in harness requires `levels <= 16`.

- **Study notes**
  - Offsets strongly suggest page/tile quantization boundaries and format-dependent block sizing.
  - Many near-boundary width cases validate step-function behavior in alignment logic.

---

### `sources/graphics/mesa/src/asahi/layout/tests/test-generated.cpp`

- **Purpose**
  - Bulk, data-driven conformance tests for Asahi texture layout: allocation size, mip offsets, and MSAA metadata placement.

- **Important symbols/configuration**
  - Structs:
    - `sizetest` (`format,width,height,depth,levels,size`)
    - `miptest` (`format,width,height,levels,offsets[16]`)
    - `msaatest` (`...samples,is_compressed,meta_offset,size`)
  - Data sources via `#include` of generated `.txt` tables: `comp-twiddled`, `uncomp-twiddled`, `miptree`, `msaa`.
  - Tests:
    - `Generated.CompTwiddled`
    - `Generated.UncompTwiddled`
    - `Generated.Miptree2D`
    - `Generated.MSAA`

- **Dependencies**
  - `gtest`, `layout.h`, plus utility symbols exposed transitively (`ARRAY_SIZE`, `util_format_short_name`, AIL APIs).

- **Integration role**
  - Main regression gate for layout ABI compatibility with extracted Metal behavior.

- **Risks**
  - `miptest.offsets` hard cap of 16 levels; no explicit guard for oversized input.
  - Golden tests can fail noisily after legitimate algorithm refactors.
  - Coverage quality depends on freshness/completeness of external dump-derived data.

- **Study notes**
  - Error messages include dimensional/context info and signed “off by” deltas, useful for triaging alignment vs size regressions.

---

### `sources/graphics/mesa/src/asahi/layout/tests/test-layout.cpp`

- **Purpose**
  - Handwritten targeted tests for specific layout invariants not just covered by generated tables.

- **Important symbols/configuration**
  - Scenarios:
    - Cubemap sizing/rounding (`depth_px = 6`)
    - Linear tiling buffer smoke test (`AIL_TILING_LINEAR`)
    - Full vs partial mip-level requests producing same full allocation footprint
    - 2D array vs 3D mipmapped-Z behavior (`mipmapped_z = true`)
  - Verifies `layer_stride_B`, `size_B`, `level_offsets_B`, `page_aligned_layers`, sparse bookkeeping (`sparse_folios_per_layer`, `sparse_table_size_B`).

- **Dependencies**
  - `gtest`, `layout.h`, macros like `ALIGN_POT`, constants like `AIL_CACHELINE`.

- **Integration role**
  - Protects core invariants and corner semantics that can regress independently of large vector files.

- **Risks**
  - Many hardcoded expected hex constants; failures can be hard to interpret without layout internals.
  - Architecture/policy-specific assumptions (page alignment/sparse behavior) may need synchronized updates with backend changes.

- **Study notes**
  - Confirms allocator reserves full sparse footprint even when `levels` is a subset (`SomeMipLevels`).

---

### `sources/graphics/mesa/src/asahi/layout/tests/test-twiddling.cpp`

- **Purpose**
  - Validates production twiddle/de-twiddle routines (`ail_tile`, `ail_detile`) against a clear reference implementation.

- **Important symbols/configuration**
  - Reference logic:
    - `z_order(x,y)` bit-interleave (Morton order)
    - `tiled_offset_el(...)` computes tile-row/col + in-tile Morton offset
    - `ref_access_tiled(...)` performs canonical copy path and boundary checks
  - Harness:
    - `test(...)` runs store or load path
    - `test_ldst(...)` runs both directions
  - Coverage spans uncompressed and block-compressed formats (ETC/DXT/ASTC), full and partial regions, packed/unpacked linear strides.

- **Dependencies**
  - `layout.h`, `util/format/u_format.h`, `gtest`, C runtime (`calloc`, `memcpy`, `memcmp`, `free`).

- **Integration role**
  - Functional equivalence check between optimized GPU-layout access code and readable spec-like reference code.

- **Risks**
  - Reference and implementation share foundational assumptions (tile/block math), so shared conceptual bugs may evade detection.
  - Tests assume block-aligned regions for compressed formats; misalignment paths are not exercised here.
  - Buffers are over-allocated via `calloc(bpp, size)` style; safe but can mask size-discipline issues.

- **Study notes**
  - Extra assertion against `ail_get_twiddled_block_B` at tile boundaries provides a targeted cross-check of address helper correctness.

