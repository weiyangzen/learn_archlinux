## `sources/base-system/glibc/math/auto-libm-test-out-atan2pi` (chunk `00003/00006`)

- **Purpose:** This chunk is an auto-generated expected-results corpus for `atan2pi` (`atan2(y, x)/pi`) across many input pairs, rounding modes, and floating-point formats.
- **Record structure:** Case headers like `atan2pi <y> <x>` are followed by result lines `= atan2pi <rounding> <format> <y> <x> : <expected> : <flags>`.
- **Important symbols/configuration present:** `downward`, `tonearest`, `towardzero`, `upward`; formats `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`; flag `inexact-ok`.
- **Numerical patterns validated:**  
  - Quadrant anchors are explicit (`0x0p+0`, `0x4p-4` = 0.25, `0x8p-4` = 0.5, `0xcp-4` = 0.75, `0x1p+0` = 1.0).  
  - Sign/quadrant symmetry is heavily exercised (`min/min`, `min/-min`, `-min/min`, `-min/-min`, same for subnormals).  
  - Extreme magnitude ratio cases verify behavior when one operand dominates (very small angle vs near-vertical angle).
- **Edge-domain coverage in this chunk:** Subnormals and minima (`min`, `min_subnorm`), tiny normal/subnormal crossovers, and extreme exponents (including values around `-13316`, `-16448`, `-16496`), plus cross-format representability differences.
- **Dependencies (inferred from format):** Depends on glibc/libm test harness parsing this textual oracle and running per-format/per-rounding executions; requires targets that implement the listed floating formats to fully realize all rows.
- **Integration role:** Serves as golden-output data for regression/accuracy checks of `atan2pi`; catches rounding-direction regressions and architecture-specific long-double/quad differences.
- **Risks/maintenance concerns:**  
  - Very high-volume, machine-generated data is hard to review manually.  
  - Tiny last-bit differences between formats/modes are expected; accidental regeneration with different generator/toolchain settings can create large diffs.  
  - Chunk ends mid-record, so interpretation must remain local to visible lines.
- **Study notes:**  
  - Treat this as oracle data, not algorithm source.  
  - Focus reviews on invariant families (quadrant transitions, sign symmetry, dominance cases) rather than individual mantissa tails.  
  - `inexact-ok` indicates inexact exceptions are acceptable/expected for these cases.
