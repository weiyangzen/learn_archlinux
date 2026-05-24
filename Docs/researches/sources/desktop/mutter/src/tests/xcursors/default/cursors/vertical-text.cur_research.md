# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/vertical-text.cur

Source group: `group-011707-273c167e836d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/vertical-text.cur`
- **Purpose:** Binary Windows cursor (`.cur`) asset for the `vertical-text` pointer in test cursor data.
- **Important symbols/configuration:** Starts with CUR header (`00 00 02 00`), entry count `05`; directory indicates five embedded sizes.
- **Embedded variants (from header bytes, inferred):** `96x96`, `64x64`, `48x48`, `32x32`, `24x24`, each with its own hotspot coordinates.
- **Payload format:** Per-image DIB/BMP-style blocks (BITMAPINFOHEADER-like `0x28` size markers visible), with alpha/mask data.
- **Dependencies:** Any CUR reader/converter used by tests (or tooling that validates imported cursor themes/resources).
- **Integration role:** Fixture data under `src/tests/xcursors/default/cursors`, likely used to verify cursor loading/selection and hotspot behavior for non-arrow cursor types.
- **Risks/study notes:** Binary blobs are hard to diff; hotspot regressions are easy to introduce and hard to notice. Best inspection tools: `file`, `hexdump`, CUR-aware parsers.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/w-resize`
- **Purpose:** Native Xcursor file for the west-resize pointer (`w-resize`) used in test cursor theme data.
- **Important symbols/configuration:** Magic `Xcur`; header/T.O.C. indicates 5 image chunks of type `0xfffd0002` (image type).
- **Chunk subtypes (sizes):** `24`, `32`, `48`, `64`, `96` (subtype in Xcursor image entries).
- **Per-chunk metadata (visible in dump):** image header length `36`, version `1`, ARGB pixel blocks, delay field `0x32` (50 ms) present in each chunk.
- **Hotspots (visible in chunk headers):** approximately `(6,10)`, `(8,17)`, `(11,25)`, `(15,33)`, `(22,49)` for ascending sizes.
- **Dependencies:** `libXcursor`/Xcursor-compatible loaders in test paths.
- **Integration role:** Canonical Linux cursor-format fixture for resize-pointer loading, scaling selection by requested cursor size, and hotspot correctness.
- **Risks/study notes:** If regenerated with different tools, offsets/chunk ordering can change without visual change; hotspot drift is the primary behavioral risk.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/w-resize.cur`
- **Purpose:** Windows `.cur` counterpart of `w-resize`, enabling cross-format fixture coverage.
- **Important symbols/configuration:** CUR header with `05` entries; same multi-size pattern (`96/64/48/32/24`) is present.
- **Hotspots (from directory bytes, inferred):** roughly `(21,48)`, `(14,32)`, `(10,24)`, `(7,16)`, `(5,12)` by descending size.
- **Payload format:** DIB/BMP-style per-image blocks with alpha/mask data; multiple resolutions packed in one file.
- **Dependencies:** CUR parsing/import paths (direct or via conversion to Xcursor in test/tooling pipelines).
- **Integration role:** Cross-check asset against `w-resize` Xcursor fixture to validate format interoperability and hotspot preservation.
- **Risks/study notes:** `.cur` and Xcursor variants can drift visually or in hotspot math; parity checks should include both rendered shape and active point, not filename matching alone.

