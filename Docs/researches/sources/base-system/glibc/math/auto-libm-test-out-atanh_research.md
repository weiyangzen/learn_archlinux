# Research: sources/base-system/glibc/math/auto-libm-test-out-atanh

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-atanh`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-atanh/chunk-2660c7e67527-00001-of-00002_research.md` |
| 2 | 262144-356683 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-atanh/chunk-2660c7e67527-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2660c7e67527-00001-of-00002`

### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-atanh` (bytes 0–262144)

- **Purpose**
  - This is an auto-generated expected-output dataset for `atanh` libm tests, not implementation code.
  - It records reference results across many inputs, rounding modes, and floating-point formats.

- **Important symbols / configuration observed**
  - Test case header form: `atanh <input>`.
  - Result row form: `= atanh <rounding> <format> <input_repr> : <expected_output> : <flags>`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status flags include `inexact-ok`, plus conditional `underflow errno-erange-ok` on tiny/subnormal cases.

- **Dependencies**
  - Depends on glibc libm test harness conventions and parser for this text format.
  - Semantics depend on IEEE-754 behavior, runtime rounding-mode control, floating exception handling, and `errno` behavior.
  - Cross-ABI dependence is explicit (`intel96`/`m68k96`/`ibm128` differences).

- **Integration role**
  - Acts as golden-reference output for regression testing `atanh` correctness and edge behavior across architectures/ABIs.
  - Validates both numeric value and side conditions (inexact/underflow/errno expectations).

- **Behavior patterns captured in this chunk**
  - **Signed zero preservation:** `atanh(0)=+0`, `atanh(-0)=-0`.
  - **Odd-function symmetry checks:** mirrored expectations for `x` and `-x`.
  - **Near-zero regime:** results track `atanh(x) ≈ x` with directed-rounding last-bit differences.
  - **Extreme tiny inputs:** underflow/`ERANGE` expectations for some formats at very small magnitudes (`0x1p-600`, `0x1p-10000`, etc.).
  - **Near-1 inputs:** rapidly growing outputs and sensitive rounding deltas near `|x|→1`.

- **Risks / caveats**
  - Very large generated artifact: high noise in diffs, hard to review manually.
  - Easy to misread as source logic; it is oracle data.
  - Architecture-format-specific expectations can look inconsistent but are intentional.
  - This chunk ends mid-record (`= atan...`), so coverage here is partial.

- **Study notes (for next chunk / follow-up)**
  - Confirm presence and expectations for domain-boundary/error cases (`|x|=1`, `|x|>1`, NaN/Inf) in later bytes.
  - Check whether duplicate-looking blocks come from distinct input literal canonicalizations per format.
  - If building tooling, parse by row schema rather than assuming fixed block lengths.

### Chunk 2: `chunk-2660c7e67527-00002-of-00002`

### `sources/base-system/glibc/math/auto-libm-test-out-atanh` (chunk `00002-of-00002`)

**Purpose**
- This chunk is a generated numeric oracle for `atanh` in glibc libm testing.
- It records expected outcomes for many inputs across float formats and rounding modes, including acceptable floating-point exception/`errno` behavior.

**Important symbols/configuration visible in this chunk**
- Operation token: `atanh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags: `inexact-ok`, `underflow-ok`, `underflow`, `errno-erange-ok`.
- Special input groups:
  - dense near-value probes (very close hexadecimal inputs),
  - `min` / `-min`,
  - `min_subnorm` / `-min_subnorm`,
  - extreme exponent cases (e.g. `p-16384`, `p-16448`, `p-16496`).

**Dependencies**
- Depends on IEEE-754 behavior, per-rounding-mode evaluation, and target-specific long-double format semantics.
- Depends on libc math error signaling conventions (`fenv` flags and `errno` range handling).

**Integration role**
- Serves as reference output for automated libm conformance/regression checks of `atanh`.
- Cross-format entries ensure one source of truth for platform-specific precision behavior in CI/test runs.

**Risks / maintenance concerns**
- Very high sensitivity to tiny ULP differences; small implementation changes can cause large output diffs.
- Architecture-specific formats (`intel96`, `m68k96`, `ibm128`) can produce non-intuitive discrepancies; false positives are possible if test expectations are misapplied.
- Mixed `underflow` vs `underflow-ok` indicates nuanced acceptance criteria; misreading these tags can cause incorrect pass/fail interpretation.

**Study notes**
- Each record follows a stable pattern:  
  `= atanh <rounding> <format> <input> : <expected> : <flags...>`
- For tiny magnitudes, expected results are often identity-like (`atanh(x) ≈ x`) with directed-rounding one-step adjustments.
- This chunk is dominated by boundary/denormal behavior and fine-grained rounding validation, not algorithm source logic.
