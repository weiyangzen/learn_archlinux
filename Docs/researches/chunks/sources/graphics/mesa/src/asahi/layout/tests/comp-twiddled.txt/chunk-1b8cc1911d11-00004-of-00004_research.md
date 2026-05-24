### `sources/graphics/mesa/src/asahi/layout/tests/comp-twiddled.txt` (chunk `...00004-of-00004`)

- **Purpose**
  - This chunk is a large golden-data table of layout expectations for `PIPE_FORMAT_Z32_FLOAT` in “comp-twiddled” tests.
  - It enumerates many edge-case geometry combinations (notably around powers of two: `2048/2049`, `4095/4096/4097`) to catch boundary/alignment behavior.

- **Important symbols / configuration visible here**
  - Repeated tuple shape:  
    `{ PIPE_FORMAT_Z32_FLOAT, <dimA>, <dimB>, <p4>, <p5>, <hex> }`
  - `PIPE_FORMAT_Z32_FLOAT` is the only format in this chunk.
  - `<p4>` alternates between `1` and `2` (likely a mode/count axis such as samples/layers; exact meaning not shown in this chunk).
  - `<p5>` is mostly `12` or `13` in this region (with some `1`), suggesting an encoded layout level/parameter that changes at large dimension thresholds.
  - Final hex value monotonically scales with dimension/mode changes and appears to be expected computed output (size/offset/footprint-like).

- **Dependencies**
  - Depends on Gallium/Mesa format enum naming (`PIPE_FORMAT_Z32_FLOAT`).
  - Depends on the test harness/parser for `comp-twiddled.txt` (not shown here) to interpret tuple fields and compare against computed layout results.

- **Integration role**
  - Serves as regression oracle data for Asahi layout logic, especially for depth format tiling/twiddling at size boundaries.
  - Likely used in CI/unit tests to ensure layout algorithm changes do not silently alter hardware-facing memory layout expectations.

- **Risks**
  - High maintenance burden: very large literal tables are easy to desync from algorithm updates.
  - Field semantics are opaque in plain text; accidental column swaps/edits are hard to detect by inspection.
  - Boundary-heavy data is strong for thresholds but may still miss other axes if not covered elsewhere (other formats/mips/modes).

- **Study notes**
  - Strong emphasis on threshold transitions (`N`, `N+1`) around powers of two, indicating this file targets rounding/tile-granularity bugs.
  - Repeated blocks for nearby dimensions make it useful for diffing behavior when only one axis changes.
  - If investigating failures, first map tuple columns to harness variable names, then inspect failing cases near `2049`, `4096`, and `4097` where parameter `12 -> 13` transitions appear.
