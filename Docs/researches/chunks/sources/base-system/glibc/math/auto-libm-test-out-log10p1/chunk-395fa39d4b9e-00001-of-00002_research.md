## CHUNK Research Notes: `sources/base-system/glibc/math/auto-libm-test-out-log10p1` (chunk `00001/00002`)

### Purpose
- This chunk is an **auto-generated libm conformance/output log** for `log10p1` (`log10(1+x)`), not implementation code.
- It records expected/observed results across floating-point formats and rounding modes for many edge-case inputs.

### Important Symbols / Configuration Encoded in Log
- Function under test: `log10p1`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange` / `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure on that platform/toolchain path).
- Inputs include:
  - Signed zero (`0`, `-0`)
  - Tiny/subnormal/min values (`min`, `min_subnorm`, very small powers)
  - Large/max values (`max`, large powers)
  - Positive/negative near-sensitive values (including values close to rounding boundaries).

### Dependencies
- Depends on glibc math test harness generation (`auto-libm-test-*` workflow).
- Depends on architecture FP representations and long-double ABI (`intel96`, `m68k96`, `ibm128`, etc.).
- Depends on runtime floating-point environment behavior (rounding mode handling, exceptions, errno behavior).

### Integration Role
- Serves as a **reference artifact** for regression/conformance testing of `log10p1`.
- Helps detect:
  - Incorrect rounding per mode
  - Incorrect sign handling for signed zero
  - Underflow/errno mismatches
  - Cross-format inconsistencies.

### Risks / Watchpoints
- Platform-specific expected failures (`xfail:ibm128-libgcc`) can mask new regressions if over-trusted.
- Underflow + errno expectations vary by format/mode; fragile across compiler/libgcc/runtime changes.
- As this is chunk `1/2`, full behavior coverage (including potential domain-error cases near `x <= -1`) may be in the missing chunk.

### Study Notes
- Parse each line as: `mode + format + input -> expected-result + status flags`.
- High-signal checks when reviewing changes:
  - Signed zero preservation (`-0` stays `-0`).
  - Monotonic rounding differences across the four modes.
  - Consistency of tiny-input behavior (`underflow`, `errno-erange[-ok]`).
  - Stability of known xfails only where annotated (`ibm128-libgcc`).
