## CHUNK `chunk-5a8e41827cbb-00007-of-00016`  
**File:** `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress`  
**Range:** bytes `1572864-1835008` (partial binary view)

- **Purpose:** This chunk is binary cursor payload, not source code. Given the path/name, it is part of the test cursor theme asset for the `progress` cursor used by Mutter tests.
- **Important symbols/configuration (from visible byte patterns):**
  - Repeated image-chunk signature pattern consistent with Xcursor image entries: `24 00 00 00` + `02 00 FD FF` (image chunk type).
  - Repeated `40 00 00 00` values suggest nominal size/geometry around 64 px.
  - Repeated small integers in fixed positions (e.g., `08`, `02`, `10`) are consistent with hotspot/delay-style fields in Xcursor image records.
  - Large repeated 32-bit blocks are likely packed ARGB pixel data for many frames.
- **Dependencies:** Consumed by cursor-loading code (Xcursor/libwayland cursor readers) through Mutter’s test fixture path; no direct compile-time dependency, but runtime test behavior depends on this binary being valid.
- **Integration role:** Acts as deterministic fixture data for cursor lookup/render/animation behavior in `src/tests/xcursors`, so tests can exercise known cursor assets without system-theme variance.
- **Risks:**
  - Binary corruption is hard to detect in review.
  - Frame delay/hotspot errors can cause subtle test failures (wrong pointer alignment or animation timing).
  - Potential duplicated frame blocks increase repository size and can hide accidental duplication.
- **Study notes:**
  - This is a mid-file chunk; file header/magic is not visible here, so full validation requires parsing from byte 0.
  - Best next step is a small parser to enumerate frame count, nominal sizes, hotspots, and delays, then compare across all chunks for duplication/anomalies.
