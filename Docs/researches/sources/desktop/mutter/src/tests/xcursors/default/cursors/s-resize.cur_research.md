# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/s-resize.cur

Source group: `group-011704-953b0738835a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/s-resize`

- **Purpose**
  - Xcursor-format test asset for the `s-resize` cursor shape in Mutter’s test theme (`src/tests/xcursors/default/cursors`).
  - Provides Linux/X11/Wayland-side cursor data used when tests load cursors via `XCURSOR_PATH`.

- **Important symbols/configuration**
  - Magic/header indicates Xcursor file (`Xcur`).
  - TOC count: 5 image entries (nominal sizes): `24`, `32`, `48`, `64`, `96`.
  - Each image chunk has `header = 0x24`, subtype `0xfffd0002` (image chunk), `version = 1`.
  - Per-size hotspots and delay (from chunk headers):
    - `24x24`: hotspot `(13,18)`, delay `50`
    - `32x32`: hotspot `(17,23)`, delay `50`
    - `48x48`: hotspot `(25,35)`, delay `50`
    - `64x64`: hotspot `(34,46)`, delay `50`
    - `96x96`: hotspot `(50,69)`, delay `50`
  - File size: `69120` bytes.

- **Dependencies**
  - Consumed by libXcursor-style loading path (theme lookup by name).
  - Test harness sets `XCURSOR_PATH` to test data dir (`meta-context-test.c`, `ensure_xcursor_path()`), and Meson installs `xcursors` subtree for installed tests.

- **Integration role**
  - Name-level binding is explicit in core mapping: `meta-cursor-xcursor.c` maps one cursor enum to `"s-resize"`.
  - Runtime cursor tests then load by name from theme and validate dimensions/hotspots/transforms through Wayland cursor pipeline.

- **Risks**
  - Hotspot correctness is critical; even small drift causes pointer-hit mismatch in transform/scale tests.
  - Multi-size table integrity matters for scale-selection behavior (24→96).
  - Binary fixture is opaque; accidental corruption is hard to review in diffs.

- **Study notes**
  - `delay=50` on all frames suggests static cursor encoded in image-chunk structure rather than meaningful animation timing.
  - Cursor appears paired with a Windows `.cur` sibling for cross-format fixture coverage.

---

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/s-resize.cur`

- **Purpose**
  - Windows cursor resource fixture for the same logical cursor (`s-resize`), likely for cross-format conversion/compatibility checks in test assets.

- **Important symbols/configuration**
  - `file` identifies it as: `MS Windows cursor resource - 5 icons, 96x96, hotspot @49x68`.
  - Header starts with CUR directory signature (`00 00 02 00`) and image count `05`.
  - Directory entries expose 5 sizes: `96`, `64`, `48`, `32`, `24` (with per-image hotspot fields and offsets).
  - File size: `73574` bytes.

- **Dependencies**
  - Uses Windows CUR container semantics (ICONDIR/CURSORDIR style fields, DIB payloads, mask data).
  - Lives alongside Xcursor assets in same test theme directory.

- **Integration role**
  - Acts as alternate-format source artifact for the same cursor name; supports fixture completeness where tooling or tests consume `.cur` derivatives.
  - Complements the Xcursor binary for coverage across cursor asset ecosystems.

- **Risks**
  - CUR metadata (hotspots, row alignment, mask planes) is easy to break when regenerated.
  - Size/hotspot mismatch vs `s-resize` Xcursor can create inconsistent behavior between loaders.
  - Binary diff noise makes provenance/intent hard to audit.

- **Study notes**
  - Ordering in directory is descending size (96→24), unlike many Xcursor lookup paths that select closest nominal size dynamically.
  - Reported top hotspot (`49,68`) closely tracks the Xcursor 96px hotspot (`50,69`), implying intentional near-equivalence.

---

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/se-resize`

- **Purpose**
  - Xcursor-format test asset for `se-resize` cursor shape in the same test cursor theme.

- **Important symbols/configuration**
  - Xcursor magic and 5-image TOC structure mirrors `s-resize`.
  - Nominal image sizes: `24`, `32`, `48`, `64`, `96`.
  - Image chunk metadata (all delay `50`):
    - `24x24`: hotspot `(15,15)`
    - `32x32`: hotspot `(19,19)`
    - `48x48`: hotspot `(29,29)`
    - `64x64`: hotspot `(38,38)`
    - `96x96`: hotspot `(57,57)`
  - File size: `69120` bytes.

- **Dependencies**
  - Same Xcursor loading path via theme name resolution and `XCURSOR_PATH`.
  - Same test-install/data wiring (`install_subdir('xcursors', ...)`).

- **Integration role**
  - Core mapping includes explicit `"se-resize"` token in `meta-cursor-xcursor.c`, so this file is the resolved payload for that cursor shape in tests.
  - Particularly relevant for transform math validation because hotspot sits on diagonal, not axis-biased.

- **Risks**
  - Diagonal-resize semantics depend heavily on precise symmetric hotspot placement; asymmetry can regress directional feel.
  - Any mismatch across sizes can distort behavior under fractional scaling and output transforms.

- **Study notes**
  - Hotspots scale almost proportionally with size and remain near diagonal centerline, consistent with `se-resize` interaction expectations.
  - Structure and offsets parallel `s-resize`, indicating these fixtures were generated as a coherent size ladder.

