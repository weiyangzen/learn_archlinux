# Research: sources/base-system/glibc/math/auto-libm-test-out-narrow-sub

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-narrow-sub`
Chunk count: 10

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-sub/chunk-178c98463450-00001-of-00010_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-sub/chunk-178c98463450-00002-of-00010_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-sub/chunk-178c98463450-00003-of-00010_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-sub/chunk-178c98463450-00004-of-00010_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-sub/chunk-178c98463450-00005-of-00010_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-sub/chunk-178c98463450-00006-of-00010_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-sub/chunk-178c98463450-00007-of-00010_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-sub/chunk-178c98463450-00008-of-00010_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-sub/chunk-178c98463450-00009-of-00010_research.md` |
| 10 | 2359296-2534704 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-sub/chunk-178c98463450-00010-of-00010_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-178c98463450-00001-of-00010`

## `sources/base-system/glibc/math/auto-libm-test-out-narrow-sub` (chunk 1/10)

### Purpose
Generated **expected-output dataset** for libm `sub` tests in “narrow” conversion scenarios.  
It records expected subtraction results and FP status behavior across formats and rounding modes.

### Important symbols/configuration seen
- Test case headers: `sub <lhs> <rhs>` (e.g., `sub 0 0`, `sub max max`, `sub max -max`).
- Per-result line format:
  - `= sub <rounding> <target-format>:arg_fmt(...) <a> <b> : <expected> : <flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Float formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Expected status markers:
  - `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`
  - `plus_infty`, `minus_infty`
  - `xfail:ibm128-libgcc` (expected failure annotation for specific backend/toolchain behavior).
- Explicit signed-zero checks: `0x0p+0` vs `-0x0p+0`.

### Dependencies and integration role
- Depends on glibc/libm test harness that parses this textual oracle.
- Tied to platform FP ABI/type support (notably extended and 128-bit formats).
- `xfail:ibm128-libgcc` indicates dependency on libgcc implementation details.
- Acts as a **golden baseline** in regression testing: computed runtime results are compared against this file.

### Risks
- Very architecture/toolchain sensitive; easy false positives when FP backend changes.
- `xfail` entries can hide real regressions if not periodically revalidated.
- Huge generated text is difficult to review manually and prone to noisy diffs.
- Chunk is partial and truncates mid-record, so conclusions are limited to observed patterns only.

### Study notes
- Read by grouping:
  1. zero/sign-zero behavior,
  2. max/−max overflow behavior,
  3. cross-precision narrowing effects.
- Key recurring theme: different rounding modes change overflow destination (`±infty` vs saturated finite) and errno expectations.
- Signed-zero behavior is explicitly validated and differs by rounding direction in exact-cancel cases.

### Chunk 2: `chunk-178c98463450-00002-of-00010`

## `sources/base-system/glibc/math/auto-libm-test-out-narrow-sub` (chunk `178c98463450-00002-of-00010`)

### Purpose
This chunk is generated expected-output data for glibc/libm subtraction (`sub`) tests in the “narrow” path, covering many operand magnitudes and edge cases (overflow, underflow, signed zero, infinities) across rounding modes and floating-point formats.

### Important symbols / configuration visible
- `= sub <rounding> <format>:arg_fmt(...) <a> <b> : <result> : <flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status markers/flags: `inexact`, `overflow`, `underflow`, `errno-erange`, `underflow:before-rounding`, `minus_infty`, `plus_infty`
- Expected-failure annotations: `xfail:ibm128-libgcc`
- Scenario labels in-stream: e.g. `sub -max -max`, `sub min min missing-underflow:arg-ibm128`, `sub min -min ...`

### Dependencies and assumptions
- Depends on glibc math test harness conventions for output parsing/comparison.
- Encodes behavior tied to IEEE-754 rounding and exception semantics.
- Depends on target-specific floating-point implementations (`intel96`, `m68k96`, `ibm128`) and libgcc behavior (notably IBM long double backend).

### Integration role
- Acts as golden/reference output for regression testing.
- Lets CI detect semantic changes in subtraction results, exception flags, and errno behavior per architecture/format.
- Documents known platform-specific divergences via `xfail` rather than failing whole test runs.

### Risks
- High brittleness: tiny formatting or expected-flag changes can cause large diff noise.
- `xfail:ibm128-libgcc` entries can hide real regressions if they become outdated.
- Architecture-dependent expectations increase maintenance burden and portability confusion.
- Chunk is partial (starts/ends mid-stream), so local interpretation can miss surrounding test intent/group boundaries.

### Study notes
- The data heavily stresses boundary arithmetic: max finite values, near-cancellation, and subnormal transitions.
- Signed-zero behavior is explicitly validated (`-0x0p+0` vs `0x0p+0`) under directed rounding.
- Underflow handling distinguishes generic underflow from `underflow:before-rounding`; this is important for standards-compliance checks.
- `arg_fmt(...)` clearly parameterizes generated cases, but exact field semantics are not defined in this chunk alone.

### Chunk 3: `chunk-178c98463450-00003-of-00010`

## `sources/base-system/glibc/math/auto-libm-test-out-narrow-sub` (chunk 3/10)

- **Purpose**: This chunk is expected-output data for glibc/libm `sub` narrow tests, focused on extreme-magnitude subtraction near subnormal/underflow boundaries and signed-zero behavior.
- **Key symbols/patterns**: Repeated records use `= sub <rounding> <format>:arg_fmt(...) <a> <b> : <result> : <flags>`.  
  Important fields seen here: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`; rounding modes `downward`, `tonearest`, `towardzero`, `upward`; flags `inexact`, `underflow`, `underflow:before-rounding`, `errno-erange`, `errno-erange-ok`, `underflow-ok:arg-ibm128`; expected-failure tags `xfail:ibm128-libgcc`; diagnostics like `missing-underflow:arg-ibm128`.
- **Configuration/behavior encoded**: The file captures per-format/per-rounding expected differences for identical operand pairs, including platform ABI quirks (notably IBM long double behavior and errno handling).
- **Dependencies**: Depends on glibc libm-test generation conventions, floating-point environment semantics (rounding modes, exception flags), architecture-specific long-double formats, and libgcc behavior for `ibm128`.
- **Integration role**: Serves as a golden-output oracle consumed by the libm test harness; regressions are detected by diffing runtime results against these lines.
- **Risks**: High brittleness across toolchain/architecture updates; `xfail` and `missing-underflow` markers can mask real fixes/regressions if not periodically revalidated; huge repetitive output is hard to review manually.
- **Study notes**: In this chunk, the dominant scenarios are `min`, `min_subnorm`, and sign-flipped variants, showing how tiny perturbations change signed-zero vs minimal subnormal results under different rounding modes. The recurring `arg-ibm128` annotations indicate a known hotspot for conformance differences.

### Chunk 4: `chunk-178c98463450-00004-of-00010`

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-sub` (chunk 4/10)

- **Purpose**
  - This chunk is a generated **expected-output dataset** for `sub` (floating-point subtraction) tests in glibc/libm, not executable source logic.
  - It enumerates expected results across formats and rounding modes, especially around **subnormal/underflow boundaries**.

- **Important symbols/configuration seen**
  - Operation/mode tags: `sub`, `downward`, `tonearest`, `towardzero`, `upward`.
  - Format tags: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Input encoding helper: `arg_fmt(...)` (compact argument descriptor for exact test values).
  - Status/exception annotations: `inexact`, `underflow`, `errno-erange`, `underflow-ok:*`.
  - Known-issue markers: `xfail:ibm128-libgcc`, `missing-underflow:arg-ibm128`.

- **Dependencies and coupling**
  - Depends on the libm test harness/parser understanding this line format and comparing runtime results against these expectations.
  - Coupled to target floating-point ABI/format behavior (notably IBM 128-bit and extended-precision variants).

- **Integration role**
  - Acts as oracle data for regression tests validating subtraction semantics, exception flags, signed-zero behavior, and rounding-direction correctness per format.

- **Risks / review flags**
  - `xfail:*` and `*-ok` allowances can hide regressions if over-broad.
  - Architecture-specific divergence is heavy here; port/toolchain changes (esp. `ibm128-libgcc`) may invalidate expectations.
  - This is a **partial chunk**; global context (file header/generation metadata) is missing, so interpretation of policy markers is incomplete.

- **Study notes**
  - Most valuable regions in this chunk are cases near `min`, `min_subnorm`, and mixed-sign tiny operands, where rounding and signed zero differ by mode.
  - For follow-up analysis, group by `(format, rounding mode)` and track where expected flags differ (`underflow`, `errno-erange`, `xfail`).

### Chunk 5: `chunk-178c98463450-00005-of-00010`

### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-narrow-sub` (chunk `178c98463450-00005-of-00010`)

- **Purpose**
  - This chunk is auto-generated **test output data** for `sub` (floating-point subtraction) in glibc/libm narrow tests, not hand-written logic.
  - It records expected results across rounding modes and FP formats for edge-case operands near `min`, `min_subnorm`, and their negations.

- **Important symbols / format**
  - Line schema is consistent:  
    - `= sub <roundmode> <fp-format>:arg_fmt(...) <lhs> <rhs> : <result> : <exceptions>`
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Scenario headers like `sub 0x1.000001p0 -min`, `sub ... min_subnorm`, `sub ... -min_subnorm` separate operand families.
  - Exception flag shown here is overwhelmingly `inexact`.

- **Observed behavior in this chunk**
  - Tiny addends/subtrahends near minimum normal/subnormal exponents mainly produce 1-ULP direction-dependent differences.
  - `upward` and `downward` frequently diverge as expected; `tonearest` often matches representable-nearest midpoint policy.
  - Sign-sensitive behavior is explicitly exercised (positive and negative base operands and tiny terms).

- **Dependencies**
  - Depends on glibc math test-generation/harness pipeline and IEEE-754 rounding-mode control.
  - Output is architecture-sensitive due to distinct long-double encodings (`intel96`, `m68k96`, `ibm128`, `binary128`).

- **Integration role**
  - Acts as a golden/reference artifact for regression validation of libm subtraction semantics across targets and rounding modes.
  - Useful for detecting silent math behavior changes after toolchain, ABI, or libm algorithm updates.

- **Risks / maintenance concerns**
  - Very large, repetitive golden output is hard to review manually; failures can be noisy.
  - Architecture/ABI-specific expectations can cause false alarms if environment differs from generation baseline.
  - Chunk boundaries cut context (this chunk starts/ends mid-stream), so standalone interpretation should avoid absolute conclusions.

- **Study notes**
  - Treat `arg_fmt(...)` as generator metadata (parameterized operand construction); decode with generator source when needed.
  - For debugging mismatches, group first by scenario header, then by rounding mode, then by FP format to isolate true semantic drift vs format-specific ULP effects.

### Chunk 6: `chunk-178c98463450-00006-of-00010`

## Chunk Research Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-sub` (bytes 1310720–1572864)

### Purpose
This chunk is generated **expected-output data** for glibc/libm subtraction tests (`sub`) in the “narrow” test set. It records exact per-format, per-rounding-mode results and FP exception status (mostly `inexact`) for boundary-sensitive cases.

### Important Symbols / Configuration
- `sub ...` lines define a test scenario, often around values near `±1.0` plus/minus tiny terms (`min`, `min_subnorm`, and their negatives).
- `arg_fmt(...)` appears to encode generated argument metadata (likely class/exponent/precision parameters), e.g. `arg_fmt(0,1,-126,53)`.
- Rounding modes covered:
  - `downward`
  - `tonearest`
  - `towardzero`
  - `upward`
- Floating formats covered:
  - `binary32`, `binary64`
  - `intel96`, `m68k96`
  - `binary128`, `ibm128`
- Status flag shown repeatedly: `inexact`.

### Dependencies
- Depends on libm test-generation/harness conventions (format of `sub`, `arg_fmt`, and rounding-mode blocks).
- Depends on target floating ABI support (notably distinct long-double families like `intel96`, `ibm128`).
- Depends on IEEE-754 rounding/exception behavior and fenv semantics.

### Integration Role
- Acts as a **golden reference artifact** for regression testing subtraction correctness across platforms and FP formats.
- Used to detect behavior drift in rounding and exception signaling near representational limits (min normal/subnormal boundaries).

### Risks / Maintenance Concerns
- Very large, repetitive generated data: manual edits are error-prone.
- Platform-format differences (`intel96` vs `ibm128`, etc.) can create noisy diffs if regeneration environment changes.
- High sensitivity to toolchain/runtime FP behavior; accidental environment changes can invalidate expected outputs.
- This is a partial chunk ending mid-line, so scenario completeness must be verified from adjacent chunks before conclusions on coverage.

### Study Notes
- Strong focus on cancellation/ULP-edge behavior around `1.0` and `-1.0` with extremely small magnitudes.
- Observed directional asymmetry is consistent with rounding mode semantics:
  - For `x - tiny_positive`, `downward/towardzero` often step below exact representable value while `upward` can retain/increase.
  - Sign-flipped inputs (`-x`, negative tiny terms) invert which modes move away/toward zero.
- Nearly every case reports `inexact`, confirming these are deliberate non-exact representability probes.

### Chunk 7: `chunk-178c98463450-00007-of-00010`

## `sources/base-system/glibc/math/auto-libm-test-out-narrow-sub` (CHUNK `00007/00010`)

### Purpose
This chunk is generated **expected-output data** for glibc/libm subtraction narrow tests, not implementation code.  
It enumerates how `sub` should round and raise flags for tiny deltas around `±1` across multiple floating-point formats.

### Important Symbols / Configuration in This Chunk
- Record shape is consistent:
  - `= sub <rounding-mode> <fp-format>:arg_fmt(...) <x> <y> : <expected> : <exceptions>`
- Rounding modes covered:
  - `downward`, `tonearest`, `towardzero`, `upward`
- FP formats covered repeatedly:
  - `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Edge-case labels appear between blocks:
  - `min_subnorm`, `-min_subnorm`, `min`, `-min`
- Exception flag seen throughout:
  - `inexact` (dominant in this chunk)
- `arg_fmt(...)` parameters vary (`...,-149,...`, `...,-1074,...`, `...,-16383,...`, etc.), encoding per-case format/precision/exponent scenario for the generator/harness.

### Dependencies
- Depends on libm test harness/parser that understands this textual schema.
- Depends on IEEE-754 semantics and runtime rounding-mode control (`fenv`) for verification.
- Depends on target long-double representation differences (x87-like `intel96`, `m68k96`, IBM double-double `ibm128`, etc.).

### Integration Role
- Serves as a golden-reference slice for regression testing.
- Cross-checks subtraction behavior consistency across architectures and precision formats, especially for near-half-ULP and tiny-subtrahend cases.

### Risks
- Highly brittle to formatting/schema changes in test generators/parsers.
- Platform-specific FP representation or rounding-mode handling differences can cause noisy failures.
- Because this is a partial chunk, semantics near chunk boundaries (first truncated line, last truncated line) cannot be validated in isolation.

### Study Notes
- This chunk focuses on **rounding-direction divergence** when subtracting min/subnormal-scale values from numbers near `±1`.
- Useful pattern to inspect:
  - same operands across all rounding modes and formats, then compare expected outputs to spot ULP-step rules.
- Most value here is as a **machine-generated oracle**; manual editing would be risky.

### Chunk 8: `chunk-178c98463450-00008-of-00010`

## File: `sources/base-system/glibc/math/auto-libm-test-out-narrow-sub` (chunk `178c98463450-00008-of-00010`)

### Purpose
This chunk is golden-output data for libm subtraction (`sub`) conformance tests, not implementation code. It records expected results for many edge-case inputs under different rounding modes and floating-point formats.

### Important symbols/configuration seen
- Record shape is consistent:  
  `= sub <rounding> <format>:arg_fmt(...) <lhs> <rhs> : <expected> : <exception>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- `arg_fmt(...)` parameter tuples vary heavily (examples include exponents like `-149`, `-1074`, `-16445`, `-16494`; precision-like values `24`, `53`, `64`, `65`).
- Exception status is overwhelmingly `inexact`.
- Scenario labels mark boundary families, e.g.:
  - `sub 0x1.0000000000000001p0 -min_subnorm`
  - `sub -0x1.0000000000000001p0 min`
  - `sub -0x1.0000000000000001p0 -min`

### Dependencies and assumptions
- Depends on IEEE-754 behavior and active floating-point environment semantics.
- Depends on architecture-specific long-double encodings (`intel96`, `m68k96`, `ibm128`), so expected outputs are format-specific.
- Consumed by glibc/libm test harness that parses this textual format and compares runtime results against it.

### Integration role
This file acts as an oracle in regression testing: runtime subtraction results must match these exact hex-float expectations (including direction-dependent last-bit differences and exception class).

### Risks
- Very high brittleness: tiny formatting/value drift can fail tests.
- Hard manual maintainability due to extreme volume and repetitiveness.
- Cross-platform divergence risk is explicit (different expected tails for `intel96`/`ibm128` etc.).
- Near-boundary cases around `±1` and min/subnormal magnitudes are sensitive to rounding-mode handling bugs.

### Study notes
- The chunk focuses on subtraction near representational boundaries, especially `x ± tiny` where tiny is min/min_subnorm-scale.
- Expected outputs show classic directional behavior: downward/towardzero often choose the lower-magnitude neighbor, upward chooses the next representable value when positive-direction rounding applies.
- Good candidate for tooling-based analysis (group by `format`, `arg_fmt`, rounding mode) rather than manual diff reading.

### Chunk 9: `chunk-178c98463450-00009-of-00010`

## Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-sub` (chunk `00009/00010`)

### Purpose
This chunk is generated expected-output data for `libm` subtraction tests, focused on **narrowing-sensitive edge cases** (values near 1.0 with tiny addends/subtrahends, subnormal-scale magnitudes, and precision boundaries).

### Important Symbols / Configuration
- Test case headers: `sub <a> <b>` (scenario seed values).
- Per-result lines follow a stable schema:
  - `= sub <rounding-mode> <fp-format>:arg_fmt(...) <a> <b> : <expected> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- `arg_fmt(...)` appears to encode generator metadata (exponent/precision-related parameters); exact field semantics are not explicit in this chunk.
- Frequent status flag: `inexact`; blank flag fields appear for exact/no-reported-exception cases.

### Dependencies
- Depends on IEEE-754 rounding/exception behavior.
- Depends on target long-double ABI variants (`intel96`, `m68k96`, `ibm128`, `binary128`).
- Consumed by glibc math test harness logic that compares runtime results to this golden output.

### Integration Role
- Serves as a **golden oracle** for subtraction behavior across formats and rounding modes.
- Helps detect regressions in:
  - narrowing conversions,
  - tie-breaking at ULP boundaries,
  - sign/direction-sensitive rounding near representable limits,
  - exception-flag behavior (`inexact`).

### Risks / Fragility
- Extremely large generated text; hard to review manually and prone to noisy diffs.
- Small toolchain/ABI/rounding-environment differences can cause widespread expected-output churn.
- Architecture-specific formats (`intel96` vs `m68k96` vs `ibm128`) increase false-positive risk if runtime format selection is misconfigured.
- Misinterpreting blank vs `inexact` flag fields can hide real regressions.

### Study Notes
- This chunk heavily exercises boundary families like:
  - `1 ± tiny` where tiny is around `2^-53`, `2^-64`, and nearby perturbed values.
  - subnormal-linked exponents (`-149`, `-1074`, `-16445/-16446/-16494`).
- The repeated matrix structure is intentional: same operands swept across rounding modes and FP formats to expose one-ULP directional differences.

### Chunk 10: `chunk-178c98463450-00010-of-00010`

## `sources/base-system/glibc/math/auto-libm-test-out-narrow-sub` (chunk `00010/00010`)

- **Purpose**
  - This chunk is generated oracle data for libm `sub` tests, enumerating expected subtraction results across floating formats and rounding modes.
  - It focuses on very small deltas around `1.0` (for example `±2^-64`, `±0xf.fffff...p-68`) where rounding direction and precision boundaries matter.

- **Important symbols / configuration observed**
  - Operation tag: `sub`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Format variants: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Case descriptor pattern: `arg_fmt(a,b,c,d)` plus exact hex inputs/outputs.
  - Exception marker: `: inexact` appears when expected IEEE-754 inexact is raised.
  - Group separators like `sub 0x... 0x...` indicate a new input pair block.

- **Dependencies / assumptions**
  - IEEE-754 rounding and exception behavior.
  - Target ABI-specific extended formats (`intel96`, `m68k96`, `ibm128`) and quad behavior.
  - Test harness/parser that interprets this text format and compares runtime results.

- **Integration role**
  - Acts as golden expected-output data for glibc math regression tests (specifically narrow subtraction cases).
  - Cross-architecture validation is embedded in one dataset, so platform-specific libm/fenv regressions can be detected by mismatches here.

- **Risks**
  - High brittleness: tiny formatting or rounding-rule changes can produce huge diffs.
  - Architecture-dependent long-double behavior can fail if build/runtime format assumptions differ from generator assumptions.
  - Because this is generated data, manual edits are error-prone and should generally be avoided.

- **Study notes**
  - The dominant pattern is boundary testing around one-ULP transitions near `1.0`, showing expected divergence by rounding mode.
  - `upward` often advances to the next representable value while `downward`/`towardzero` stay lower, with `tonearest` switching by tie/proximity.
  - As this is the final chunk, it appears to be the tail of a large auto-generated oracle rather than handwritten logic.
