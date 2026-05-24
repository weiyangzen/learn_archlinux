# Research: sources/base-system/glibc/math/auto-libm-test-out-log10

Source group: `group-002449-d28b7cdc7c24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/math/auto-libm-test-out-log10`

- **Purpose**: Auto-generated expected-results log for `log10` libm testing. It records per-input outputs across rounding modes and floating-point formats, acting as an oracle for regression/accuracy checks.
- **Important symbols/configuration**:
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status marker: `inexact-ok` (result may raise inexact; considered expected).
  - Line pattern: `= log10 <mode> <type> <input> : <expected_output> : <status>`.
- **What is being stressed**:
  - Exact identities: `log10(1)=0`, `log10(10)=1`, `log10(100)=2`, `log10(10000)=4`.
  - Near-boundary rounding: many values just above/below `1` and `0.1`, showing mode-dependent last-bit changes.
  - Extreme ranges: `min`, `min_subnorm`, `max` per format, including architecture-specific extended formats.
  - High-precision edge vectors for `binary128`/`ibm128` and long-double variants.
- **Dependencies (inferred from content)**:
  - glibc/libm auto-test harness that can run the same input set under multiple rounding modes.
  - IEEE-754 environment and architecture-specific long-double encodings (`intel96`, `m68k96`, `ibm128`).
- **Integration role**:
  - Serves as a golden-output dataset consumed by libm test infrastructure; implementation output is compared against these exact hex-float expectations per mode/type.
- **Risks/maintenance concerns**:
  - Very sensitive to FP environment and format interpretation; parser or environment mismatch can cause false failures.
  - Architecture-specific expectations mean cross-platform reuse must preserve type mapping (`long double` ABI differences).
  - Large, dense file is hard to review manually; accidental edits are difficult to detect without regeneration/diff tooling.
- **Study notes**:
  - Read in blocks by input label (`log10 ...`) then compare per mode/type.
  - Hex-float outputs expose ulp-level rounding behavior directly; useful for diagnosing off-by-1-ulp bugs.
  - Repeated clusters around `1` and `0.1` are intentional hard cases for cancellation/rounding correctness.

