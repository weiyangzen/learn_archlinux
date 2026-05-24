## `sources/base-system/glibc/math/auto-libm-test-out-narrow-div` (chunk `00003/00013`)

- **Purpose (from this chunk):** Machine-generated expected-output table for `div` tests in libm, focused on narrow/exact boundary behavior (overflow, underflow, inexact, sign, rounding-mode differences) across floating-point formats.
- **Observed record schema:**  
  `= div <rounding-mode> <fp-format>:arg_fmt(...) <lhs> <rhs> : <expected-result> : <status/flags>`  
  with flags like `inexact`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`, and expectation annotations like `xfail:ibm128-libgcc`.
- **Important symbols/configuration visible:**
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Expected infinities: `plus_infty`, `minus_infty`.
  - Known expected failures tied to toolchain/ABI combo: `xfail:ibm128-libgcc`.
- **Test-space coverage in this chunk:**
  - Extreme exponent pairs (`-16383`, `-16382`, `-1074`, `-1022`, `-969`, `-149`, `-126`), including subnormals and minimum normals.
  - Sign permutations (`min/-min`, `-min/min`, `-min/-min`) plus `min_subnorm` cases.
  - Saturation vs finite-max behavior under different rounding modes.
- **Dependencies/integration role (inferred from file form):**
  - Pure data artifact (no executable logic in this chunk).
  - Consumed by glibc math test harness as expected results for `div` conformance checks across architectures/FP ABIs.
- **Risks and maintenance concerns:**
  - **Platform-specific fragility:** `ibm128-libgcc` `xfail` lines can mask regressions if toolchain behavior changes.
  - **Rounding/errno sensitivity:** tiny semantic differences can cause large diff noise (`plus_infty` vs max finite, `errno-erange-ok` nuances).
  - **Generated-file drift:** large repetitive tables are hard to review manually; regeneration process and provenance are critical.
- **Study notes:**
  - Treat this as a golden-output dataset, not algorithm source.
  - For debugging failures, first key on tuple: `(operation, rounding mode, fp format, arg_fmt exponents, sign pattern)`.
  - Cross-check symmetry expectations (e.g., sign flips across corresponding positive/negative operand blocks) to detect parser or backend inconsistencies quickly.
