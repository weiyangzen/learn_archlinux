# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/col-resize.cur

Source group: `group-011690-d3207db6eecd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/col-resize`
- **Purpose:** Binary Xcursor fixture for the `col-resize` shape in Mutter’s test cursor theme.
- **Important symbols/configuration:** `Xcur` magic, header size `0x10`, TOC count `5`, chunk type `0xfffd0002` (image), per-size subtypes `24/32/48/64/96`, chunk header length `0x24`, version `1`.
- **Per-image metadata (observed):**  
  `24x24 hot(12,12)`, `32x32 hot(16,15)`, `48x48 hot(24,23)`, `64x64 hot(32,30)`, `96x96 hot(48,45)`, delay field `50` ms on each image.
- **Dependencies:** Consumed by Xcursor-compatible loaders (libXcursor/Wayland cursor loaders) and Mutter test code that reads cursor-theme files.
- **Integration role:** Provides one raster frame per nominal size for scaling/selection/hotspot validation in cursor-theme tests.
- **Risks:** Binary blob (hard to review in diffs), hotspot off-by-one regressions are easy to introduce, and non-zero delay may confuse readers into assuming animation.
- **Study notes:** Offsets and sizes are internally consistent (`size^2*4 + 36` per chunk), indicating uncompressed ARGB image payloads.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/col-resize.cur`
- **Purpose:** Windows `.cur` variant of `col-resize`, likely for cross-format fixture coverage.
- **Important symbols/configuration:** `ICONDIR` (`reserved=0`, `type=2`, `count=5`), 5 directory entries with sizes `96/64/48/32/24`.
- **Per-entry metadata (observed):**  
  `96 hot(47,44)`, `64 hot(31,29)`, `48 hot(23,22)`, `32 hot(15,14)`, `24 hot(11,11)` with valid data offsets and lengths.  
  First image starts with `BITMAPINFOHEADER` (`0x28`), `96x192`, `32bpp` (height doubled, typical CUR+DIB layout).
- **Dependencies:** Windows cursor resource parsing semantics (CUR/ICO-style structures); any Mutter test helper that reads `.cur`.
- **Integration role:** Complements Xcursor fixture to test format handling and hotspot preservation across cursor file types.
- **Risks:** Hotspots do not exactly match the Xcursor file’s centers; cross-format assertions can fail if tests assume identical coordinates.
- **Study notes:** File layout is coherent end-to-end (last image ends exactly at file size), so this appears intentionally authored, not truncated/corrupt.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/context-menu`
- **Purpose:** Binary Xcursor fixture for the `context-menu` shape in the same test theme.
- **Important symbols/configuration:** Same Xcursor container structure as `col-resize` (`Xcur`, TOC=5, image chunks `0xfffd0002`, sizes `24/32/48/64/96`, version `1`, delay `50`).
- **Per-image metadata (observed):**  
  `24x24 hot(3,1)`, `32x32 hot(4,1)`, `48x48 hot(6,1)`, `64x64 hot(8,2)`, `96x96 hot(12,4)`; hotspot intentionally near top-left (menu-anchor style).
- **Dependencies:** Xcursor loaders and Mutter test code selecting cursor images by nominal size.
- **Integration role:** Tests non-centered hotspot behavior and multi-size cursor selection for a different pointer semantic than resize cursors.
- **Risks:** Binary-only artifact; accidental hotspot edits are difficult to detect without explicit metadata checks.
- **Study notes:** Same total size as `col-resize` (`69120` bytes) and same chunk geometry pattern; only pixel data/hotspots differ.

