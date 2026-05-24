### `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress` (chunk `5a8e41827cbb-00005-of-00016`)

**Purpose**
- This chunk is binary cursor payload data, not source code.
- It appears to be part of the `progress` X cursor asset used by Mutter’s test cursor theme (`tests/xcursors/default`), likely for visual/behavioral cursor tests.

**Important symbols / configuration observed**
- Repeated binary records match Xcursor image-chunk structure patterns (inference from field layout), including values that decode like:
  - `header = 0x24` (36 bytes)
  - `type = 0xfffd0002` (image chunk type pattern)
  - `subtype/nominal size = 0x40` (64)
  - `version = 1`
  - `width = 64`, `height = 64`
  - `xhot = 8`, `yhot = 2`
  - `delay = 16` (likely animation frame delay unit)
- Large repeated pixel blocks suggest many frames or repeated frame data for an animated cursor.

**Dependencies**
- Consumed by libXcursor/X11 cursor-loading logic in tests (not directly executable code).
- Indirect dependency of Mutter test runs that validate cursor rendering/loading behavior.

**Integration role**
- Serves as fixture data in repository tests, not runtime logic.
- Helps ensure cursor assets (especially animated/progress cursors) load with expected geometry/hotspot/timing.

**Risks**
- Binary fixture is opaque in text diffs; accidental corruption is hard to review.
- Frame timing/hotspot regressions can silently break UX expectations if bytes change.
- Partial chunk view omits file header/context, so full validation requires parsing the complete file.

**Study notes**
- For deeper analysis, parse the full file with an Xcursor parser (`xcursorgen`/libXcursor tools or a small script) to list all frames, hotspot coordinates, and delays.
- Keep fixture updates generated from tooling, not hand-edited hex, to avoid subtle format breakage.
