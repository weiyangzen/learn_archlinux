### CHUNK `chunk-fae06aa01f67-00015-of-00016`  
**Source:** `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (partial binary view, bytes `3670016-3932160`)

- **Purpose (inferred):** This is binary cursor-theme asset data for the `wait` cursor used by Mutter test fixtures, not executable/source code.
- **Observed structure:** The chunk is dominated by repeating low integer ramps (`01..08` etc.), long zero runs, and dense high-byte pixel-like blocks, consistent with raster cursor frame payloads.
- **Important symbols/config (inferred from visible header-like bytes):**
  - Repeating marker pattern like ``$ 00 00 00 02 00 FD FF`` suggests Xcursor *image chunk* type `0xFFFD0002` (little-endian).
  - Repeated `0x60` values suggest nominal size / width / height around `96x96`.
  - Repeated values `0x2d`, `0x2a`, `0x10` plausibly hotspot and frame delay fields (e.g., `xhot=45`, `yhot=42`, `delay=16`), matching animated wait-cursor metadata layout.
- **Dependencies:** Expected to be consumed by Xcursor-compatible loaders in the desktop stack (Mutter test runtime), likely via theme lookup and cursor decoding.
- **Integration role:** Acts as a golden binary test asset to validate cursor loading/animation behavior (size, hotspot, delay, frame ordering).
- **Risks:**
  - Binary corruption is hard to review manually and may only fail at runtime.
  - Endianness/metadata mismatches can shift hotspot or timing silently.
  - Large binary fixtures can cause noisy diffs and repository bloat.
- **Study notes:**
  - Validate with `file`, `xxd`, and Xcursor-specific tools (`xcursorgen`, cursor extract/inspect utilities).
  - For future research, inspect nearby chunks for TOC/frame index continuity and verify frame delay/hotspot consistency across all embedded images.
