## CHUNK: `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress` (`chunk-5a8e41827cbb-00010-of-00016`, bytes `2359296-2621440`)

### Purpose
This chunk is part of a **binary cursor asset** (not source code) for the `progress` cursor in Mutter’s test cursor theme fixtures. Its role is test data for cursor loading/rendering behavior, not executable logic.

### Important symbols / configuration observed
- No textual symbols or code identifiers are present in this chunk.
- The bytes show repeated structured integer blocks and dense pixel-like data patterns, consistent with a multi-image cursor format (likely frame/size variants).
- Repeated small integer ramps and repeated-value byte regions suggest packed image/alpha data rather than metadata-only content.
- A recurring binary header-like pattern appears in this region (e.g., `... 0x60 0x00 0x00 0x00 ...`), which may indicate image size fields, but exact field semantics cannot be confirmed from this partial slice alone.

### Dependencies
- Consumed by Mutter test infrastructure that reads cursor theme files.
- Likely parsed via Xcursor-compatible loading paths (directly or indirectly), since path/layout matches cursor theme conventions.

### Integration role
- Lives under test fixture paths (`src/tests/xcursors/default/cursors/...`), so it integrates as a **golden input asset** for regression tests around cursor handling.

### Risks
- Binary fixtures are opaque in review; corruption is hard to detect by eyeballing diffs.
- Any byte-level change can silently alter hotspot/frame/timing/size behavior.
- Large binary assets increase repository weight and make history/diff analysis harder.

### Study notes
- To inspect meaningfully, decode with cursor tooling (e.g., Xcursor dump/extract tools) and compare:
  1. frame count
  2. per-frame dimensions/hotspots
  3. animation delays
  4. pixel output hashes
- For future research notes, pair raw-byte chunks with decoded metadata from the full file to avoid uncertain field interpretation.
