# Research: sources/base-system/glibc/math/auto-libm-test-out-acos

Source group: `group-002431-ce68b5497434`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/math/auto-libm-test-out-acos`

### Purpose
This is an auto-generated expected-results dataset for `acos` in glibc/libm testing.  
It enumerates reference outputs for many inputs under multiple rounding modes and floating-point formats.

### Important symbols/configuration
- Test record shape:
  - `= acos <rounding> <format> <input> : <expected> : inexact-ok`
- Rounding modes covered:
  - `downward`, `tonearest`, `towardzero`, `upward`
- FP formats covered:
  - `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Input classes covered:
  - Exact anchors (`0`, `-0`, `1`, `-1`, `±0.5`)
  - Near-boundary values close to `±1`
  - Tiny values (`min`, `min_subnorm`, many powers of two)
  - Hard-to-round hexadecimal literals

### Dependencies
- Depends on IEEE-754 behavior and active rounding mode handling.
- Depends on architecture-specific long-double encodings (`intel96`, `m68k96`, `ibm128`) and quad precision variants.
- Consumed by glibc’s libm auto-test harness (comparison against runtime `acos` results).

### Integration role
- Acts as a golden oracle for cross-platform/libm regression testing.
- Verifies bit-level result correctness across precisions and rounding directions.
- Captures expected per-format differences, so platform-specific libm behavior can still be validated deterministically.

### Risks
- Very sensitive to parser/format changes; minor textual drift can break tests.
- Architecture/ABI differences can cause false failures if the wrong expected set is used.
- Heavy emphasis on in-domain accuracy; domain-error behavior (`|x| > 1`) is not visible in this excerpt.

### Study notes
- `acos(±0)` tracks near `π/2`, `acos(1)=0`, `acos(-1)=π`, with one-ULP shifts by rounding mode.
- Many entries target near-1 cancellation zones where `acos` is numerically delicate.
- Repeated tiny-input cases show convergence to `π/2` with format-dependent last-bit behavior.
- `inexact-ok` indicates inexact exceptions are acceptable for these cases while result bits remain constrained.

