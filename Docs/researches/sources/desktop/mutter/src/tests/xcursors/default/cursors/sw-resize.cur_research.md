# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/sw-resize.cur

Source group: `group-011705-a183e6b561dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/se-resize.cur`
- **Purpose:** Windows `.cur` fixture for the `se-resize` cursor in Mutter’s `xcursors/default/cursors` test theme.
- **Important symbols/configuration:** CUR header `reserved=0, type=2 (cursor), count=5`; image set is `96, 64, 48, 32, 24` px; hotspots are `(56,56), (37,37), (28,28), (18,18), (14,14)`.
- **Payload format details:** Each image uses BITMAPINFOHEADER (`size=40`), `planes=1`, `bpp=32`, `compression=0` (BI_RGB), with DIB height doubled (XOR+AND mask layout), e.g. `96x192`.
- **Dependencies:** Parsed by CUR/ICO loaders (Windows cursor format semantics) and whatever Mutter test code consumes these fixtures.
- **Integration role:** Acts as a binary ground-truth asset for resize-cursor rendering/parsing behavior in tests (including hotspot correctness across sizes).
- **Risks:** Hotspot drift or accidental re-encoding can silently break pointer hit precision; binary fixtures are hard to review in diffs and easy to corrupt.

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/sw-resize`
- **Purpose:** Xcursor-format fixture (`X11 cursor`) for `sw-resize`.
- **Important symbols/configuration:** Magic `Xcur`; header `version=0x00010000`; `ntoc=5`; TOC entries all `type=0xfffd0002` (`XCURSOR_IMAGE_TYPE`) with subtypes `24, 32, 48, 64, 96`.
- **Image metadata:** Per-size chunks (`header=36`, `version=1`) with hotspots `(10,15), (13,19), (19,29), (25,38), (37,57)` and `delay=50` for each chunk.
- **Dependencies:** Xcursor file format (`Xcursor.h` constants/struct rules), X11/libXcursor-compatible loaders, Mutter test harness expecting theme-name lookup by filename.
- **Integration role:** Linux/X11-side canonical fixture for `sw-resize`, used to validate size selection and hotspot interpretation in cursor-theme tests.
- **Risks:** If delay fields are interpreted as animation-relevant in some paths, behavior could diverge; hotspot mismatch vs `.cur` companion can expose cross-format inconsistencies.

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/sw-resize.cur`
- **Purpose:** Windows `.cur` companion fixture for `sw-resize` (same logical cursor name as Xcursor file above).
- **Important symbols/configuration:** CUR header `reserved=0, type=2, count=5`; sizes `96, 64, 48, 32, 24`; hotspots `(36,56), (24,37), (18,28), (12,18), (9,14)`.
- **Payload format details:** Same encoding profile as `se-resize.cur`: 32-bit BI_RGB DIB blocks, BITMAPINFOHEADER size 40, doubled DIB height for mask-bearing cursor bitmaps.
- **Dependencies:** CUR decoders and Mutter’s fixture-loading test path for default cursor theme assets.
- **Integration role:** Cross-format test coverage for `sw-resize`, enabling comparison between Xcursor (`sw-resize`) and CUR (`sw-resize.cur`) interpretations.
- **Risks:** Format-pair divergence (especially hotspots and edge alpha) can cause backend-specific cursor offsets; binary-only changes are difficult to audit without tooling.

**Study notes**
- Quick structural checks used: `file`, `xxd`, and small header parsers.
- Useful anchors for Xcursor semantics: `/usr/include/X11/Xcursor/Xcursor.h` (`XCURSOR_IMAGE_TYPE`, TOC/chunk/header definitions).

