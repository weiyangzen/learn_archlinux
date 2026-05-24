## `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (chunk `fae06aa01f67-00009-of-00016`)

- **Purpose:** This is a binary cursor asset (not code) for the `wait` cursor in Mutter’s test xcursor theme. In tests, it likely acts as fixture data for cursor lookup/loading/render behavior.
- **Important symbols/configuration:** No source symbols are present in this chunk. The bytes show repeated little-endian integer patterns and repeated pixel-like blocks, consistent with structured cursor image/frame records (likely multiple sizes and/or animation frames). Because this is a mid-file chunk, magic/header fields and full table-of-contents are not visible here.
- **Dependencies:** Indirectly depends on whatever loader Mutter uses for Xcursor-format files (typically libXcursor/X11 cursor parsing paths). Test code depends on file-path/name conventions (`.../cursors/wait`).
- **Integration role:** Provides deterministic binary input to the test suite for validating cursor theme resolution and possibly animated/spinning wait-cursor handling.
- **Risks:**  
  - Binary fixture is opaque in review; corruption is hard to detect by eye.  
  - Partial-chunk inspection cannot confirm structural integrity (header, frame count, offsets).  
  - Large/repetitive payload may hide accidental duplication or truncation issues.
- **Study notes:**  
  - Confirm format by inspecting file start for cursor magic and chunk directory.  
  - Cross-check against Mutter test code that reads this fixture to verify expected sizes/frame delays/hotspots.  
  - If needed, decode with an Xcursor-aware tool to inspect actual frame images and timing.
