# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/not-allowed.cur

Source group: `group-011700-cc1cb18d7327`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/not-allowed`

- **Purpose**: Xcursor-format test theme asset for the `not-allowed` cursor name.
- **Important symbols/configuration**:
  - File header: magic `Xcur`, header `16`, version `0x00010000`, TOC count `5`.
  - TOC entry type is `0xfffd0002` (image chunks), subtypes/sizes: `24, 32, 48, 64, 96`.
  - Chunk offsets: `0x4c, 0x970, 0x1994, 0x3db8, 0x7ddc`.
  - Per-size hotspot/delay:
    - `24x24` hot `(12,12)`, delay `50`
    - `32x32` hot `(16,16)`, delay `50`
    - `48x48` hot `(24,24)`, delay `50`
    - `64x64` hot `(32,32)`, delay `50`
    - `96x96` hot `(47,47)`, delay `50`
  - Each chunk has image version `1`; one image per size (`nimage=1` behavior from loader usage).
- **Dependencies**:
  - Loaded via libXcursor path/theme resolution in Mutter (`xcursor_library_load_images` in `src/backends/meta-cursor-xcursor.c`).
  - Name mapping `CLUTTER_CURSOR_NOT_ALLOWED -> "not-allowed"` in `src/backends/meta-cursor-xcursor.c:132-133`.
  - Test env sets `XCURSOR_PATH` to `tests/xcursors` in `src/tests/meta-context-test.c:87-93`.
- **Integration role**:
  - Provides deterministic cursor bitmap/hotspot fixture for native cursor tests and rendering paths that use Xcursor theme lookup.
- **Risks**:
  - Binary-only artifact; accidental hotspot drift is hard to review.
  - `96x96` hotspot `(47,47)` is not exact geometric center (`48,48`), so regeneration tools may “correct” it and break golden behavior.
  - Delay fields are present despite static usage; tools may misinterpret this as animated intent.
- **Study notes**:
  - Structure is highly regular and shared with other theme files; likely generated from a common conversion pipeline.
  - Good candidate for scripted validation (magic, TOC, offsets, hotspot matrix) in CI if asset integrity matters.

---

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/not-allowed.cur`

- **Purpose**: Windows `.cur` variant of the same `not-allowed` cursor fixture set (multi-resolution cursor resource).
- **Important symbols/configuration**:
  - Header: `reserved=0`, `type=2` (cursor), `count=5`.
  - Directory entries:
    - `96x96`, hot `(46,46)`, bytes `39208`, offset `86`
    - `64x64`, hot `(31,31)`, bytes `17448`, offset `39294`
    - `48x48`, hot `(23,23)`, bytes `9928`, offset `56742`
    - `32x32`, hot `(15,15)`, bytes `4392`, offset `66670`
    - `24x24`, hot `(11,11)`, bytes `2512`, offset `71062`
  - Embedded image blobs begin with BITMAPINFOHEADER (`size=40`) and 32bpp DIB layout.
- **Dependencies**:
  - No direct code references to `.cur` files were found in `src/tests` / `src` grep results.
  - Co-located with the Xcursor fixtures; likely maintained as parallel format artifacts for tooling/interoperability.
- **Integration role**:
  - Acts as companion test data in Windows cursor container format; useful when validating conversion parity or external tooling behavior.
- **Risks**:
  - Hotspots differ by 1 px from corresponding Xcursor assets at each size (e.g., `96`: `46,46` vs Xcursor `47,47`), so cross-format equality assumptions are unsafe.
  - Large binary payload makes review diffs low-signal.
- **Study notes**:
  - Offsets/sizes are internally consistent and ordered largest-to-smallest.
  - If fixtures are regenerated, hotspot parity expectations between `.cur` and `Xcur` need explicit policy.

---

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/ns-resize`

- **Purpose**: Xcursor-format test theme asset for the vertical resize cursor (`ns-resize`).
- **Important symbols/configuration**:
  - Same Xcursor container layout as `not-allowed`: magic `Xcur`, header `16`, version `0x10000`, TOC count `5`, type `0xfffd0002`, sizes `24/32/48/64/96`, same chunk offsets.
  - Per-size hotspots/delay:
    - `24x24` hot `(12,13)`, delay `50`
    - `32x32` hot `(15,17)`, delay `50`
    - `48x48` hot `(23,25)`, delay `50`
    - `64x64` hot `(31,33)`, delay `50`
    - `96x96` hot `(46,49)`, delay `50`
- **Dependencies**:
  - Name mapping `CLUTTER_CURSOR_NS_RESIZE -> "ns-resize"` in `src/backends/meta-cursor-xcursor.c:156-157`.
  - Loaded through the same libXcursor path/theme mechanism as above.
- **Integration role**:
  - Supplies deterministic hotspot geometry for vertical-resize behavior in cursor rendering/scaling tests.
- **Risks**:
  - Y hotspot is intentionally below center at all sizes; “auto-center” conversion can silently regress pointer targeting.
  - Same binary-review limitations as other `.Xcur` fixtures.
- **Study notes**:
  - Compared to `not-allowed`, this file’s distinguishing behavior is hotspot asymmetry, not container structure.
  - Useful fixture for validating hotspot scaling/rounding code paths in `meta_cursor_xcursor_prepare_at()` and texture load/hotspot quantization logic.

