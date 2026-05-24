### CHUNK: `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (bytes `2359296-2621440`)

- **Purpose**
  - This chunk is binary cursor payload data, not source code.
  - It appears to be part of the `wait` cursor test fixture used by Mutter’s `tests/xcursors/default` theme.

- **Important symbols / configuration (observed in-chunk)**
  - Repeating little-endian integer patterns and dense pixel-like blocks indicate serialized image frames.
  - Repeated header-like sequence includes:
    - `0x24` (36) likely per-image header length
    - type `0x00000002` (likely image chunk type)
    - nominal size `0x60` (96)
    - width/height `0x60 x 0x60`
    - hotspot `x=45 (0x2d), y=42 (0x2a)`
    - frame delay `16` (likely ms)
  - Long repeating value ramps and grayscale-like byte clusters suggest anti-aliased spinner/wait animation frames.

- **Dependencies**
  - Consumed by Xcursor-compatible loaders (indirectly via Mutter test infrastructure).
  - Depends on Xcursor binary format correctness (endianness, chunk layout, frame metadata).

- **Integration role**
  - Acts as a golden fixture for cursor-theme behavior in tests (loading/parsing/rendering of `wait` cursor assets).
  - Helps validate cursor decoding and possibly animation timing/hotspot handling.

- **Risks**
  - Binary fixture corruption is hard to review in diffs and can silently break tests.
  - Hotspot/timing mistakes can cause subtle behavioral regressions.
  - Large embedded binary data increases repo size and slows diff/review workflows.

- **Study notes**
  - This is a **mid-file chunk**, so global file header/magic is not visible here.
  - To fully verify interpretation, inspect from file start and decode with an Xcursor parser or hexdump script.
  - If test failures involve `wait`, first check frame metadata consistency (size, hotspot, delay) across all image chunks.
