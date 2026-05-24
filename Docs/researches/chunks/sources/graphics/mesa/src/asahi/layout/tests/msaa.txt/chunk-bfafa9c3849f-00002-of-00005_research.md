## CHUNK: `sources/graphics/mesa/src/asahi/layout/tests/msaa.txt` (bytes 262144–524288)

### Purpose
This chunk is a large generated fixture table for **MSAA layout regression tests** in Asahi Mesa.  
Each row is consumed by `tests/test-generated.cpp` (`msaatest`) and validates `ail_make_miptree()` output for:
- total allocation size (`size_B`)
- compression metadata start (`metadata_offset_B`, only when compressed flag is true)

### Row schema in this chunk
From `test-generated.cpp`, rows map to:
`{ format, width, height, depth, levels, samples, is_compressed, meta_offset, size }`

### Important symbols/configuration reflected here
- `PIPE_FORMAT_R16G16B16A16_UNORM` and `PIPE_FORMAT_R32G32B32A32_FLOAT` dominate this slice.
- `samples` values shown are mainly `2` and `4`.
- `is_compressed` toggles both behavior and expectations:
  - `0`: metadata offset often `0x0` (ignored by test)
  - `1`: explicit `meta_offset` expected and asserted
- Dimensions sweep power-of-two boundaries and near-boundaries (`...1023/1024/1025...`, `...2047/2048/2049...`, etc.), which is critical for tile/padding edge behavior.

### Dependencies and integration role
- Included directly into `static struct msaatest msaatests[]` in `test-generated.cpp`.
- `TEST(Generated, MSAA)` constructs `struct ail_layout` from each row and calls `ail_make_miptree()`.
- This data therefore regression-locks behavior in:
  - `ail_initialize_gpu_tiled`
  - `ail_initialize_compression`
  - page/tile alignment logic in `layout.c/layout.h`.

### Observed invariants/patterns in this chunk
- Size scaling is generally monotonic with width/height and doubles predictably with sample count increase (`2 -> 4`) for same other params.
- Boundary-crossing widths/heights (`N`, `N+1`) often produce noticeable jumps, consistent with POT/tile alignment logic.
- For compressed cases, `meta_offset` tracks post-color-buffer placement and grows in step with main surface allocation.
- For uncompressed entries, meta fields remain present but operationally irrelevant in assertions.

### Risks / maintenance concerns
- Extremely large static oracle: easy to silently desync if layout rules evolve but fixture regeneration is incomplete.
- Text fixture format has no self-describing header; column-order mistakes are catastrophic and hard to spot by eye.
- Boundary-heavy data is good for coverage but difficult to manually audit; accidental truncation/reordering is a realistic risk.
- This chunk only verifies **size and metadata offset**; it does **not** verify per-level offsets/strides for MSAA here.

### Study notes
- Treat this file as generated ground truth from hardware traces (per comments in test harness), not hand-maintained logic.
- When debugging MSAA regressions:
  1. Reproduce failing row in `TEST(Generated, MSAA)`.
  2. Compare computed `size_B`/`metadata_offset_B` against this table.
  3. Inspect `ail_get_block_size_B`, POT transitions, and compression allocation path in `layout.c`.
- Pay special attention to transitions at 16/32/64/128... and ±1 around powers of two, since this chunk heavily targets those cliffs.
