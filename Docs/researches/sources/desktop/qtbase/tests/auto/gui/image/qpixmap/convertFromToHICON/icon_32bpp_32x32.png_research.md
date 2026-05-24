# Research: sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromToHICON/icon_32bpp_32x32.png

Source group: `group-016172-9b64fd046b37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromToHICON/icon_32bpp_16x16.png`
- **Purpose**: 16x16 ground-truth image for `qpixmap` Win32 HICON round-trip tests (`toWinHICON` and `fromWinHICON`).
- **Important data/config**: PNG IHDR = `16x16`, `8-bit`, color type `6` (RGBA), non-interlaced.
- **Dependencies**: Used with `qt_pixmapToWinHICON`, `qt_pixmapFromWinHICON`, `DrawIconEx`, and fuzzy compare logic in `tst_qpixmap.cpp` (`fuzz=1`).
- **Integration role**: Matched by filename contract `icon_32bpp_<WxH>.png` from base `icon_32bpp` in test rows (`16x16` row).
- **Risks**: Any pixel-level rewrite/compression change can break expected output tolerance and create Windows-only regressions.
- **Study notes**: Treat as canonical binary fixture; validate via header/chunk checks, not visual edits.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromToHICON/icon_32bpp_256x256.png`
- **Purpose**: High-resolution RGBA reference for `32bpp_256x256` test row.
- **Important data/config**: PNG IHDR = `256x256`, `8-bit RGBA` (color type `6`), non-interlaced.
- **Dependencies**: Exercises large-icon code path in Win icon conversion and rasterization.
- **Integration role**: Loaded as expected image when row width/height is `256`; compared against converted HICON bitmap.
- **Risks**: Larger asset increases chance of subtle premultiply/alpha drift; still constrained by per-pixel fuzz comparison.
- **Study notes**: Keep dimensions and alpha semantics unchanged; this is the only 256 fixture in this group.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromToHICON/icon_32bpp_32x32.png`
- **Purpose**: Mid-size RGBA reference for 32bpp icon conversion tests.
- **Important data/config**: PNG IHDR = `32x32`, `8-bit RGBA`, non-interlaced.
- **Dependencies**: Same Win32/Qt conversion pipeline as other 32bpp fixtures.
- **Integration role**: Target expected image for `32bpp_32x32` row.
- **Risks**: Asset drift can hide or introduce conversion bugs if changed together with `.ico` source.
- **Study notes**: Useful baseline for debugging differences not visible at 16x16 but smaller than 256x256.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromToHICON/icon_32bpp_48x48.png`
- **Purpose**: 48x48 RGBA reference for non-standard desktop icon size path.
- **Important data/config**: PNG IHDR = `48x48`, `8-bit RGBA`, non-interlaced.
- **Dependencies**: Validates conversion behavior at a size commonly present in multi-image ICOs.
- **Integration role**: Expected image for `32bpp_48x48` row.
- **Risks**: Intermediate-size scaling/selection bugs may appear here before 256x256.
- **Study notes**: Keep as fixed fixture for cross-size regression triangulation (16/32/48/256).

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromToHICON/icon_8bpp.ico`
- **Purpose**: Windows `.ico` source fixture for `fromWinHICON` 8bpp tests.
- **Important data/config**: ICO header shows 3 images: `16x16`, `32x32`, `48x48`; `planes=1`, `bitcount=8` for each entry; offsets/sizes encoded in directory.
- **Dependencies**: Loaded with WinAPI `LoadImage(..., IMAGE_ICON, width, height, LR_LOADFROMFILE)` then passed to `qt_pixmapFromWinHICON`.
- **Integration role**: Supplies actual HICON handles; PNG siblings are expected outputs.
- **Risks**: ICO directory corruption (entry order, offset, size, DIB/mask layout) will fail specific rows or silently load wrong subimage.
- **Study notes**: Binary-structure-sensitive asset; verify ICO directory bytes before/after any migration tooling.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromToHICON/icon_8bpp_16x16.png`
- **Purpose**: Expected image for 8bpp 16x16 icon conversion.
- **Important data/config**: PNG color type `3` (indexed), includes `PLTE` and `tRNS` chunks (palette + per-index transparency).
- **Dependencies**: Converted in test to `QImage::Format_ARGB32_Premultiplied` before fuzzy compare.
- **Integration role**: Reference for `icon_8bpp` base + `16x16` row.
- **Risks**: Palette index or `tRNS` edits can alter alpha edges without obvious visual change.
- **Study notes**: Important fixture for validating indexed-color + transparency handling in Windows icon path.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromToHICON/icon_8bpp_32x32.png`
- **Purpose**: Expected image for 8bpp 32x32 icon conversion.
- **Important data/config**: Indexed PNG (`8-bit colormap`) with `PLTE` + `tRNS`.
- **Dependencies**: Same compare pipeline as other rows after conversion to premultiplied ARGB.
- **Integration role**: Reference target for `8bpp_32x32`.
- **Risks**: Re-encoding palette PNGs can reorder palette/transparency entries and break deterministic comparison.
- **Study notes**: Good diagnostic fixture when 16x16 passes but larger indexed icon fails.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromToHICON/icon_8bpp_48x48.png`
- **Purpose**: Expected image for 8bpp 48x48 icon conversion.
- **Important data/config**: Indexed PNG (`48x48`, color type `3`) with palette/transparency chunks.
- **Dependencies**: Coupled to 48x48 entry in `icon_8bpp.ico` directory and WinAPI size selection.
- **Integration role**: Reference target for `8bpp_48x48`.
- **Risks**: 48x48 entry selection or AND-mask handling bugs can surface here even if smaller sizes pass.
- **Study notes**: Critical for coverage of larger indexed icon variant without 256x256 path.



