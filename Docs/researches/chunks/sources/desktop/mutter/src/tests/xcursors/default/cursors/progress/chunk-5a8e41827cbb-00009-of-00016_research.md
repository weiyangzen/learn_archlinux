## Chunk Notes: `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress` (bytes 2097152–2359296)

- **Purpose**
  - This chunk is binary cursor asset data from the `progress` cursor fixture used by Mutter’s test cursor theme (`src/tests/xcursors/default/cursors/...`).
  - It appears to be payload content (image/frame data), not source code.

- **Important symbols / configuration visible in this chunk**
  - No textual symbols, function names, or code identifiers are present.
  - Repeated little-endian integer ramps (`01 00 00 00`, `03 00 00 00`, etc.) and repeated byte patterns suggest structured image blocks.
  - Recurrent byte groups like `UUU`, `ZZZ`, `sss`, `xxx` are consistent with grayscale/alpha-like pixel intensity patterns in packed cursor image data.
  - Repeated `0x60`-like values in structured regions may correspond to per-image/frame metadata, but this chunk does not include clear format headers to confirm field meanings.

- **Dependencies**
  - Depends on Xcursor cursor-file format consumers (runtime/tooling that loads `.cursor` binary assets).
  - In test scope, depends on Mutter test harness paths expecting this exact file under `src/tests/xcursors/default/cursors/progress`.

- **Integration role**
  - Acts as a golden binary fixture for cursor loading/rendering behavior in tests.
  - Likely participates in validating animated/hi-res cursor handling (large file size and repeated structured blocks indicate multiple images and/or frames).

- **Risks**
  - Binary fixtures are opaque in review; accidental corruption is hard to spot in diffs.
  - Any mismatch in expected format/endian/layout can cause silent fallback or test flakiness.
  - Large fixture size increases repository and CI I/O cost.
  - Because this is a mid-file chunk, header-level integrity cannot be validated from this slice alone.

- **Study notes**
  - To fully verify structure, inspect file start and parse with Xcursor-aware tooling (`file`, `xxd`, `xcur2png`, `xcursorgen` workflows).
  - Compare extracted frames/sizes/hotspots against expected `progress` cursor behavior.
  - If this fixture changes, pair binary diff with rendered-frame visual diff to make review auditable.
