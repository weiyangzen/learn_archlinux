# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/grabbing.cur

Source group: `group-011695-fa87e5eef2ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/grab.cur`
- **Purpose:** Windows `.cur` test asset for the `grab` cursor in the default test theme.
- **Important symbols/configuration:** Header starts with `00 00 02 00` (CUR) and `05 00` (5 images). Directory bytes indicate multi-size entries (appears to include 96/64/48/32/24). Hotspots look top-biased (e.g., first entry `x=41, y=4`), consistent with an open-hand “grab” tip near the top.
- **Dependencies:** Requires CUR/ICO parser support (DIB image + mask/alpha handling) in whichever loader touches this fixture.
- **Integration role:** Cross-format fixture under `tests/xcursors/default/cursors`; likely used to validate cursor-theme loading and hotspot behavior for Windows-format assets.
- **Risks:** Opaque binary blob, hard to review in diffs; hotspot regressions are easy to introduce and hard to spot without extraction tools.
- **Study notes:** Dump metadata with `icotool`/ImageMagick (`identify`) to verify exact sizes/hotspots and compare against sibling `grabbing` assets.

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/grabbing`
- **Purpose:** Native Xcursor-format cursor file (`Xcur` magic) for `grabbing`.
- **Important symbols/configuration:**  
  - File header starts with `Xcur`, TOC count appears to be `5`.  
  - TOC subtypes appear to be nominal sizes `24, 32, 48, 64, 96`.  
  - Chunk type bytes match Xcursor image chunks (`0xfffd0002`).  
  - Per-size headers include width/height/hotspot/delay; observed hotspots scale roughly `(9,5)`, `(14,6)`, `(21,9)`, `(27,12)`, `(42,17)`. Delay field appears `50` ms.
- **Dependencies:** Consumed by libXcursor-compatible loaders.
- **Integration role:** Linux/X11-side canonical test cursor for `grabbing`; likely the direct fixture for Mutter cursor loading tests.
- **Risks:** If hotspot/size tables diverge from `.cur` variants, behavior can differ across loaders/platform paths.
- **Study notes:** Decode with an Xcursor parser to confirm per-chunk fields and whether delay is meaningful (single-frame-per-size usually behaves as static).

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/grabbing.cur`
- **Purpose:** Windows `.cur` counterpart for `grabbing` (closed-hand state).
- **Important symbols/configuration:** Header indicates CUR with 5 images. Entry bytes show explicit hotspots per size, e.g. approximately `(41,16)`, `(26,11)`, `(20,8)`, `(10,5)`, `(8,4)`; these are lower than `grab.cur`, matching a “grabbing” contact point.
- **Dependencies:** CUR parser path (Windows cursor format semantics with per-entry hotspot fields).
- **Integration role:** Paired with `grabbing` (Xcursor) to test equivalence across cursor-file formats in the same theme directory.
- **Risks:** Cross-format hotspot mismatch can cause click-point drift; binary-only edits are brittle.
- **Study notes:** Compare extracted hotspot tables against `grabbing` (Xcursor) to ensure expected alignment across all nominal sizes.

**Reference used for Xcursor field interpretation:**  
- https://www.mankier.com/3/Xcursor

