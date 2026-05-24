# Research: sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop/src2-mask.xbm

Source group: `group-016243-707dce22574c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop/dst1.png`
- **Purpose**: Destination pixmap fixture for the `drawPixmap_rop` dataset (named by generator comments), used as pre-draw background state.
- **Important symbols/configuration**: PNG `IHDR` indicates `32x48`, RGB, non-interlaced. SHA-256: `bbeef2e11b742f1d6da18feaa70013cee8741fd22d241187aa48c414415bcd27`.
- **Dependencies**: Qt PNG IO support; loaded as test data via CMake glob (`drawPixmap_rop/*`).
- **Integration role**: Produced by `utils/createImages/main.cpp` in the block marked “input for `tst_QPainter::drawPixmap_rop()`”.
- **Risks**: If regenerated with different Qt raster behavior, bitwise image comparisons may fail; color band layout is sensitive to legacy painting behavior.
- **Study notes**: Treat as canonical baseline image; keep hash/dimensions in notes for fixture drift checks.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop/dst2.png`
- **Purpose**: Second destination fixture variant for the same `drawPixmap_rop` input set.
- **Important symbols/configuration**: Same file characteristics as `dst1.png` (`32x48`, RGB). SHA-256 is identical to `dst1.png`: `bbeef2e...bcd27`.
- **Dependencies**: Same as `dst1.png` (Qt PNG loader + CMake testdata packaging).
- **Integration role**: Emitted separately by generator (`dst2.save(...)`) to support multi-destination test scenarios.
- **Risks**: Duplicate content can reduce effective coverage if a test expects distinct destinations; may be intentional historical artifact.
- **Study notes**: Confirm in consuming test logic whether `dst1`/`dst2` are meant to diverge by operation sequence rather than initial pixels.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop/dst3.png`
- **Purpose**: Alternate destination fixture with different geometry for size-mismatch/clip-path raster-op cases.
- **Important symbols/configuration**: PNG `32x32`, RGB. SHA-256: `ed76b9a65d64fa8fa34f81a991c0522ef47ca15aedb90131ee7c730082c019b5`.
- **Dependencies**: Qt PNG IO; included via CMake `drawPixmap_rop/*`.
- **Integration role**: Same fixture family; likely paired with `src3.xbm` (both `32x32`) in operation variants.
- **Risks**: Dimension mismatch relative to `dst1`/`dst2` and `src2*` can expose backend-specific clipping differences.
- **Study notes**: Keep explicit dimension pairing matrix when reviewing failures (`32x48` vs `32x32` paths).

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop/src1.xbm`
- **Purpose**: Binary source bitmap fixture for ROP drawPixmap tests.
- **Important symbols/configuration**: `#define src1_width 32`, `#define src1_height 32`, `static char src1_bits[]`. Data is two large regions (`0xff...` then `0x00...`), i.e., a strong top/bottom polarity pattern.
- **Dependencies**: XBM parser semantics (1-bit, LSB-first per byte) and Qt `QBitmap` conversion rules.
- **Integration role**: Generated from `createSrcBitmap(32, 0)` and saved as `src1.xbm`.
- **Risks**: XBM polarity and coordinate interpretation are easy to misread when porting; tooling that rewrites XBM can silently flip expected visual meaning.
- **Study notes**: Use this as the simplest “unmasked binary source” reference when debugging ROP truth-table behavior.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop/src2-mask.xbm`
- **Purpose**: Explicit mask fixture paired with `src2.xbm` to define transparency/active region.
- **Important symbols/configuration**: `32x48`, symbol name still `src2_bits[]` (mask file reuses base naming). Data pattern is mostly `0x00` in upper region and `0xff` in lower region, matching generator logic that paints mask rect starting at y=16.
- **Dependencies**: Qt bitmap mask semantics (`QBitmap::setMask`) and XBM loading.
- **Integration role**: Generated via `src2.mask()->save(...)`; controls where `src2` contributes during raster ops.
- **Risks**: Off-by-one mask rectangle behavior across Qt versions/backends can alter edge rows; symbol-name reuse (`src2_bits`) can confuse manual parsers.
- **Study notes**: Always inspect `src2.xbm` together with this mask; interpreting `src2` alone is incomplete.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop/src2.xbm`
- **Purpose**: Complex source bitmap fixture (larger and masked) for more realistic/edge-case ROP coverage.
- **Important symbols/configuration**: `#define src2_width 32`, `#define src2_height 48`, `static char src2_bits[]`; mixed nontrivial byte pattern plus long `0xff`/`0x00` runs. SHA-256: `c001f2a8c053c6a9c84edcf66b360fc440df6b21f612f2c17865b083c9cf9052`.
- **Dependencies**: XBM loader, `QBitmap` mask application with companion `src2-mask.xbm`.
- **Integration role**: Generated through vertical transforms and resize steps before mask attachment in `createImages/main.cpp`.
- **Risks**: Legacy transform path (`xForm(QWMatrix...)`) may be hard to reproduce exactly on modern codepaths; regenerating can cause subtle binary diffs.
- **Study notes**: Treat this as the highest-risk fixture for nondeterminism; preserve raw bytes/hashes in regression tracking.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawPixmap_rop/src3.xbm`
- **Purpose**: Third source bitmap variant, likely inverse-polarity counterpart to `src1.xbm`.
- **Important symbols/configuration**: `32x32`, `static char src3_bits[]`; data starts with long `0x00` region then `0xff` region (opposite ordering from `src1`).
- **Dependencies**: XBM parser + Qt bitmap interpretation.
- **Integration role**: Generated from vertically transformed `createSrcBitmap(32, 0)` (`xForm`), giving a flipped binary pattern.
- **Risks**: If vertical orientation assumptions change, expected ROP outputs can invert by half-image bands.
- **Study notes**: Useful for validating that raster-op logic respects source orientation, not just bit density.

**Cross-file certainty note**: In this checkout, direct runtime references to these exact filenames were not found in `tst_qpainter.cpp`, but they are explicitly marked as inputs in `utils/createImages/main.cpp` and are packaged into test data by `qpainter/CMakeLists.txt` (`drawPixmap_rop/*`).

