## `sources/desktop/plasma-workspace/kcms/users/avatars/photos/Astronaut.png` (chunk 1/3)

- **Purpose**: Static avatar image asset used by Plasma Users KCM (`kcms/users/avatars/photos`) as a selectable profile photo.
- **Key binary metadata seen in this chunk**:
  - PNG signature is valid.
  - `IHDR`: `512x512`, `8-bit`, color type `2` (RGB, no alpha channel in base format).
  - Color-management chunks are present: `gAMA`, `iCCP` (`sRGB IEC61966-2.1`), and `cHRM`.
  - `pHYs` exists (pixel density metadata set; typical print/display DPI hint).
  - Large `IDAT` compressed payload begins here.
- **Dependencies**: Any PNG decoder in the stack (Qt image plugins/libpng via Qt) plus display paths in Plasma avatar UI; no code-level symbol dependencies inside this file.
- **Integration role**: Data-only resource bundled with other default avatar photos; consumed at runtime by avatar picker and possibly cached/scaled by Qt/KDE image pipeline.
- **Risks / maintenance concerns**:
  - Binary assets create noisy diffs and weak reviewability.
  - ICC/gamma/chromaticity metadata can cause renderer differences across platforms.
  - If file is larger than needed, it impacts package size/startup I/O.
  - No source/provenance/license metadata is visible inside the PNG itself.
- **Study notes for remaining chunks**:
  - Confirm full PNG structure ends with a valid `IEND`.
  - Check total file size and whether recompression/optimization is worthwhile.
  - Verify visual consistency against other avatar assets (style, color profile behavior, scaling quality).
