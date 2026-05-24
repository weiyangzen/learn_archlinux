## Chunk `chunk-fae06aa01f67-00003-of-00016` (`sources/desktop/mutter/src/tests/xcursors/default/cursors/wait`)
### Purpose
This chunk is binary asset data for the `wait` cursor in Mutter test fixtures, not source code. It appears to contain cursor image/frame payloads (likely Xcursor image records for an animated busy/wait pointer).

### Important symbols/configuration seen in chunk
- Repeating little-endian integer blocks and long pixel-like runs indicate structured image records plus ARGB bitmap data.
- A recurring sequence includes `0x30 0x00 0x00 0x00` twice (likely `48x48` dimensions) and `0x16 0x00 0x00 0x00` twice (likely hotspot near center).
- Another recurring field `0x10 0x00 0x00 0x00` plausibly matches per-frame delay metadata.
- Strong repetition suggests multiple frames and/or size variants for the same cursor.

### Dependencies
- Consumed by cursor-loading logic (Xcursor-compatible readers in compositor/toolkit stack).
- Indirectly tied to Mutter test paths that validate cursor themes/assets rather than runtime code behavior.

### Integration role
- Serves as test fixture input under `src/tests/xcursors/default/cursors/`.
- Enables deterministic checks for cursor discovery/loading/rendering in tests that exercise theme assets.

### Risks
- Binary fixtures are opaque in review; corruption can be hard to spot without specialized tools.
- Partial/chunk-only inspection cannot verify full file integrity, frame count, or header magic.
- If hotspot/delay fields are wrong, cursor feel/interaction may regress subtly while basic load still succeeds.

### Study notes
- To fully verify, inspect the complete file with an Xcursor parser (`xcursorgen`/`xcursor-viewer`/custom parser) and extract per-frame metadata (size, hotspot, delay).
- Compare against expected test semantics (is `wait` static vs animated, expected hotspot location, expected nominal size).
