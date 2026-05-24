# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/help.cur

Source group: `group-011696-6f1857711d1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/help`

- **Purpose**
  - X11 Xcursor-format test asset for the `help` cursor shape in Mutter’s test cursor theme.

- **Important symbols/configuration (from file + in-repo parser)**
  - Magic: `Xcur` (`0x72756358`), matching `XCURSOR_MAGIC` in [`xcursor.c`](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/third_party/xcursor/xcursor.c:143).
  - Header version: `0x00010000` (v1.0).
  - TOC entries: 5 image chunks (subtypes/sizes): 24, 32, 48, 64, 96.
  - File size: `69120` bytes.
  - Per-chunk header length: `0x24` bytes; image metadata includes width/height/xhot/yhot/delay per `_XcursorReadImage()` in [`xcursor.c`](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/third_party/xcursor/xcursor.c:750).
  - Parsed hotspots from chunk headers:
    - 24x24: hot `(12,21)`, delay `50ms`
    - 32x32: hot `(16,27)`, delay `50ms`
    - 48x48: hot `(23,41)`, delay `50ms`
    - 64x64: hot `(31,54)`, delay `50ms`
    - 96x96: hot `(46,81)`, delay `50ms`

- **Dependencies**
  - Loaded via Mutter’s vendored Xcursor loader in `src/third_party/xcursor/xcursor.c`.
  - Selected by backend cursor code via `xcursor_library_load_images(...)` in [`meta-cursor-xcursor.c`](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/backends/meta-cursor-xcursor.c:309).

- **Integration role**
  - Installed as part of tests data (`install_subdir('xcursors', ...)`) in [`meson.build`](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/tests/meson.build:1505).
  - Tests force theme lookup path using `XCURSOR_PATH=<...>/tests/xcursors` in [`meta-context-test.c`](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/tests/meta-context-test.c:91).

- **Risks**
  - Hotspot edits can silently break pointer alignment behavior.
  - If header/TOC/chunk consistency is broken, `_XcursorReadFileHeader`/`_XcursorReadImage` will fail strict parsing.
  - Delay is present even for effectively static cursor payloads; unexpected values may affect any animation-path logic.

- **Study notes**
  - This file’s binary layout exactly matches constants/struct expectations in Mutter’s vendored parser (`XCURSOR_IMAGE_TYPE`, image header fields, size-based subtype).
  - Same byte size pattern as many sibling static cursor assets in this test theme.

---

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/help.cur`

- **Purpose**
  - Windows cursor (`.cur`) variant of the same `help` cursor, used as cross-format test data in the test theme directory.

- **Important symbols/configuration**
  - `file` identifies: “MS Windows cursor resource - 5 icons, 96x96, hotspot @45x80”.
  - Directory header indicates type `2` (cursor) with `count=5`.
  - Entries present for 96, 64, 48, 32, 24 sizes.
  - File size: `73574` bytes.
  - First directory entry decodes as width/height `96/96`, hotspot `45/80`, payload size `0x9928`, offset `0x56`.

- **Dependencies**
  - Not read by Mutter’s vendored Xcursor loader (`xcursor.c` expects Xcursor binary, not `.cur`).
  - Likely included for test/theme completeness and interoperability fixtures in the `xcursors/default/cursors` corpus.

- **Integration role**
  - Shipped with the same installed test data subtree (`tests/xcursors/...`) and colocated with Xcursor equivalents by name (`help`, `help.cur`).

- **Risks**
  - Easy to assume this is active in Linux Xcursor load path; current in-repo loader path is Xcursor-specific.
  - Hotspot mismatch versus `help` can cause behavioral drift if any consumer uses `.cur` path in auxiliary tooling/tests.
  - Binary format makes review diffs opaque without dedicated tooling.

- **Study notes**
  - Naming and size/hotspot progression mirror the `.Xcur` counterpart, suggesting coordinated generation.
  - `.cur` entries encode hotspot in directory records, unlike Xcursor’s per-image chunk fields.

---

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/move`

- **Purpose**
  - X11 Xcursor-format test asset for the `move` cursor shape in the same test theme.

- **Important symbols/configuration**
  - Same container-level structure as `help`: `Xcur`, version `0x00010000`, 5 image chunks, sizes 24/32/48/64/96.
  - File size: `69120` bytes.
  - Hotspots differ from `help`, reflecting move-cross geometry:
    - 24x24: hot `(12,11)`, delay `50ms`
    - 32x32: hot `(16,15)`, delay `50ms`
    - 48x48: hot `(24,22)`, delay `50ms`
    - 64x64: hot `(32,29)`, delay `50ms`
    - 96x96: hot `(47,43)`, delay `50ms`

- **Dependencies**
  - Same Xcursor parsing/loading path as `help` through vendored `xcursor.c` and backend cursor loader.

- **Integration role**
  - Provides the `move` shape payload that can be discovered through test `XCURSOR_PATH` theme lookup and cursor-name resolution in backend cursor code.

- **Risks**
  - Crosshair-style cursors are hotspot-sensitive; off-by-one hotspot changes are visually obvious and can break assertions/screenshots.
  - Since TOC offsets and chunk lengths are binary-fixed, manual byte edits are high risk without regeneration tooling.

- **Study notes**
  - Header/TOC offsets are identical pattern to `help`; only image metadata/pixels differ.
  - Uniform `delay=50ms` across static test cursors appears to be a corpus convention rather than animation intent.

