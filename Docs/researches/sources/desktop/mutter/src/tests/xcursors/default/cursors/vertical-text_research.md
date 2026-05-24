# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/vertical-text

Source group: `group-011706-01173d76c5ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/text`

- **Purpose**
  - Xcursor-format fixture for the `text` cursor in Mutter’s test cursor theme (`tests/xcursors/default`), used when tests force `XCURSOR_PATH` to that tree.
- **Important symbols / configuration**
  - File magic `Xcur`; header version `0x10`; TOC count `5`.
  - All TOC entries are image chunks (`type = 0xfffd0002`) at nominal sizes `24, 32, 48, 64, 96`.
  - Per-size hotspots from chunk headers:
    - `24x24 -> (11,12)`
    - `32x32 -> (14,15)`
    - `48x48 -> (21,23)`
    - `64x64 -> (28,30)`
    - `96x96 -> (42,45)`
  - Delay field is `50` ms for each chunk.
- **Dependencies**
  - Consumed through Wayland/libXcursor loading path (`wl_cursor_theme_load` / `wl_cursor_theme_get_cursor`) and Mutter cursor naming (`CLUTTER_CURSOR_TEXT -> "text"` in `meta-cursor-xcursor.c`).
- **Integration role**
  - Part of the deterministic test theme selected by `XCURSOR_PATH` setup in test context.
  - Provides multi-size cursor data needed by scaling/transform/cropping cursor tests.
- **Risks**
  - Binary-only asset: hard to review in diffs.
  - Hotspot values are easy to regress and directly affect pointer-hit alignment in tests.
  - Must stay consistent with sibling fixtures (`.cur` and `vertical-text`) or cross-path behavior drifts.
- **Study notes**
  - Quick parse recipe: `file`, `xxd`, and `od` are enough to recover TOC/image metadata without rendering.
  - File size is `69120` bytes (`sha256: abfe3c8b20f318df...5604cf72`).

---

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/text.cur`

- **Purpose**
  - Windows CUR-format counterpart of the `text` cursor fixture in the same test theme directory.
- **Important symbols / configuration**
  - CUR header indicates `type=2` (cursor), `count=5` images.
  - Directory entries encode sizes/hotspots:
    - `96x96 -> (41,44)`
    - `64x64 -> (27,29)`
    - `48x48 -> (20,22)`
    - `32x32 -> (13,14)`
    - `24x24 -> (10,11)`
- **Dependencies**
  - Depends on CUR parser semantics (ICONDIR/CURSORDIR layout); not the primary Linux Xcursor format.
- **Integration role**
  - Sits alongside Xcursor assets as format-parity fixture data; in this repo’s Linux-oriented test path, Xcursor files are the primary loaded artifacts.
- **Risks**
  - Duplicate-format maintenance burden: hotspots or raster content can drift from `text` Xcursor file.
  - Easy to miss in reviews because it is opaque binary data.
- **Study notes**
  - `file` reports: `MS Windows cursor resource - 5 icons, 96x96, hotspot @41x44`.
  - File size is `73574` bytes (`sha256: 6cb6ac8191a36f3f...e699d741`).

---

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/vertical-text`

- **Purpose**
  - Xcursor-format fixture for `vertical-text`, paired with `text` for orientation/hotspot-sensitive tests.
- **Important symbols / configuration**
  - Same Xcursor envelope as `text`: version `0x10`, 5 image chunks, nominal sizes `24/32/48/64/96`.
  - Per-size hotspots differ from `text` (rotated/adjusted anchor):
    - `24x24 -> (12,11)`
    - `32x32 -> (16,15)`
    - `48x48 -> (22,22)`
    - `64x64 -> (30,30)`
    - `96x96 -> (45,44)`
  - Delay field is also `50` ms.
- **Dependencies**
  - Mapped by Mutter cursor naming (`CLUTTER_CURSOR_VERTICAL_TEXT -> "vertical-text"`).
  - Loaded through same test theme path and Wayland cursor theme APIs.
- **Integration role**
  - Provides the vertical text cursor variant for correctness of cursor-name mapping and hotspot placement under scale/transform.
- **Risks**
  - Subtle hotspot deltas vs `text` are intentional; accidental normalization breaks transform-sensitive behavior.
  - Binary format makes intent hard to audit without header extraction.
- **Study notes**
  - Same byte size as `text` (`69120`) but different payload/hotspot metadata.
  - `sha256: d9b077c04cb96f44...e68bb537`.

