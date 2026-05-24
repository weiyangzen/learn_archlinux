### Chunk Notes: `sources/graphics/mesa/src/asahi/layout/tests/msaa.txt` (chunk-bfafa9c3849f-00003-of-00005)

**Purpose**
- This chunk is part of a generated MSAA golden-data table used by Asahi layout tests.
- Each row encodes expected layout outcomes for one texture configuration, so `ail_make_miptree()` results can be regression-checked.

**Important symbols / configuration (confirmed from test harness)**
- Row schema matches `struct msaatest` in `test-generated.cpp`:
  - `format, width, height, depth, levels, samples, is_compressed, meta_offset, size`
- In test execution:
  - `width/height/depth/levels/samples/format/is_compressed` are fed into `ail_layout`.
  - Expected `size_B` is always checked.
  - Expected `metadata_offset_B` is checked only when `is_compressed == true`.

**What this chunk specifically covers**
- Large sweep of `PIPE_FORMAT_R32G32B32A32_FLOAT` cases across many boundary dimensions (`...7,8,9,15,16,17,...,4095,4096,4097`) with `samples` 2/4 and `depth` 1/2.
- Later transitions into `PIPE_FORMAT_R8G8B8A8_UNORM` and continues similar boundary sweeps.
- Strong emphasis on power-of-two and `N±1` values, indicating deliberate stress of tile/page/compression thresholds.

**Observed patterns (from this chunk only)**
- `meta_offset` is `0x0` when `is_compressed == 0`; nonzero when `is_compressed == 1`.
- `size` scales predictably with MSAA/depth combinations (e.g., 4x vs 2x, depth 2 vs 1 roughly doubling in many regions).
- Clear step changes at boundary sizes (`8/16/32/.../4096/4097`), implying layout mode/packing transitions.
- For many compressed rows, `meta_offset < size` and both align to coarse granularities, consistent with a metadata region living inside total allocation.

**Dependencies and integration role**
- Primary consumer: `sources/graphics/mesa/src/asahi/layout/tests/test-generated.cpp` (`TEST(Generated, MSAA)`).
- Indirect dependency: Asahi layout engine (`layout.h` / `ail_make_miptree`) that computes `size_B` and `metadata_offset_B`.
- Repository role: golden oracle data for regression detection when layout/compression logic changes.

**Risks / maintenance concerns**
- High brittleness: small allocator/tile/compression policy changes can invalidate many rows.
- Low readability/manual auditability due to table size and density.
- Chunk is partial; local anomalies are hard to classify without neighboring chunks or generator context.
- `is_compressed` here is a layout/compression-mode flag in this test context, not necessarily file-format block compression; misreading this can cause wrong analysis.

**Study notes**
- For debugging failures, pivot on boundary rows (`N`, `N+1`) where transitions occur.
- Compare paired rows (`samples=2` vs `4`, `depth=1` vs `2`) to isolate scaling bugs vs threshold bugs.
- Use `meta_offset==0` vs nonzero splits to quickly separate compressed-path vs uncompressed-path regressions in `ail_make_miptree()`.
