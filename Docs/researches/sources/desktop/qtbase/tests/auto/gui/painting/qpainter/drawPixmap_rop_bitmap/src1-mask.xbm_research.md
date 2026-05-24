# Research: sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/src1-mask.xbm

Source group: `group-016245-eb519d971fa5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/dst.xbm`
- **Purpose**: Destination bitmap fixture for `drawPixmap_rop_bitmap` painting tests; likely the initial target surface before ROP/masked blits.
- **Important symbols/config**:
  - `#define dst_width 8`
  - `#define dst_height 8`
  - `static char dst_bits[]` holds packed 1-bit pixel data.
- **Dependencies**: XBM-compatible loader/parser in Qt test code (via C-preprocessed bitmap symbols), plus `QPainter` raster-op test path.
- **Integration role**: Acts as the baseline “dst” pattern to validate pixel-exact effects of `drawPixmap` operations.
- **Risks/quirks**:
  - Uses `char` instead of `unsigned char`; signedness can be platform-dependent.
  - Bit ordering and scanline padding are format-sensitive; `8x8` image having many bytes implies generator-specific row padding expectations.
- **Study notes**: Confirm how the test reads XBM arrays (direct include vs file load) and how expected row stride is derived.

### `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/src1-mask.xbm`
- **Purpose**: Mask fixture for `src1`, controlling transparency/coverage in masked blit scenarios.
- **Important symbols/config**:
  - `#define src1_width 8`
  - `#define src1_height 8`
  - `static char src1_bits[]` (mask bits, 1-bit semantics).
- **Dependencies**: Same XBM ingestion path as other fixtures; coupled semantically to `src1.xbm`.
- **Integration role**: Provides stencil/mask behavior for tests checking masked raster operations and pixel inclusion/exclusion.
- **Risks/quirks**:
  - Name reuses `src1_bits` symbol (same as `src1.xbm`), so simultaneous inclusion in one translation unit would collide unless isolated by compile-unit or include strategy.
  - Mask polarity (`1`=draw vs `0`=draw) must match Qt’s expected mask convention.
- **Study notes**: Verify symbol collision avoidance in test build layout and confirm mask polarity in assertions.

### `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/src1.xbm`
- **Purpose**: Primary 8x8 source bitmap fixture used in ROP drawing tests.
- **Important symbols/config**:
  - `#define src1_width 8`
  - `#define src1_height 8`
  - `static char src1_bits[]` packed source pixels.
- **Dependencies**: XBM parser/loading and `QPainter::drawPixmap` test execution.
- **Integration role**: Works with `dst.xbm` and potentially `src1-mask.xbm` to validate source-only and masked-source raster behaviors.
- **Risks/quirks**:
  - Same symbol name as mask file (`src1_bits`) creates potential compile-time conflicts if co-included.
  - Encoded bytes are brittle fixtures; accidental regeneration can silently change expected ROP outcomes.
- **Study notes**: Track whether expected outputs are computed dynamically or checked against golden data; this affects maintainability of fixture edits.

### `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop_bitmap/src2.xbm`
- **Purpose**: Secondary small source bitmap (`4x4`) for additional coverage of size/stride-dependent ROP behavior.
- **Important symbols/config**:
  - `#define src2_width 4`
  - `#define src2_height 4`
  - `static char src2_bits[]`.
- **Dependencies**: Same XBM and painting test pipeline as other fixtures.
- **Integration role**: Adds non-8x8 geometry case, useful for clipping/alignment/stride edge checks in raster operations.
- **Risks/quirks**:
  - Small dimensions can expose off-by-one and alignment bugs differently than `8x8`.
  - Byte count again suggests padded storage; mismatched assumptions in loaders can corrupt expected pixel mapping.
- **Study notes**: Compare behavior of `src2` paths vs `src1` in the test to identify whether failures are geometry-specific or operator-specific.

