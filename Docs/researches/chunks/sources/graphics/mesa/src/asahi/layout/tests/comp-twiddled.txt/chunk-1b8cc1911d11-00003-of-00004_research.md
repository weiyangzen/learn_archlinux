### `sources/graphics/mesa/src/asahi/layout/tests/comp-twiddled.txt` (chunk `00003/00004`)

- **Purpose**
  - This chunk is a large golden-data table for Asahi layout tests, enumerating expected packed/twiddled layout results for many texture-like parameter combinations.
  - It acts as a regression oracle: test code can recompute layout and compare against these fixed expected hex values.

- **Important symbols / configuration seen**
  - Dominant format in first part: `PIPE_FORMAT_S8_UINT`.
  - Then transitions into `PIPE_FORMAT_Z32_FLOAT`.
  - Repeated tuple shape:  
    `{ PIPE_FORMAT_..., a, b, c, d, 0x... }`
  - `a`/`b` sweep around boundary values (16, 17, 31, 32, 33, …, 4095, 4096, 4097), suggesting deliberate power-of-two and off-by-one coverage.
  - `c` is mostly `1` or `2`; `d` grows with size (`5`..`13` in this chunk), likely a level/stride/tiling-related parameter.

- **Dependencies**
  - Depends on Gallium/Mesa format enums (`PIPE_FORMAT_*`).
  - Depends on test harness logic that parses/compares this table against computed layout results.
  - Implicit dependency on the Asahi layout algorithm version used when this data was generated.

- **Integration role**
  - Provides expected outputs for cross-format/layout correctness checks in `asahi/layout/tests`.
  - Covers stress points where layout math commonly breaks: exact powers-of-two and adjacent sizes.

- **Risks**
  - Very high maintenance burden: manual edits are error-prone due to scale.
  - Column semantics are not visible in this chunk; misinterpreting fields can cause incorrect updates.
  - If layout logic changes and table regeneration is partial/inconsistent, tests may fail noisily without clear root cause.
  - Large static fixtures can hide systemic errors if generator bugs are baked into the oracle.

- **Study notes**
  - Confirm tuple field meanings from file header or generating script before any modification.
  - Treat this as generated data unless proven otherwise; prefer regeneration over hand-editing.
  - Boundary-pattern checks to verify consistency:
    - `2^n - 1`, `2^n`, `2^n + 1` transitions
    - format switch behavior (`S8` vs `Z32`)
    - monotonicity/step changes in final hex values across `d` and size jumps.
