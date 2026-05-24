## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-cospi` (chunk-5ac19ec77f2f-00004-of-00004)

### Purpose
This chunk is generated reference output for `cospi` math tests in glibc/libm. It encodes expected results and floating-point exception expectations across input values, rounding modes, and FP formats.

### Important symbols/configuration in this chunk
- Record header form: `cospi <input>` introduces a test case input.
- Result row form: `= cospi <rounding> <format> <input> : <expected> : <status-flags>`.
- Rounding modes exercised: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats exercised: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags seen:
- `inexact-ok` (inexact exception permitted/expected).
- `xfail:ibm128-libgcc` (known expected failure path on ibm128/libgcc combinations).
- `xfail-rounding:ibm128-libgcc` marker on a case boundary.

### Dependencies and assumptions
- Depends on glibc’s auto-libm test generation/consumption pipeline and a parser that understands the exact line grammar.
- Assumes target availability of multiple long-double/quad variants (`intel96`, `m68k96`, `ibm128`, `binary128`) and runtime rounding-mode control.
- Assumes hex-float literal stability and deterministic formatting precision in the harness.

### Integration role
- Acts as a golden-output oracle for `cospi` conformance/regression tests.
- Captures platform/toolchain-specific expected deviations via explicit `xfail` annotations rather than removing coverage.
- Provides cross-format consistency checks for argument reduction/rounding behavior, including huge-magnitude inputs (e.g., near `p+108`) and sensitive near-boundary values.

### Risks
- `xfail:ibm128-libgcc` can mask real regressions if the underlying issue gets fixed but expectations are not tightened.
- Large numeric tables are brittle to parser/format drift; tiny textual changes can cause broad diff noise.
- Heavy use of `inexact-ok` means pass criteria are nuanced; misinterpreting flag semantics can produce false alarms.
- This is only chunk 4/4; local interpretation must avoid assumptions about earlier-file coverage and metadata.

### Study notes
- In this chunk, many very large-magnitude inputs collapse to outputs near `0x1p+0`, stressing periodicity/argument-reduction behavior.
- Positive/negative input pairs are both present; useful for checking sign and symmetry expectations in `cospi`.
- The main instability hotspot appears around ibm128+rounding combinations, explicitly marked with `xfail`.
- For debugging failures, key tuple is: `(input, rounding mode, FP format, expected hex result, flags)`.
