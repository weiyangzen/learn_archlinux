# Research: sources/base-system/glibc/math/auto-libm-test-out-lgamma

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-lgamma`
Chunk count: 9

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-lgamma/chunk-4baa15306b62-00001-of-00009_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-lgamma/chunk-4baa15306b62-00002-of-00009_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-lgamma/chunk-4baa15306b62-00003-of-00009_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-lgamma/chunk-4baa15306b62-00004-of-00009_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-lgamma/chunk-4baa15306b62-00005-of-00009_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-lgamma/chunk-4baa15306b62-00006-of-00009_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-lgamma/chunk-4baa15306b62-00007-of-00009_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-lgamma/chunk-4baa15306b62-00008-of-00009_research.md` |
| 9 | 2097152-2241386 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-lgamma/chunk-4baa15306b62-00009-of-00009_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4baa15306b62-00001-of-00009`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (partial)

### Purpose
This chunk is an auto-generated expected-results dataset for `lgamma` tests in glibc/libm. It records reference outputs across floating-point formats, rounding modes, and edge-case inputs.

### Important symbols / data conventions
- Test record pattern:  
  `= lgamma <rounding> <type> <input> : <expected_output> <sign> : <status flags>`
- `<sign>` appears to be `signgam` (`1` or `-1`), especially visible for negative non-integer inputs.
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP types covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status flags include:
  - `inexact-ok`
  - `overflow`
  - `errno-erange` / `errno-erange-ok`
  - expected-failure markers like `xfail:*` and `xfail-rounding:*`.

### Dependencies
- Consumed by glibc libm test harness/parsers that understand this exact line grammar and status vocabulary.
- Coupled to platform FP behavior and toolchain/runtime specifics (notably `ibm128-libgcc` expected failures).

### Integration role
- Serves as golden output for regression/conformance checks of `lgamma`.
- Encodes cross-architecture and cross-rounding correctness, including overflow boundary behavior and tiny/subnormal input handling.

### Risks and fragility
- High brittleness: tiny numeric or rounding shifts can cause diffs.
- Platform-specific `xfail` tags can become stale when compiler/libgcc/runtime behavior changes.
- Many cases rely on exact hex float literals; formatting/parser changes would break comparison.
- This chunk ends mid-record, so conclusions are limited to partial file coverage.

### Study notes
- Strong focus areas in this chunk:
  - Overflow transitions near max representable results for each format.
  - Very small magnitudes (`2^-N`) and sign-dependent `signgam` behavior.
  - Differential behavior under four rounding modes.
  - Architecture-specific long-double behavior (`intel96` vs `m68k96`) and `ibm128` anomalies.
- Repeated cases with nearby inputs suggest boundary hunting around representability and overflow thresholds.

### Chunk 2: `chunk-4baa15306b62-00002-of-00009`

## `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (chunk `00002/00009`)

- **Purpose:** This chunk is an auto-generated expected-output dataset for `lgamma`, used as a numeric/behavioral oracle in glibc libm testing.
- **What this chunk covers:** Dense cases for negative arguments (many non-integers and large-magnitude negatives), with cross-checks across floating formats and all IEEE rounding modes.
- **Line schema (inferred):**  
  `= lgamma <rounding> <fp-format> <input> : <expected-result> <sign> : <tags>`  
  plus case headers like `lgamma -0x...` introducing grouped inputs.
- **Important symbols/configuration tokens:**
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
  - Outcome/expectation tags: `inexact-ok`, `overflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`
  - Platform gating: `xfail:intel96`, `xfail:m68k96`, `xfail:ibm128-libgcc`
- **Behavioral focus:**  
  Verifies both value and sign channel (`1`/`-1`, consistent with `signgam` behavior) and checks exception semantics under extreme inputs (including overflow/`ERANGE` expectations).
- **Dependencies (observable):**  
  Depends on glibc’s libm test harness/parser understanding this exact text format, architecture-specific long-double backends, and per-target xfail policy.
- **Integration role:**  
  Acts as a regression baseline for `lgamma` correctness across ABI/architecture variants, ensuring deterministic rounding-sensitive results and expected exception handling.
- **Risks / maintenance concerns:**
  - Text baselines are highly brittle to tiny last-bit numeric changes.
  - `xfail:*` entries can hide real regressions if not periodically reviewed.
  - Architecture/toolchain-specific expectations (`ibm128-libgcc`) can drift independently.
  - Chunk is partial; interpretation near boundaries may miss surrounding rationale/comments.
- **Study notes:**  
  Prioritize understanding the grammar and tag semantics first, then inspect pole-adjacent negative inputs and huge-magnitude cases, where sign flips, rounding differences, and overflow/errno behavior are most regression-prone.

### Chunk 3: `chunk-4baa15306b62-00003-of-00009`

## `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (chunk `4baa15306b62-00003-of-00009`)

- **Purpose**
  - This chunk is auto-generated reference data for `lgamma`, not implementation code.
  - It records expected outputs for many inputs under multiple FP formats and rounding modes, including expected inexact behavior.

- **Important symbols / structure**
  - Repeated record shape:  
    `= lgamma <rounding> <format> <input> : <result> <sign> : inexact-ok`
  - Key fields visible here:
    - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
    - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
    - `<sign>` is `±1` (gamma sign tracking paired with `lgamma`)
    - Hex-float literals for inputs/results (high-precision, architecture-specific)
    - Status marker `inexact-ok`

- **What this chunk specifically covers**
  - Dense sweep of negative non-integer arguments (roughly `-23` to `-60` range in quarter steps).
  - Pole-neighborhood stress cases near `-1`, `-2`, `-3` with epsilon offsets in several precisions (`...ffff`, `...0001` style inputs).
  - Frequent last-bit differences across rounding modes/formats, as expected.

- **Dependencies / integration role**
  - Depends on libm test harness conventions (rounding-mode control + per-format execution).
  - Acts as golden-output input for regression checks of glibc `lgamma` across platforms/ABIs.
  - Encodes cross-architecture expected behavior, especially extended/quad formats.

- **Risks / maintenance concerns**
  - Extremely brittle to tiny numerical drift (ULP-level changes can fail tests).
  - Near-pole cases are highly sensitive; any algorithm/constant change may cause broad diffs.
  - Format-specific baselines (`intel96`, `ibm128`, etc.) increase porting and CI complexity.
  - This chunk is truncated at the end, so local interpretation must avoid assuming continuity.

- **Study notes**
  - Treat as **oracle data**, not readable logic.
  - When reviewing failures, first classify by: rounding mode, format, and pole proximity.
  - Expect many “false-alarm-looking” diffs that are actually rounding-direction effects.

### Chunk 4: `chunk-4baa15306b62-00004-of-00009`

### `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (chunk `4baa15306b62-00004-of-00009`)

- **Purpose:** This chunk is autogenerated oracle data for `lgamma`, recording expected numeric results across floating-point formats and rounding modes, especially around negative integer poles (e.g., near `-3`, `-4`, … into `-0x1.6p+4` range).
- **Key structure/symbols:** Repeated records use the form `= lgamma <rounding> <format> <input> : <expected> <sign> : inexact-ok`. Group headers like `lgamma -0x...` mark anchor test points.
- **Important configuration encoded in data:**  
  `rounding` = `downward | tonearest | towardzero | upward`;  
  `format` = `binary32 | binary64 | intel96 | m68k96 | binary128 | ibm128`;  
  trailing status commonly `inexact-ok`; the integer (`1` / `-1`) is the expected sign output channel (signgam behavior).
- **Dependencies implied:** Correctness depends on IEEE-754 rounding control, target-specific long-double ABI (`intel96`, `m68k96`, `ibm128`, `binary128`), and the glibc libm test parser that interprets this text format.
- **Integration role:** Acts as ground-truth input for libm regression tests; test runners compare runtime `lgamma` outputs/flags/sign against these constants per mode/type.
- **Risk areas:**  
  1. Highly brittle to tiny algorithm/constant changes (ULP-level diffs).  
  2. Cross-arch false failures if format mapping or rounding environment is misconfigured.  
  3. Human edits are risky; this is machine-generated and very large.
- **Study notes:** This slice focuses on near-pole behavior where `lgamma` is most numerically sensitive; compare same input across modes to see directed-rounding deltas, and across formats to understand precision/ABI drift. The chunk ends mid-record, so semantic grouping continues in the next chunk.

### Chunk 5: `chunk-4baa15306b62-00005-of-00009`

## `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (chunk `4baa15306b62-00005-of-00009`)

- **Purpose**
  - Auto-generated expected-output corpus for `lgamma` libm tests, focused here on dense negative-argument regions (roughly `-0x1.6p+4` through `-0x2.9p+4`) and tiny offsets around critical points.

- **Important symbols / configuration encoded in lines**
  - Record shape is effectively:  
    - `= lgamma <rounding-mode> <fp-format> <input> : <expected-result> <signgam> : inexact-ok`
  - Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - `signgam` is explicitly tracked (`-1` or `1`) alongside the `lgamma` value.
  - `inexact-ok` annotates acceptable inexact behavior for these cases.

- **Observed behavior patterns in this chunk**
  - Extensive epsilon-neighborhood sampling around many hexadecimal boundaries (examples around `...ffff`, `...0001`, etc.) to catch rounding-edge behavior.
  - Strong cross-format divergence at low bits, especially between `binary128` and `ibm128`, and between 96-bit extended variants.
  - Frequent sign changes in `signgam` across nearby negative inputs, consistent with sensitive behavior near reflection/pole-adjacent regions.

- **Dependencies / ecosystem**
  - Depends on glibc libm test harness parsing this text format.
  - Depends on architecture-specific floating-point implementations and supported formats.
  - Depends on per-rounding-mode execution via floating-point environment controls.

- **Integration role**
  - Serves as an oracle dataset for regression testing: validates numeric result, rounding-mode behavior, and `signgam` consistency across ABIs/architectures.

- **Risks and review concerns**
  - Very high noise-to-signal for manual diffs; tiny last-bit changes can mask real regressions or produce churn.
  - Architecture-specific expected values increase maintenance cost and potential for accidental desync.
  - This chunk is a partial view ending mid-record, so conclusions must not assume section completeness.

- **Study notes**
  - Best reviewed by grouping cases per boundary input (`lgamma <x>` header blocks) and checking monotonic/flip behavior of `signgam` around each epsilon step.
  - For debugging failures, first align on `{rounding mode, fp format}` tuple, then compare ULP-level deltas and `signgam` separately.

### Chunk 6: `chunk-4baa15306b62-00006-of-00009`

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (chunk `4baa15306b62-00006-of-00009`)

- **Purpose**
  - This chunk is **generated expected-output data** for libm `lgamma` tests, not implementation code.
  - It records reference results for many negative inputs around finely spaced hex-float boundaries.

- **Observed structure / symbols**
  - Repeated test record shape:
    - `= lgamma <rounding-mode> <fp-format> <input> : <expected-result> <sign> : inexact-ok`
  - Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Anchor lines like `lgamma -0x...` mark input pivot points.
  - Final field is consistently `inexact-ok` in this slice.
  - The integer field (`1` / `-1`) appears to be the sign output associated with `lgamma` behavior (likely sign-gamma metadata), alternating across nearby intervals.

- **Configuration relevance**
  - Encodes expectations across:
    - multiple FP ABIs/extended types,
    - all IEEE rounding directions,
    - architecture-specific long-double representations (`intel96`, `m68k96`, `ibm128`).

- **Dependencies / integration role**
  - Consumed by glibc libm test infrastructure as a golden-output baseline.
  - Tightly coupled to `lgamma` numeric behavior and platform FP semantics; used for regression detection in math correctness.

- **Risks / maintenance concerns**
  - **Do not hand-edit**: generated corpus is huge and precision-sensitive.
  - Cross-arch format differences can create noisy diffs if toolchain/formatting changes.
  - Chunk is a **partial view** (starts/ends mid-stream), so local interpretation can miss surrounding test context.

- **Study notes**
  - Treat this as test oracle data; deeper understanding should come from:
    - the generator inputs/rules for `auto-libm-test-*`,
    - libm test harness parsing/comparison logic,
    - `lgamma` implementation and sign-handling tests in adjacent sources/chunks.

### Chunk 7: `chunk-4baa15306b62-00007-of-00009`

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

### Chunk 8: `chunk-4baa15306b62-00008-of-00009`

### Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (chunk-4baa15306b62-00008-of-00009)

- **Purpose:** This chunk is generated reference output for `lgamma` tests in glibc `libm`, not implementation code. It records expected correctly-rounded results across FP formats and rounding modes.
- **Observed scope in this chunk:** Dense coverage of **negative arguments** roughly from about `-0xb...` through around `-0x1.8p+4` (near `-24`), especially values very close to integers/poles where `lgamma` is numerically sensitive.
- **Important symbols/fields:**
  - `lgamma <input>` starts a test group for one high-precision source input.
  - `= lgamma <rounding> <format> <input> : <expected> <sign> : inexact-ok`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - The integer after expected value is the gamma sign channel (`signgam`, frequently `1` or `-1` here).
  - `inexact-ok` marks expected inexact exception behavior.
- **Configuration/dependency signals:** Data depends on libc math test infrastructure, current floating-point rounding mode handling, target FP ABI/encoding (notably distinct `intel96`/`m68k96`/`ibm128` behavior), and hex-float parser/formatter stability.
- **Integration role:** Acts as oracle data for automated `lgamma` conformance/regression tests; the harness compares runtime results against these per-format/per-rounding expectations.
- **Risks:** Very brittle to tiny algorithm/constant changes, FP environment misconfiguration, or architecture-specific long-double differences. Near poles, single-bit rounding/sign differences can cause large apparent diffs and flaky cross-platform results.
- **Study notes:** Read each group as a local neighborhood scan around a singular point; compare adjacent inputs and rounding-mode rows to understand boundary behavior. For investigation, prioritize mismatches where only one format or one rounding mode diverges, since that often isolates ABI vs algorithm issues.

### Chunk 9: `chunk-4baa15306b62-00009-of-00009`

## `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (chunk `00009/00009`)

- **Purpose**
  - Machine-generated `lgamma` conformance/output data for libm testing, not algorithm source code.
  - Records expected numeric results across rounding modes and floating-point formats for many edge/near-edge inputs.

- **Important symbols / structure in this chunk**
  - Repeating record form:  
    `= lgamma <rounding-mode> <fp-format> <input> : <expected-result> <signgam> : inexact-ok`
  - Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - `signgam` appears as trailing `1` or `-1`, matching expected sign information returned alongside `lgamma`.
  - Status marker is consistently `inexact-ok` in this slice, indicating inexact exceptions are acceptable/expected for these cases.

- **Dependencies / assumptions**
  - Depends on test harness logic that can execute `lgamma` under all IEEE rounding modes.
  - Depends on architecture/ABI-specific long-double representations (`intel96`, `m68k96`, `ibm128`) and exact hex-float text formatting.
  - Implicit dependency on floating-point environment control (`fesetround`-style behavior).

- **Integration role**
  - Serves as a golden-output artifact for regression testing of libm `lgamma` behavior.
  - Cross-checks consistency and ULP-sensitive behavior across precisions and ABIs, especially around difficult negative-domain inputs and large positive values.

- **Risks / maintenance concerns**
  - High churn risk: tiny numeric/formatting differences can create very large diffs.
  - Portability sensitivity: results vary by FP format and long-double ABI; wrong baseline selection can cause false failures.
  - Parsing fragility: tooling must correctly interpret hex floats, colon-separated fields, and trailing `signgam` token.

- **Study notes**
  - This tail chunk heavily stresses negative arguments near many critical points (sign changes around nearby samples are visible via `signgam` flips).
  - Also includes spot checks for large positive magnitude (`0x1.6a324ap+52`) and medium positive values.
  - For future analysis, treat each `lgamma <input>` block as a case group and compare deltas across rounding modes first, then across FP formats.
