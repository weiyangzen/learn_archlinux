# Research: sources/base-system/glibc/math/auto-libm-test-out-sincos

Source group: `group-002452-0a7116e1591f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/math/auto-libm-test-out-sincos`

- **Purpose**: Golden-output dataset for glibc `libm` `sincos` conformance/regression tests. It records expected `sin` and `cos` results (plus status flags) for many representative and edge-case inputs.
- **Data shape / key “symbols”**:
  - Block headers like `sincos pi/2`, `sincos max`, `sincos min_subnorm`.
  - Result rows formatted as `= sincos <rounding-mode> <fp-format> <input> : <sin> <cos> : <status-flags>`.
  - Rounding modes exercised: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats exercised: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations include `inexact-ok`, `underflow(-ok)`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
- **Configuration coverage**: Explicitly validates IEEE rounding-mode sensitivity, signed zero handling (`0` vs `-0`), transcendental constants (`pi/6`, `pi/3`, `pi/2`, `pi`, `-pi`), huge magnitudes (`0x1p65`, `1e22`, `0x1p1023`, `0x1p16383`), and tiny/subnormal boundaries (`min`, `min_subnorm`, negative counterparts).
- **Dependencies implied by content**:
  - glibc/libm `sincos` implementations and architecture-specific long-double paths.
  - Floating-point environment controls (rounding mode + exception/errno behavior).
  - Platform numeric ABIs (`intel96`, `m68k96`, `ibm128`).
  - libgcc interaction on `ibm128` (from explicit `xfail:ibm128-libgcc` tags).
- **Integration role**: Acts as expected-output oracle for automated libm test harnesses; CI compares actual runtime results against this file to detect correctness, rounding, and exception regressions across FP formats/targets.
- **Notable risk points**:
  - **Architecture brittleness**: expected hex outputs vary by FP format/ABI; cross-target mismatches are easy if wrong baseline is used.
  - **`xfail` masking**: known ibm128/libgcc failures are tolerated; real regressions can hide behind expected-fail buckets.
  - **Huge-file maintainability**: very large generated artifact makes manual review/error spotting difficult.
  - **Boundary sensitivity**: many cases sit 1 ULP around special points (e.g., near `pi/2`, `pi`), so small algorithm/toolchain changes can cause broad diffs.
- **Study notes**:
  - Read per test as: input class -> rounding mode -> format-specific expected pair.
  - Verify invariants: `sin(-x)=-sin(x)`, `cos(-x)=cos(x)`, signed-zero propagation, `cos(0)=1`.
  - Pay extra attention to lines with `underflow`/`errno` and `xfail` since they encode behavior policy, not just numeric value.


