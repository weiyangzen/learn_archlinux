# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/ew-resize.cur

Source group: `group-011694-9876ad6b40af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/ew-resize`

- **Purpose**: Xcursor-format test asset for the `ew-resize` cursor shape in Mutter’s test theme tree.
- **Important symbols/configuration**:
  - Magic/header: `Xcur`, header size `0x10`, TOC count `5`.
  - TOC image subtypes (nominal sizes): `24, 32, 48, 64, 96`.
  - First image chunk shows `width=24`, `height=24`, hotspot `x=12`, `y=12` (centered), delay field `50` ms.
  - File size: `69120` bytes.
- **Dependencies**: Parsed by libXcursor/X11 cursor loaders; depends on cursor-name lookup (`ew-resize`) in theme `cursors/`.
- **Integration role**: Serves as canonical Linux/Xcursor fixture for resize-pointer behavior (size selection + hotspot correctness) in tests.
- **Risks**:
  - Binary blob is hard to review; accidental corruption is difficult to catch in code review.
  - Hotspot mismatch vs other platform formats (e.g., `.cur`) could cause cross-backend behavior drift.
- **Study notes**:
  - `type=0xfffd0002` entries indicate image chunks.
  - Multi-size packing is explicit via TOC subtype values, not inferred from filenames.

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/ew-resize.cur`

- **Purpose**: Windows `.cur` equivalent fixture for the same `ew-resize` cursor, likely for cross-format/cross-platform test coverage.
- **Important symbols/configuration**:
  - CUR header: `reserved=0`, `type=2`, `count=5` images.
  - Directory entries include sizes `96, 64, 48, 32, 24`.
  - Hotspots from entries:
    - `96x96`: `(47,44)`
    - `64x64`: `(31,29)`
    - `48x48`: `(23,22)`
    - `32x32`: `(15,14)`
    - `24x24`: `(11,11)`
  - File size: `73574` bytes.
- **Dependencies**: Consumed by `.cur` reader paths (Windows cursor format parsing, DIB mask/color decoding).
- **Integration role**: Acts as format-parity fixture alongside Xcursor asset for validating hotspot and sizing consistency.
- **Risks**:
  - Different hotspot coordinates from the Xcursor file are intentional or historical; if unintended, this creates backend-specific pointer offsets.
  - CUR internals (XOR/AND mask semantics) can be fragile across decoders.
- **Study notes**:
  - Directory table gives all critical metadata without full pixel decode.
  - Best quick integrity check is CUR entry count/sizes/hotspots/offset monotonicity.

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/grab`

- **Purpose**: Xcursor-format test asset for the `grab` cursor shape.
- **Important symbols/configuration**:
  - Same Xcursor container pattern as above: `Xcur`, TOC count `5`, nominal sizes `24/32/48/64/96`.
  - First image chunk has `24x24` with hotspot `x=11`, `y=2` (near top area of glyph), delay `50` ms.
  - File size: `69120` bytes.
- **Dependencies**: libXcursor cursor-theme resolution and image chunk parsing.
- **Integration role**: Fixture for pointer-grab visual semantics; hotspot location is especially important for perceived click/drag precision.
- **Risks**:
  - Hotspot is non-central; small accidental edits can materially change UX while remaining visually subtle.
  - Binary-only diffs hinder intent review.
- **Study notes**:
  - Structurally mirrors `ew-resize`, so differences are mostly pixel data + hotspot.
  - Useful comparison target when debugging hotspot-related regressions.

**Reference used for format interpretation**:  
- Xcursor file format/man page: https://www.x.org/archive/X11R7.5/doc/man/man3/Xcursor.3.html

