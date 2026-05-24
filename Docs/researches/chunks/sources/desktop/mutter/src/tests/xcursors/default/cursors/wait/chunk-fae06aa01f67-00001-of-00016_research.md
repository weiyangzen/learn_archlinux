### `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (CHUNK `chunk-fae06aa01f67-00001-of-00016`)

- **Purpose**: Binary Xcursor asset for the `wait` cursor in Mutter test data (path under `src/tests/xcursors/default/cursors/` indicates a test theme resource, not executable code).

- **Important symbols/configuration observed from the chunk**:
  - File magic: `Xcur` (X11 cursor file format).
  - Header fields: `header_size=16`, `version=0x00010000`, `ntoc=300`.
  - TOC entry type: `0xFFFD0002` (image chunk type), repeated for all entries.
  - Nominal cursor sizes (`subtype`) present: `24, 32, 48, 64, 96` (each appears 60 times).
  - Image chunk header size: `36`, chunk version `1`.
  - Width/height match nominal size for every parsed entry.
  - Per-size hotspots are fixed:
    - `24x24 -> (11,11)`
    - `32x32 -> (15,14)`
    - `48x48 -> (22,22)`
    - `64x64 -> (30,29)`
    - `96x96 -> (45,42)`
  - Delay is constant: `16` for all 300 frames (animated cursor).

- **Dependencies**:
  - Consumed by software that reads Xcursor format (e.g., Xcursor/libXcursor-compatible loaders in desktop stack/tests).
  - Depends on cursor-name lookup conventions (`wait`) and test cursor theme directory layout.

- **Integration role**:
  - Provides multi-size animated `wait` cursor frames for test scenarios that validate cursor loading, size selection/scaling, hotspot correctness, and animation handling in Mutter’s test environment.

- **Risks / maintenance concerns**:
  - Binary/opaque: hard to review in diffs; accidental corruption is easy to miss.
  - Timing sensitivity: fixed delay `16` may affect animation-behavior tests on slower/virtualized CI.
  - Hotspot regressions if regenerated incorrectly can cause pointer offset bugs.
  - Large artifact (~4.15 MB) increases repo/test-data footprint.

- **Study notes**:
  - Best inspection workflow: `file`, `xxd`, and structured header parsing.
  - For deeper validation, decode all frames and visually verify sequence continuity + hotspot alignment across sizes.
