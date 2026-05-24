# Research: sources/base-system/glibc/math/auto-libm-test-out-log

Source group: `group-002448-ee112772ea47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/math/auto-libm-test-out-j1`

- **Purpose**: Golden-output dataset for `j1` (Bessel J1) libm conformance tests across many floating-point formats and rounding modes.
- **Important symbols/configuration**:
  - Per-case header: `j1 <input>`.
  - Per-result record: `= j1 <rounding> <format> <arg> : <expected> : <flags>`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status/expectation tags: `inexact-ok`, `underflow`, `errno-erange`, `xfail:*`, `xfail-rounding:*`.
  - Special inputs include `0`, `-0`, `min`, `-min`, `min_subnorm`, `-min_subnorm`, very large exponents, and tiny denormals.
- **Dependencies**:
  - Glibc/libm test harness parser for this output format.
  - Architecture/compiler FP behavior (notably long-double variants and `ibm128-libgcc` quirks).
  - FP environment control (`fesetround`-style rounding behavior).
- **Integration role**:
  - Acts as expected-reference output for regression checks in math tests; verifies value, sign handling, rounding-direction correctness, underflow/errno signaling, and known platform-specific exceptions.
- **Risks**:
  - `xfail` entries can mask real regressions if assumptions become outdated.
  - High sensitivity to toolchain/ABI differences (especially `ibm128-libgcc`, extended precision).
  - Dense duplicated edge cases increase maintenance cost and review difficulty.
- **Study notes**:
  - This file heavily stress-tests transition regions: around zero, near precision boundaries, and extreme exponents.
  - Sign-preserving zero behavior and asymmetric rounding outcomes are explicitly covered.
  - For audit work, focus first on lines with `xfail` and mixed flag combinations (`underflow` + `errno-erange(-ok)`).

## `sources/base-system/glibc/math/auto-libm-test-out-log`

- **Purpose**: Golden-output dataset for `log` (natural logarithm) across formats/rounding modes, with emphasis on values near 1, constants (`e`, `1/e`), and extreme magnitude inputs.
- **Important symbols/configuration**:
  - Same record schema and rounding/format dimensions as `j1`.
  - Dense near-1 probes: many adjacent representable values above/below 1 in binary64/intel96/binary128/ibm128.
  - Boundary labels: `min`, `min_subnorm`, `max`, plus high-exponent inputs.
  - Flags include `inexact-ok` and occasional underflow-related status in extreme-domain tests.
- **Dependencies**:
  - Same libm test generator/parser pipeline and FP-rounding control.
  - Correct handling of multiple long-double encodings and platform libgcc behavior.
- **Integration role**:
  - Verifies correctly-rounded `log` outputs and monotonicity-sensitive edge behavior near 1, where tiny ULP mistakes are common.
  - Provides cross-format consistency targets for glibc math regression testing.
- **Risks**:
  - Near-1 cases are brittle: tiny implementation or toolchain shifts can cause mass diffs.
  - Mixed-precision aliases (same mathematical value represented differently) can hide interpretation mistakes if not reviewed carefully.
  - Large expected-output volume makes manual triage error-prone.
- **Study notes**:
  - Most diagnostically valuable blocks are around `log 1`, `log e`, `log 1/e`, and representable neighbors of 1.
  - Extreme `min/min_subnorm/max` sections validate scaling/reduction paths, not just polynomial core accuracy.
  - Treat repeated clusters as intentional coverage across formats, not accidental duplication.

