# Research: sources/desktop/qtbase/tests/auto/gui/painting/qpainter/utils/createImages/main.cpp

Source group: `group-016247-8af259d982ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/utils/createImages/main.cpp`

### Purpose
Utility generator for **golden input images** used by `tst_QPainter` raster-op (ROP) bitmap/pixmap tests.  
It creates deterministic `QBitmap`/`QPixmap` fixtures and writes them to sibling test-data directories (`drawLine_rop_bitmap`, `drawPixmap_rop_bitmap`, `drawPixmap_rop`).

### Important Symbols / Configuration
- `baseColor(int k, int intensity)`: maps 3-bit index `k` to RGB channel toggles at a given intensity.
- `createDestPixmap()`: builds a 32px-wide color grid across intensities and color combinations.
  - Constants: `colorbands = 3`, `intensities = 4`.
- `createDestBitmap()`: creates an 8x8 two-tone bitmap split into left/right regions using wide vertical lines.
- `createSrcBitmap(int size, int border)`:
  - Produces top-half `color1`, bottom-half `color0` source.
  - If `border > 0`, also creates/applies a mask so only inner area is visible.
  - Expects even `size` (`size2 = size/2` logic).
- `main(...)`: emits concrete fixture files with fixed names and formats (`XBM`, `PNG`) via `save()`.

### Dependencies
- Qt GUI painting stack:
  - `QApplication`, `QPainter`, `QPixmap`, `QBitmap`, `QColor`, `QPen`.
- Legacy transform API:
  - `QWMatrix`, `xForm(...)` (older API style; notable for porting/maintenance).
- Filesystem assumptions:
  - Relative output paths like `../../drawPixmap_rop/src2-mask.xbm`.

### Integration Role
- Not a runtime product component; this is a **test-data preparation tool**.
- Encodes exact fixture geometry/masking expected by QPainter ROP tests.
- Supports reproducibility of image-based assertions in auto tests.

### Risks / Fragility
- No `save()` result checks; silent failures possible if paths are wrong or unwritable.
- Relies on working directory/layout matching expected relative paths.
- Uses deprecated/legacy matrix API (`QWMatrix`/`xForm`), which may break or require adaptation in newer Qt branches.
- Pixel-exact fixture generation can be sensitive to backend/format nuances if ported.

### Study Notes
- The key testing dimension is interplay of:
  - binary source content (`color0`/`color1`),
  - optional source mask,
  - destination patterns (binary and color-grid),
  - vertical flips/resizes used to craft edge-case source shapes.
- `src2` path is especially instructive: flip -> resize taller -> flip back -> apply shifted mask, producing nontrivial masked alignment for ROP behavior coverage.

