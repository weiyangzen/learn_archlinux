## CHUNK: `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress` (bytes `1835008-2097152`)

- **Purpose (inferred):** This is binary cursor-theme asset data (not source code), likely part of the `progress` animated cursor fixture used by Mutter tests.
- **What this chunk contains:** Predominantly raw binary with long repeated numeric ramps and large zero runs, consistent with uncompressed per-pixel frame data plus repeated image-chunk headers.
- **Important symbols/configuration (inferred from patterns):**
  - Repeating header-like sequences such as `... 0x40 0x00 0x00 0x00 ...` and later `... 0x60 0x00 0x00 0x00 ...` suggest multiple nominal image sizes (e.g., 64 and 96).
  - Repeated small integers in fixed positions are consistent with `width/height/xhot/yhot/delay` style cursor-frame metadata.
  - Multiple near-identical blocks imply animation frames and/or multiple size variants of the same cursor.
- **Dependencies:** This file is consumed by cursor loaders/parsers (Xcursor-format readers in the graphics stack). In Mutter tests, it acts as input data rather than executable logic.
- **Integration role:** Test coverage for cursor loading/selection/animation behavior under the desktop compositor stack (theme resolution + frame decoding + hotspot handling).
- **Risks:**
  - Binary fixtures are opaque in code review; corruption is hard to spot manually.
  - Asset duplication appears high; repo size and checkout/test I/O costs can grow.
  - If frame metadata (especially hotspot/delay) is malformed, failures can be non-obvious and platform-specific.
- **Study notes:**
  - Treat this as structured binary (likely Xcursor image chunks), not random blob data.
  - To validate assumptions, inspect whole-file header/TOC and enumerate frame records with a cursor parser or `xcursorgen`/`Xcursor` tooling rather than manual hex reading.
  - For research completeness, pair this chunk with adjacent chunks to recover full file-level metadata (magic, TOC, total frame count).
