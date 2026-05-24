## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-add` (chunk `...00010-of-00010`)

### Purpose
This chunk is generated **expected-output data** for glibc/libm “narrow add” tests, not hand-written logic.  
It enumerates floating-point addition cases near rounding boundaries (mostly around `1.0 ± tiny`) and records expected results per FP format and rounding mode.

### Important symbols / configuration visible in chunk
- `= add <rounding> <format>:arg_fmt(...) <a> <b> : <result> [: inexact]`
- Rounding modes exercised:
  - `downward`, `tonearest`, `towardzero`, `upward`
- FP formats exercised:
  - `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- `arg_fmt(...)` appears to encode test-argument generation parameters (e.g., exponent/precision knobs), but exact field semantics are not shown in this chunk.
- `inexact` flag appears when operation should raise inexact exception for that format/mode.

### Dependencies
- IEEE-754 behavior (rounding direction, inexact signaling).
- glibc multi-format float support (especially long double variants: `intel96`, `m68k96`, `ibm128`).
- Test harness/parser that consumes this textual oracle format.

### Integration role
- Serves as a **golden baseline** used by automated math tests to verify runtime `add` behavior across architectures/ABIs.
- This tail chunk heavily stresses:
  - tiny addends/subtrahends near 1 ULP transitions,
  - sign-variant pairs (`+tiny`, `-tiny`),
  - cross-format divergence (same mathematical sum, different representable results).

### Risks / maintenance concerns
- Highly sensitive to formatting and generator changes; small regeneration differences can create large noisy diffs.
- Architecture-specific long-double behavior can cause expected-output mismatch if toolchain/ABI assumptions drift.
- Misinterpreting `arg_fmt(...)` semantics can lead to incorrect manual edits; this file should generally be regenerated, not hand-tuned.
- If floating-point environment control is weak in the harness, rounding-mode-specific checks can become flaky.

### Study notes
- Treat each block as: fixed `(a,b)` pair → matrix of `(rounding mode × format)` expected results.
- Fast way to reason:
  1. Identify whether addend is below/at/above half-ULP for target format.
  2. Predict `tonearest` tie behavior.
  3. Compare directed modes (`upward`/`downward`) for monotonic movement.
- In this chunk, many cases confirm expected pattern:
  - `tonearest` often stays at `1p+0` for very tiny perturbations,
  - `upward`/`downward` split at the boundary,
  - wider formats (`binary128`/`ibm128`) retain extra low bits where `binary64` rounds away.
