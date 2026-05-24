# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/n-resize.cur

Source group: `group-011697-5d55767c26df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/move.cur`

- **Purpose**: Windows `.cur` test asset for the “move” pointer, with multiple resolutions for scale-dependent cursor selection.
- **Important symbols/configuration**:
  - CUR header: `reserved=0`, `type=2 (cursor)`, `count=5`.
  - 5 image entries: `24, 32, 48, 64, 96` px.
  - Hotspots by size: `11x10`, `15x14`, `23x21`, `31x28`, `46x42` (largest is `96x96`).
  - Each image payload starts with `BITMAPINFOHEADER` (`biSize=40`, `bpp=32`, `compression=0`), with `biHeight = 2 * logical_height` (XOR + AND mask convention in CUR/ICO DIB storage).
- **Dependencies**: Consumed by cursor/theme loading paths that parse Windows CUR resources; no code symbols in this file itself.
- **Integration role**: Regression fixture for cursor decoding/rendering and hotspot correctness across multiple DPI buckets.
- **Risks**:
  - Hotspot regressions if conversion/import tools alter per-size hotspot table.
  - DIB interpretation issues (AND-mask handling, doubled height semantics).
- **Study notes**:
  - File length `73574`; image table offsets/sizes are internally consistent.
  - Structurally matches typical uncompressed multi-image CUR layout.

---

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/n-resize`

- **Purpose**: Xcursor-format test asset for north-resize pointer in X11 cursor stack.
- **Important symbols/configuration**:
  - Magic/header: `Xcur`, header size `16`, version `0x00010000`, `ntoc=5`.
  - TOC entries all type `0xfffd0002` (image chunks), subtypes `24/32/48/64/96` (nominal sizes).
  - Per-image chunk (`header=36`, `ver=1`), all with `delay=50`.
  - Hotspots by size: `13x6`, `17x7`, `25x11`, `33x14`, `49x21`.
- **Dependencies**: Xcursor loader/parser in test/runtime stack.
- **Integration role**: Format-native (Xcursor) counterpart fixture for scale/hotspot behavior in X11 cursor handling.
- **Risks**:
  - Off-by-one hotspot drift relative to paired `.cur` asset (`n-resize.cur` hotspots are consistently `-1,-1` vs this file).
  - Some tools may treat non-zero `delay` as animation metadata even when used as size variants.
- **Study notes**:
  - File length `69120`.
  - Organization is clean, one image chunk per nominal size.

---

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/n-resize.cur`

- **Purpose**: Windows `.cur` version of north-resize cursor, parallel to the Xcursor `n-resize` fixture.
- **Important symbols/configuration**:
  - CUR header: `reserved=0`, `type=2`, `count=5`.
  - Sizes: `24, 32, 48, 64, 96`.
  - Hotspots by size: `12x5`, `16x6`, `24x10`, `32x13`, `48x20`.
  - DIB payloads: `BITMAPINFOHEADER(40)`, `32bpp`, uncompressed, `biHeight=2*h`.
- **Dependencies**: Windows CUR/ICO decoding path used by tests/tools.
- **Integration role**: Cross-format parity fixture with Xcursor `n-resize`, validating import/render/hotspot consistency.
- **Risks**:
  - Cross-format hotspot mismatch with `n-resize` (Xcursor) can cause visible click-target offset if parity is assumed.
  - Standard CUR pitfalls: alpha-vs-AND-mask precedence differences across decoders.
- **Study notes**:
  - Same overall byte size and image block sizing pattern as `move.cur` (`73574` total; same per-size blob lengths), but different pixel art + hotspots.

