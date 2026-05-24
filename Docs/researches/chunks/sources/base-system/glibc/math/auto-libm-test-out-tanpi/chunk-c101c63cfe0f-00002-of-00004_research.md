### `sources/base-system/glibc/math/auto-libm-test-out-tanpi` (CHUNK `chunk-c101c63cfe0f-00002-of-00004`)

- **Purpose**
  - Generated expected-output corpus for `tanpi` math tests in glibc (`tanpi(x) = tan(πx)`), recording per-format/per-rounding reference results and exception expectations.

- **What this chunk contains**
  - A dense sequence of `tanpi` cases around many decimal anchors (`±1.1`, `±1.2`, `±1.3`, `±1.4`, `±0.24`, `±0.49`, `±0.51`, `±0.76`, `±1.24`, `±1.49`), including nearby representable variants.
  - Output lines follow a stable schema:  
    `= tanpi <rounding-mode> <fp-format> <hex-input> : <hex-result> : inexact-ok`.

- **Important symbols/configuration visible**
  - Function under test: `tanpi`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status marker: `inexact-ok` (inexact exception expected/accepted).

- **Dependencies / assumptions**
  - Consumed by glibc libm test harness machinery that parses this canonical text format.
  - Depends on architecture-specific floating-point formats and rounding semantics (notably `long double` variants and 128-bit formats).

- **Integration role**
  - Acts as an oracle file for regression testing `tanpi` correctness and IEEE-754 rounding behavior across supported targets.
  - Encodes platform-specific expected last-bit differences rather than a single universal value.

- **Risks / maintenance concerns**
  - Very high-volume generated data: hard to review manually; easy to miss meaningful changes in diffs.
  - Sensitive to tiny ulp-level differences; toolchain/ABI drift can trigger broad churn.
  - Partial chunk starts/ends mid-stream, so local continuity/context must be reconstructed from adjacent chunks before editing decisions.

- **Study notes**
  - Strong symmetry checks are present (positive/negative input mirrors with sign-adjusted results and rounding-direction effects).
  - Cases cluster around difficult points (near half-integers/periodic boundaries) to stress argument reduction and rounding correctness.
  - Best practice for analysis is diff-by-pattern (mode/format/value neighborhoods) instead of line-by-line inspection.
