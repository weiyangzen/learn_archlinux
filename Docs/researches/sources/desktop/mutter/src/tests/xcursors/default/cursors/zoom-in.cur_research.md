# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/zoom-in.cur

Source group: `group-011708-d1e5188e80e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/zoom-in`
- **Purpose**: Binary Xcursor fixture for the `zoom-in` cursor in Mutter’s test theme data.
- **Important symbols/configuration**:
  - Magic `Xcur` (Xcursor container).
  - TOC shows image chunks (`type 0xfffd0002`) for nominal sizes `24, 32, 48, 64, 96`.
  - First image chunk fields decode as `width=24`, `height=24`, `xhot=11`, `yhot=10`, `delay=50ms`; same schema likely repeats per size.
- **Dependencies**: Parsed by Xcursor-compatible loaders (e.g., libXcursor-style format handling in the stack under test).
- **Integration role**: Test fixture under `src/tests/xcursors/default/cursors`, likely used to validate cursor-theme lookup/loading for the named cursor.
- **Risks**:
  - Binary blob is hard to diff/review; silent corruption is easy.
  - Hotspot/delay mistakes cause subtle pointer-behavior regressions.
  - Size-table drift can break HiDPI fallback selection.
- **Study notes**:
  - This is not source code; analysis is format/header-level.
  - Validate with cursor-format tooling when updating (check TOC sizes, hotspots, ARGB payload integrity).

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/zoom-in.cur`
- **Purpose**: Windows `.cur` version of the same cursor asset, used as a fixture for cross-format coverage.
- **Important symbols/configuration**:
  - Header starts `00 00 02 00 05 00` (`type=2` cursor, `count=5` images).
  - Directory entries indicate multi-size cursor payloads (matching the Xcursor set, including larger sizes up to `96x96`).
  - `.cur` entries encode hotspot coordinates in per-image directory metadata (CUR-specific vs ICO).
- **Dependencies**: CUR/ICO-style parser path in tests or conversion utilities used by the project/tests.
- **Integration role**: Companion fixture beside `zoom-in` Xcursor file to exercise interoperability/format-handling paths.
- **Risks**:
  - `.cur` and `.Xcur` variants can drift (visual shape or hotspot mismatch).
  - CUR metadata errors may only appear on specific size selections.
- **Study notes**:
  - Useful for validating format conversion assumptions.
  - When comparing with Xcursor, verify per-size hotspot parity, not just pixel appearance.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/zoom-out`
- **Purpose**: Binary Xcursor fixture for `zoom-out`, parallel to `zoom-in`.
- **Important symbols/configuration**:
  - Same Xcursor structure (`Xcur`, image chunks of `type 0xfffd0002`).
  - Multi-size set present (`24, 32, 48, 64, 96` nominal sizes).
  - Early chunk header layout mirrors `zoom-in` (width/height/hotspot/delay fields), but pixel data differs to represent zoom-out glyph.
- **Dependencies**: Same Xcursor parsing/render path as other cursor fixtures.
- **Integration role**: Named-cursor fixture in the default test theme, paired with `zoom-in` to validate semantic cursor variants.
- **Risks**:
  - If only one of zoom-in/out is edited, behavior becomes inconsistent across cursor names.
  - Binary edits can break chunk offsets/TOC consistency.
- **Study notes**:
  - Treat as structured binary asset; update via generator/tooling rather than manual hex edits.
  - Cross-check both logical metadata (sizes/hotspots) and rendered output in tests.

