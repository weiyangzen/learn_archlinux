## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (bytes `1572864-1835008`)

### Purpose
This chunk is auto-generated expected-output data for `lgamma` libm conformance testing. It records reference results for many negative inputs (including values very close to poles and sign-change regions), across FP formats and rounding modes.

### Important symbols / configuration in the chunk
- Record header form: `lgamma <hex-float-input>`
- Per-case result form:
  - `= lgamma <rounding> <format> <input> : <expected-output> <signgam> : inexact-ok`
- Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`
- Formats present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status marker: `inexact-ok` (inexact exception is expected/accepted)
- Extra output field after value (`1` / `-1`) is the expected `signgam` result.

### Dependencies
- Depends on glibc/libm `lgamma` behavior and `signgam`.
- Depends on floating-point environment controls (rounding mode switching).
- Depends on architecture-specific floating formats (`long double` variants, IBM 128-bit format).

### Integration role
- Serves as golden/reference output used by glibc math test machinery.
- Validates bit-level behavior differences by rounding mode and FP type, preventing silent regressions in `lgamma`.

### Risks / maintenance concerns
- Highly brittle to last-bit differences; small backend/compiler/FPU changes can trigger large diffs.
- Cross-arch format differences (`intel96` vs `m68k96` vs `ibm128`) increase portability complexity.
- Huge generated text is difficult to review manually.
- Chunk ends mid-record (`... : i`), so this is a partial view and not self-contained.

### Study notes
- Strong concentration on negative-domain stress cases near non-positive integers (where `lgamma` is sensitive/pole-adjacent).
- Includes ultra-small outputs (very negative exponents), indicating root/cancellation neighborhood testing.
- Good exemplar for understanding how glibc encodes per-rounding expected results for transcendental functions.
