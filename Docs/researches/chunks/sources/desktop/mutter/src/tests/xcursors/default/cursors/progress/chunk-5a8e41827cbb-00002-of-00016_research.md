### CHUNK `chunk-5a8e41827cbb-00002-of-00016`  
Source: `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress` (bytes `262144-524288`)

- **Purpose**: This chunk is binary cursor asset data for the `progress` cursor, not source code. It appears to store animated Xcursor frame/image payloads used by Mutter’s cursor tests.
- **Important symbols/configuration observed**: No textual symbols. Repeating little-endian integer blocks strongly suggest Xcursor image records (header-like fields, size fields, hotspot/delay-like fields, then ARGB pixel data). Repeated patterns include what look like multiple frame sizes, notably `0x20` and later `0x30` dimension blocks.
- **Dependencies**: Depends on Xcursor-compatible loaders (via toolkit/compositor stack) and the test harness that resolves cursor theme files from `src/tests/xcursors/default/cursors/`.
- **Integration role**: Serves as static fixture input for tests validating cursor loading/rendering/animation behavior (specifically `progress`) under Mutter’s test assets.
- **Risks**: Binary assets are hard to review in diffs, easy to corrupt with line-ending/text tooling, and partial corruption can silently break only specific frames/sizes. Animation timing/hotspot regressions are difficult to spot without decoding/rendering.
- **Study notes**: Treat as opaque test data unless regeneration is intentional. For deeper verification, decode with Xcursor tooling (dump frame count, dimensions, hotspots, delays) and compare rendered frames against expected `progress` animation semantics.
