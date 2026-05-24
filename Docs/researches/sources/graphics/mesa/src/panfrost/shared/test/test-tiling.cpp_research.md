# Research: sources/graphics/mesa/src/panfrost/shared/test/test-tiling.cpp

Source group: `group-021746-8d31b69a0d8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/panfrost/shared/test/test-tiling.cpp`

**Purpose**
- Validates Panfrost tiled image load/store routines against a clear reference implementation.
- Acts as a regression suite for `pan_store_tiled_image` and `pan_load_tiled_image` across many pixel/block formats and region shapes.

**Important symbols and configuration**
- `u_order(x, y)`: Reference U-interleaved index mapping inside a tile (`x,y < 16`), built from `(x ^ y)` and `y` bit lanes.
- `tiled_offset(...)`: Computes byte offset for tiled memory using tile coordinates, index-in-tile, stride, and block size.
- `linear_offset(...)`: Computes byte offset for linear memory.
- `ref_access_tiled(...)`: Canonical copy path between linear and tiled layouts, format-aware via `util_format_description`.
- `test(...)`: Harness that allocates buffers, runs production path (`pan_store_tiled_image` or `pan_load_tiled_image`), runs reference path, then `memcmp`s.
- `test_ldst(...)`: Runs both store and load directions for same case.
- Configuration choices:
- Tile size rule: `4` when `desc->block.width > 1` (compressed/block formats), otherwise `16`.
- Test path always uses `PAN_INTERLEAVE_NONE`.
- Stride variants include tightly packed and deliberately unpacked (`369 * bpp`) cases.

**Dependencies**
- Panfrost shared tiling API: `pan_tiling.h` (`pan_store_tiled_image`, `pan_load_tiled_image`).
- Gallium/util format helpers and `pipe_format` enums (`util_format_description`, `util_format_get_blocksize`, `util_format_is_compressed`).
- Alignment macro: `ALIGN_POT`.
- GoogleTest: `TEST`, `EXPECT_EQ`.
- C runtime memory ops: `calloc`, `free`, `memcpy`, `memcmp`, plus `assert`.

**Integration role**
- Sits in driver test coverage to ensure optimized production tiling logic matches a readable, spec-like reference.
- Covers:
- Multiple bpp uncompressed formats (8..128-bit).
- Unpacked linear strides.
- Partial region access (`rx, ry, rw, rh`).
- Compressed families: ETC, DXT, ASTC (including partial block-aligned regions).

**Risks and coverage gaps**
- Compressed tests explicitly assume block alignment; non-aligned compressed regions are not exercised.
- Only `PAN_INTERLEAVE_NONE` is tested; other interleave modes are unvalidated here.
- No explicit out-of-bounds/invalid-parameter behavior tests.
- `u_order` safety depends on `assert`; invalid inputs in release builds would not be guarded by this test.
- Typo in test name `RegulatFormats` (cosmetic, but may hinder discoverability).

**Study notes**
- Good file to understand Panfrost tiling semantics from first principles before reading optimized implementation.
- The verification strategy is direct byte equivalence rather than property checks, making failures precise but potentially large.
- `tiled_stride = tiled_width * tile_height * bpp` and `tiled_width/height` aligned to 16 are central assumptions for test buffer layout.

