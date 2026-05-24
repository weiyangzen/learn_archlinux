## `sources/base-system/glibc/math/auto-libm-test-out-cospi` (CHUNK `00002/00004`)

- **Purpose**
  - This chunk is a generated numeric expectation table for `cospi` (`cos(pi*x)`) tests, not implementation code.
  - It records expected outputs per floating format and rounding mode, plus expected exception tolerance (`inexact-ok`).

- **Observed structure / symbols**
  - Case header lines: `cospi <decimal-input>` (for example `cospi 1.2`, `cospi -0.49`).
  - Per-case expectation lines:
    - `= cospi <rounding> <fp-format> <hex-input> : <hex-result> : inexact-ok`
  - Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.

- **Configuration / behavior encoded**
  - Architecture- and ABI-specific baselines are explicit (`intel96`, `m68k96`, `ibm128`).
  - Expected rounding-sensitive last-bit differences are captured across all modes.
  - `inexact-ok` indicates inexact is expected/accepted for most non-special points.
  - Exact-looking anchor points appear (for example `cospi ±1.5`, `±2.5`, `±3.5`, `±4.5` -> `0x0p+0` across formats).

- **Dependencies and integration role**
  - Depends on libm test infrastructure that can:
    - set IEEE rounding modes,
    - evaluate `cospi`,
    - compare hex FP outputs per format.
  - This file likely feeds regression verification for glibc math across targets; it is a golden-output artifact in the test pipeline.

- **Numerical patterns visible in this chunk**
  - Even-function symmetry is reflected: positive/negative argument sections show matching results (as expected for cosine).
  - Near half-integers, sign and tiny magnitude transitions are captured:
    - around `0.49` results are small positive,
    - around `0.51` results are small negative.
  - Dense neighbor inputs (including long hex literals) stress correct rounding and ulp-boundary behavior.

- **Risks / caveats**
  - Generated-data fragility: tiny algorithm/toolchain changes can produce massive diffs.
  - Cross-format portability risk: `ibm128`/extended precision baselines are easy to break unintentionally.
  - Chunk ends mid-record (`... : inexact`), so this is a partial view; final status token may be truncated.

- **Study notes**
  - Treat this as a spec artifact: validate parser/comparator logic first, not math code here.
  - When reviewing failures, focus on:
    - rounding-mode mismatch,
    - format-specific last-bit drift,
    - wrong sign near roots (`x = n + 0.5`).

