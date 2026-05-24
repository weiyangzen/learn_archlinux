# Research: sources/base-system/glibc/math/auto-libm-test-out-ctanh

Source group: `group-002445-983ef8d0b015`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/math/auto-libm-test-out-ctanh`

### Purpose
Reference output dataset for glibc `libm` testing of complex hyperbolic tangent (`ctanh`).  
It encodes expected results across many edge-case inputs, floating-point formats, and rounding modes.

### Important symbols / configuration captured
- Test target: `ctanh` (complex input/output: real imag pairs).
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations:
  - `inexact-ok`
  - `underflow` / `underflow-ok`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failures on specific backend/toolchain path).
- Coverage includes:
  - signed zeros (`0`, `-0`)
  - tiny/min/subnormal values (`min`, `min_subnorm`)
  - large magnitudes (saturation/underflow regimes)
  - values near critical angles (e.g., around `pi/4`, near poles of `tan(y)` behavior for `x=0`)
  - extremely large imaginary arguments.

### Dependencies
- Depends on glibc/libm test harness semantics for:
  - parsing this text format
  - selecting rounding mode and FP type
  - comparing expected hex-float outputs and exception/errno behavior.
- Indirectly tied to platform FP implementation details (long double format, libgcc behavior, errno/exception model).

### Integration role
- Acts as a golden-output oracle for regression tests.
- Enables cross-architecture consistency checks and documents intentional platform-specific divergences (`xfail` markers).
- Helps guard numerically sensitive behavior at boundaries (subnormal handling, sign preservation, overflow/underflow transitions).

### Risks / maintenance concerns
- High brittleness: tiny implementation/toolchain changes can alter last-bit rounding and trigger many diffs.
- Platform-specific expectations (`ibm128` xfails) can mask real regressions if not periodically revalidated.
- Large generated file is hard to review manually; accidental edits are difficult to detect semantically.
- Errno/exception expectations may vary with compiler/libgcc/runtime combinations.

### Study notes
- Treat as generated artifact, not hand-edited logic.
- When investigating failures:
  - first isolate by FP format + rounding mode,
  - then check whether mismatch is value, sign-of-zero, or status flags.
- Pay special attention to boundary clusters in this file (near `pi/2`-related imaginary inputs and min/subnormal cases), since they stress argument reduction and underflow paths.

