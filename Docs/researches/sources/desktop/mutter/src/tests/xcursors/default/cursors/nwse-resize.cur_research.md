# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/nwse-resize.cur

Source group: `group-011702-2feb761c3458`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/nwse-resize`

- **Purpose**
  - Xcursor-format test asset for the `nwse-resize` cursor in Mutter’s test theme (`default/cursors`).

- **Important symbols / configuration observed**
  - Magic/header: `Xcur`, header size `0x10`, version `0x00010000`, TOC count `5`.
  - All TOC entries are image chunks (`type = 0xfffd0002`) with nominal sizes:
    - `24`, `32`, `48`, `64`, `96`.
  - Per-image chunk header (`length=0x24`) fields decode as:
    - `width=height`: `24/32/48/64/96`
    - hotspots: `(11,11)`, `(14,14)`, `(21,21)`, `(28,28)`, `(42,41)`
    - delay: `50` for all entries.
  - File size: `69120` bytes.

- **Dependencies**
  - Consumed through Xcursor loading path (in tests, via Wayland cursor theme APIs).
  - Name-based lookup dependency: cursor name must match request (`"nwse-resize"`).

- **Integration role**
  - Installed as part of `xcursors` test data (`src/tests/meson.build` installs `xcursors` subtree).
  - Test context sets `XCURSOR_PATH` to test data (`src/tests/meta-context-test.c`), so this file can be resolved by theme lookup.
  - `cursor-tests-client.c` loads cursor by name via `wl_cursor_theme_get_cursor(...)`.

- **Risks**
  - Hotspot mismatch risk if raster art is edited without updating hotspots for all five sizes.
  - Xcursor/Windows-format divergence risk (there is also `nwse-resize.cur`): editing one format only can produce inconsistent behavior across loaders/tools.

- **Study notes**
  - Multi-size coverage is explicit (24→96) rather than runtime scaling from one source frame.
  - Largest image uses slightly asymmetric hotspot `(42,41)`, worth preserving unless intentional change.

---

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/nwse-resize.cur`

- **Purpose**
  - Windows `.cur` counterpart of the same `nwse-resize` test cursor.

- **Important symbols / configuration observed**
  - CUR directory header: reserved `0`, type `2` (cursor), count `5`.
  - Entry set (size, hotspot, data size, offset):
    - `96x96`, hotspot `(41,40)`, bytes `0x9928`, offset `0x56`
    - `64x64`, hotspot `(27,27)`, bytes `0x4428`, offset `0x997e`
    - `48x48`, hotspot `(20,20)`, bytes `0x26c8`, offset `0xdda6`
    - `32x32`, hotspot `(13,13)`, bytes `0x1128`, offset `0x1046e`
    - `24x24`, hotspot `(10,10)`, bytes `0x09d0`, offset `0x11596`
  - First image starts with a `BITMAPINFOHEADER` (`0x28`), width `96`, height `192` (XOR+AND mask layout).
  - File size: `73574` bytes.

- **Dependencies**
  - Depends on CUR-compatible cursor readers; no direct in-repo C test reference to `.cur` found in this pass.

- **Integration role**
  - Co-located in the same test cursor theme directory; likely part of the fixture bundle completeness.
  - Provides a parallel format variant for the same cursor asset.

- **Risks**
  - Hotspot inconsistency versus Xcursor file if only one side is modified.
  - Potentially unused asset path in current Mutter tests (no direct code reference found), so regressions may go unnoticed.

- **Study notes**
  - Size/hotspot ladder tracks the Xcursor sibling closely (same five sizes, matching intent).
  - Offsets/data sizes are deterministic and shared with other `.cur` files in this folder pattern.

---

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/pointer`

- **Purpose**
  - Xcursor-format default pointer asset used by test cursor theme (`default/cursors/pointer`).

- **Important symbols / configuration observed**
  - Same Xcursor envelope as above: `Xcur`, version `0x00010000`, 5 image chunks.
  - Nominal sizes: `24`, `32`, `48`, `64`, `96`.
  - Per-size hotspots:
    - `(7,5)`, `(10,7)`, `(15,9)`, `(20,12)`, `(30,16)`.
  - Delay field is `50` in each image chunk.
  - File size: `69120` bytes.

- **Dependencies**
  - Same Xcursor theme lookup path via `wl_cursor_theme_load` / `wl_cursor_theme_get_cursor`.
  - Cursor name mapping comes from higher-level cursor enum/name plumbing (`cursor-tests.c` uses `meta_cursor_get_name(...)`).

- **Integration role**
  - Central test fixture for `"default"` pointer behavior under scale/transform tests.
  - Used indirectly by wayland cursor tests through theme lookup after `XCURSOR_PATH` is overridden to test fixtures.

- **Risks**
  - Hotspot correctness is critical for pointer precision tests; changing art without synchronized hotspot updates can create false regressions.
  - Multi-scale tests rely on expected proportional hotspot behavior; non-linear edits across sizes can break assumptions.

- **Study notes**
  - Hotspots are not centered; they encode pointer tip semantics and should be treated as functional metadata, not cosmetic.

