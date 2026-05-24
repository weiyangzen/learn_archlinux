## `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (chunk `4baa15306b62-00005-of-00009`)

- **Purpose**
  - Auto-generated expected-output corpus for `lgamma` libm tests, focused here on dense negative-argument regions (roughly `-0x1.6p+4` through `-0x2.9p+4`) and tiny offsets around critical points.

- **Important symbols / configuration encoded in lines**
  - Record shape is effectively:  
    - `= lgamma <rounding-mode> <fp-format> <input> : <expected-result> <signgam> : inexact-ok`
  - Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - `signgam` is explicitly tracked (`-1` or `1`) alongside the `lgamma` value.
  - `inexact-ok` annotates acceptable inexact behavior for these cases.

- **Observed behavior patterns in this chunk**
  - Extensive epsilon-neighborhood sampling around many hexadecimal boundaries (examples around `...ffff`, `...0001`, etc.) to catch rounding-edge behavior.
  - Strong cross-format divergence at low bits, especially between `binary128` and `ibm128`, and between 96-bit extended variants.
  - Frequent sign changes in `signgam` across nearby negative inputs, consistent with sensitive behavior near reflection/pole-adjacent regions.

- **Dependencies / ecosystem**
  - Depends on glibc libm test harness parsing this text format.
  - Depends on architecture-specific floating-point implementations and supported formats.
  - Depends on per-rounding-mode execution via floating-point environment controls.

- **Integration role**
  - Serves as an oracle dataset for regression testing: validates numeric result, rounding-mode behavior, and `signgam` consistency across ABIs/architectures.

- **Risks and review concerns**
  - Very high noise-to-signal for manual diffs; tiny last-bit changes can mask real regressions or produce churn.
  - Architecture-specific expected values increase maintenance cost and potential for accidental desync.
  - This chunk is a partial view ending mid-record, so conclusions must not assume section completeness.

- **Study notes**
  - Best reviewed by grouping cases per boundary input (`lgamma <x>` header blocks) and checking monotonic/flip behavior of `signgam` around each epsilon step.
  - For debugging failures, first align on `{rounding mode, fp format}` tuple, then compare ULP-level deltas and `signgam` separately.
