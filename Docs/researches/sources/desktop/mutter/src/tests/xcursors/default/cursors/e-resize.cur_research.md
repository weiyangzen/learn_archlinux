# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/e-resize.cur

Source group: `group-011693-9aac35815ece`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/mutter/src/tests/xcursors/default/cursors/default.cur](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/tests/xcursors/default/cursors/default.cur)
- Purpose: Windows `CUR` cursor fixture in the test cursor theme; likely a compatibility/reference companion to the Xcursor file `default` (no extension).
- Important symbols/configuration:
  - `CUR` header: `reserved=0`, `type=2` (cursor), `count=5`.
  - Embedded image set: `96x96`, `64x64`, `48x48`, `32x32`, `24x24`.
  - Hotspots per size: `(11,3)`, `(7,1)`, `(5,0)`, `(3,0)`, `(2,0)`.
  - File size: `73,574` bytes.
- Dependencies:
  - Same test theme tree used by Mutter cursor tests, with `XCURSOR_PATH` forced to `.../tests/xcursors` in [meta-context-test.c](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/tests/meta-context-test.c).
  - Mutter runtime cursor-name mapping includes `"default"` in [meta-cursor-xcursor.c](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/backends/meta-cursor-xcursor.c).
- Integration role: likely sidecar Windows-format asset; normal `xcursor_library_load_images()` lookup uses basename (e.g., `default`) rather than `.cur`.
- Risks:
  - Opaque binary blob; hard to review in diffs.
  - Hotspot correctness is only indirectly testable at runtime.
- Study notes:
  - Parsed cleanly with `file/xxd` and a small struct parser.
  - Same byte size and image-size ladder as `e-resize.cur`, but content/hotspots differ significantly.

## FILE: [sources/desktop/mutter/src/tests/xcursors/default/cursors/e-resize](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/tests/xcursors/default/cursors/e-resize)
- Purpose: primary Xcursor-format asset for `CLUTTER_CURSOR_E_RESIZE` in tests.
- Important symbols/configuration:
  - Magic/header: `Xcur`, header `16`, version `0x00010000`, TOC count `5`.
  - Chunk type: `0xfffd0002` (image chunks), one per nominal size.
  - Sizes/hotspots/delay:
    - `24x24` hot `(19,13)` delay `50`
    - `32x32` hot `(25,17)` delay `50`
    - `48x48` hot `(37,25)` delay `50`
    - `64x64` hot `(49,33)` delay `50`
    - `96x96` hot `(74,49)` delay `50`
  - File size: `69,120` bytes.
- Dependencies:
  - Loaded via `xcursor_library_load_images()` in [meta-cursor-xcursor.c](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/backends/meta-cursor-xcursor.c) (`meta_cursor_get_name()` returns `"e-resize"`).
  - Uses vendored Xcursor reader in [xcursor.c](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/third_party/xcursor/xcursor.c).
- Integration role: direct runtime test cursor selected through theme lookup under `default/cursors/e-resize`.
- Risks:
  - Hotspot must align with visual edge; off-by-one errors are user-visible.
  - Binary-only updates can silently regress pointer accuracy.
- Study notes:
  - This is the file most likely exercised directly by Mutter cursor loading in tests.

## FILE: [sources/desktop/mutter/src/tests/xcursors/default/cursors/e-resize.cur](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/tests/xcursors/default/cursors/e-resize.cur)
- Purpose: Windows `CUR` variant of `e-resize`, paired with the Xcursor asset.
- Important symbols/configuration:
  - `CUR` header: `reserved=0`, `type=2`, `count=5`.
  - Embedded image sizes: `96x96`, `64x64`, `48x48`, `32x32`, `24x24`.
  - Hotspots per size: `(73,48)`, `(48,32)`, `(36,24)`, `(24,16)`, `(18,12)`.
  - File size: `73,574` bytes.
- Dependencies:
  - Shares the same test theme directory and cursor naming conventions as above.
- Integration role: likely compatibility/reference artifact; not the primary object loaded by Xcursor basename lookup.
- Risks:
  - Cross-format hotspot drift: these hotspots are consistently `-1,-1` vs the Xcursor `e-resize` hotspots at matching sizes.
  - If any conversion/interop path relies on both formats, this may produce subtle click-point differences.
- Study notes:
  - Byte length and size ladder match `default.cur`; semantic difference is mostly hotspot placement and pixel payload.

