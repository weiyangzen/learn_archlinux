# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/ne-resize.cur

Source group: `group-011698-efef497033a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/mutter/src/tests/xcursors/default/cursors/ne-resize](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/tests/xcursors/default/cursors/ne-resize)
- **Purpose**: Xcursor-format test asset for the `ne-resize` pointer in the bundled test cursor theme.
- **Important symbols/configuration**:
  - File header is `Xcur`, version `1.0`, with `ntoc=5`.
  - TOC entries are all image chunks (`type=0xfffd0002`) for nominal sizes `24, 32, 48, 64, 96`.
  - Each image chunk has header length `36`, chunk version `1`, and `delay=50` ms.
  - Hotspots by size: `24:(15,10)`, `32:(20,13)`, `48:(29,19)`, `64:(39,25)`, `96:(58,37)`.
- **Dependencies**:
  - Parsed by Mutter’s vendored Xcursor loader/types ([xcursor.c:143](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/third_party/xcursor/xcursor.c:143), [xcursor.c:150](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/third_party/xcursor/xcursor.c:150), [xcursor.c:154](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/third_party/xcursor/xcursor.c:154), [xcursor.c:749](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/third_party/xcursor/xcursor.c:749)).
- **Integration role**:
  - Test harness points `XCURSOR_PATH` at `src/tests/xcursors` so this file is discoverable as theme data ([meta-context-test.c:87](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/tests/meta-context-test.c:87)).
  - Cursor tests consume hotspot and size metadata through theme loading paths ([cursor-tests-client.c:167](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/tests/wayland-test-clients/cursor-tests-client.c:167)).
- **Risks**:
  - Binary blob; hard to review diffs semantically.
  - Hotspot regressions are easy to introduce and only show up in pointer alignment behavior.
- **Study notes**:
  - TOC offsets are at `0x4c, 0x970, 0x1994, 0x3db8, 0x7ddc`; chunk headers at those offsets are the fastest sanity check.

## FILE: [sources/desktop/mutter/src/tests/xcursors/default/cursors/ne-resize.cur](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/tests/xcursors/default/cursors/ne-resize.cur)
- **Purpose**: Windows `.cur` counterpart fixture for the same logical cursor shape (`ne-resize`), likely for cross-format/theme asset parity in tests/tooling.
- **Important symbols/configuration**:
  - CUR header: `reserved=0`, `type=2 (cursor)`, `count=5`.
  - Directory entries (size, hotspot, bytes, offset):
    - `96x96`, hot `(57,36)`, `39208` bytes @ `86`
    - `64x64`, hot `(38,24)`, `17448` bytes @ `39294`
    - `48x48`, hot `(28,18)`, `9928` bytes @ `56742`
    - `32x32`, hot `(19,12)`, `4392` bytes @ `66670`
    - `24x24`, hot `(14,9)`, `2512` bytes @ `71062`
  - First embedded image starts with `BITMAPINFOHEADER` (`40` bytes), width `96`, height `192` (XOR+AND layout), `32bpp`.
- **Dependencies**:
  - Depends on ICO/CUR parser semantics (directory table + DIB payload layout).
- **Integration role**:
  - Sits beside Xcursor assets in the same test theme directory; useful as a format-variant source artifact.
- **Risks**:
  - Hotspots are not identical to the `.Xcur` file at each size (mostly off by ~1px), so careless conversions can shift click-point behavior.
  - Like other binary images, provenance/edit history is opaque in git diffs.
- **Study notes**:
  - Entry table is fully visible in the first `86` bytes; `xxd -g1 -l 96` is enough to validate count/sizes/hotspots quickly.

## FILE: [sources/desktop/mutter/src/tests/xcursors/default/cursors/nesw-resize](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/tests/xcursors/default/cursors/nesw-resize)
- **Purpose**: Xcursor-format test asset for the `nesw-resize` diagonal resize pointer.
- **Important symbols/configuration**:
  - Same container structure as `ne-resize`: `Xcur`, version `1.0`, `ntoc=5`, image chunk type `0xfffd0002`, sizes `24/32/48/64/96`.
  - Chunk header length `36`, version `1`, `delay=50` ms per chunk.
  - Hotspots by size: `24:(11,11)`, `32:(14,14)`, `48:(21,21)`, `64:(28,28)`, `96:(42,41)`.
- **Dependencies**:
  - Same Xcursor loader path and validations as above ([xcursor.c:760](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/third_party/xcursor/xcursor.c:760), [xcursor.c:780](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/third_party/xcursor/xcursor.c:780)).
- **Integration role**:
  - Provides the opposite diagonal resize shape in the same test theme set used through `XCURSOR_PATH`.
- **Risks**:
  - The largest-size hotspot is slightly asymmetric (`42,41`), so re-exporting with auto-centering tools can subtly change behavior.
  - Binary-only artifact with no inline metadata/comments.
- **Study notes**:
  - File size matches `ne-resize` (`69120` bytes), indicating a parallel export pipeline and similar multi-size packing.

### References
- Xcursor format/man page: https://www.x.org/archive/X11R7.5/doc/man/man3/Xcursor.3.html
- Mutter vendored Xcursor implementation: [xcursor.c](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/third_party/xcursor/xcursor.c)


