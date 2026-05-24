## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cacos`

### Purpose
This chunk is generated oracle/output data for glibc `libm` complex arccos tests (`cacos`). It records expected results and floating-point status behavior for many edge/near-edge inputs across formats and rounding modes.

### Important symbols / configuration visible
- Function under test: `cacos`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status expectations:
  - `inexact-ok` (very common)
  - `underflow`
  - `errno-erange-ok` (notably frequent on `ibm128`, and tiny-imaginary cases)
- Line structure appears as:
  - `= cacos <rounding> <format> <re in> <im in> : <re out> <im out> : <flags>`

### Dependencies and assumptions
- Depends on glibc libm auto-test generation + comparison harness.
- Depends on IEEE-754 behavior, fenv rounding control, and per-format long-double implementations.
- Depends on architecture-specific semantics (`intel96`, `m68k96`, `ibm128`) and errno policy for underflow.

### Integration role
- Acts as a reference dataset for regression testing `cacos` correctness and exception semantics.
- Validates both numerical value and side effects (rounding sensitivity, underflow, errno) across target ABIs.
- Helps catch math-library regressions that only appear near branch points and subnormal regions.

### Risks / fragility
- High brittleness to tiny platform/runtime differences (especially underflow+errno behavior).
- `ibm128` expectations can diverge from other formats due to distinct encoding/rounding behavior.
- Very large generated files are hard to review manually; easy to miss real signal in noise.
- As a chunked partial view, context about generation rules and pass/fail summaries is incomplete.

### Study notes
- This segment heavily stresses:
  - inputs near `±1`, `0`, signed zero combinations (`±0.0`)
  - tiny components (`0x1p-52`, `0x8p-152`, `0xf.8p-1028`)
  - symmetry/conjugation patterns (imaginary sign handling is consistent with branch-cut behavior).
- Useful approach: focus on deltas between rounding modes/formats and on lines with `underflow errno-erange-ok` rather than raw value repetition.
