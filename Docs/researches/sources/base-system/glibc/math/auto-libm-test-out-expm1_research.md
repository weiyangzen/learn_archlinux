# Research: sources/base-system/glibc/math/auto-libm-test-out-expm1

Source group: `group-002446-0ce67139534c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/math/auto-libm-test-out-expm1`

- **Purpose**
  - Golden/reference output for glibc `expm1` math tests (`e^x - 1`) across many inputs, FP formats, and rounding modes.
  - Encodes expected numeric results plus expected FP exception/errno behavior.

- **Important symbols / configuration encoded in the file**
  - Test dimensions:
    - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
    - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Result annotations:
    - `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`, `underflow-ok`.
    - `plus_infty`, signed zero (`0x0p+0`, `-0x0p+0`).
    - `xfail:ibm128-libgcc` for known expected failures.
  - Input classes covered:
    - Normal values, tiny/subnormal values, huge magnitudes, `max`, `min`, `min_subnorm`, and signed variants.

- **Dependencies**
  - Depends on glibc/libm test harness conventions and parser for this textual format.
  - Depends on architecture/type-specific floating-point semantics and libc/libgcc behavior (notably `ibm128`).

- **Integration role**
  - Acts as an oracle file used by automated libm regression tests to compare computed `expm1` outputs and status flags.
  - Critical for cross-architecture correctness and rounding-mode conformance.

- **Risks / maintenance concerns**
  - High brittleness: tiny formatting or rounding-difference changes can cause broad test diffs.
  - Platform/toolchain drift risk, especially around `ibm128` (`xfail` entries can become stale).
  - Exception/errno expectations are subtle and easy to regress when changing libm internals.

- **Study notes**
  - Key behavior patterns to verify first:
    - Correct signed-zero preservation around `±0`.
    - Saturation toward `-1` for large negative inputs.
    - Overflow transition behavior for large positive inputs per rounding mode.
    - Underflow/subnormal handling near `min_subnorm`.
  - When debugging failures, compare by tuple:
    - `(input, rounding mode, FP format) -> value + flags`, not value alone.

