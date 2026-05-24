# Research: sources/base-system/glibc/math/auto-libm-test-out-cacos

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-cacos`
Chunk count: 20

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00001-of-00020_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00002-of-00020_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00003-of-00020_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00004-of-00020_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00005-of-00020_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00006-of-00020_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00007-of-00020_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00008-of-00020_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00009-of-00020_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00010-of-00020_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00011-of-00020_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00012-of-00020_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00013-of-00020_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00014-of-00020_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00015-of-00020_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00016-of-00020_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00017-of-00020_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00018-of-00020_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00019-of-00020_research.md` |
| 20 | 4980736-5142489 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacos/chunk-22930a98ad9b-00020-of-00020_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-22930a98ad9b-00001-of-00020`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk-22930a98ad9b-00001-of-00020)

### Purpose
This chunk is an auto-generated expected-results table for `cacos` (complex arc-cosine) in glibc `libm` testing. It enumerates many input cases and records per-platform/per-rounding expected outputs and floating-point exception expectations.

### Important symbols/configuration seen
- Case headers like `cacos 0 -1.5` define one complex input pair.
- Result lines follow:
  - `= cacos <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags include:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
- Values are hexadecimal floating literals, including signed zero (`-0x0p+0`).

### Dependencies and assumptions
- Depends on glibc math test infrastructure that can:
  - Set/check IEEE-754 rounding modes.
  - Execute `cacos` across multiple precision formats/ABIs.
  - Verify errno/exception behavior.
- Data format assumes parser support for exact hex-float text and signed-zero handling.

### Integration role
- Acts as a golden oracle for regression testing of `cacos` implementations.
- Validates cross-architecture consistency and mode-dependent ULP-level differences.
- Helps ensure behavior at edge domains: zeros, ±1, subnormals, huge magnitudes, overflow-adjacent inputs.

### Risks / fragility
- Extremely large, repetitive generated data: hard to review manually; parser/tooling errors are a bigger risk than math logic here.
- Architecture-specific formats (`intel96`, `m68k96`, `ibm128`) can cause false failures if platform mapping is wrong.
- Rounding-mode and errno semantics are sensitive to runtime environment and FENV correctness.
- This chunk ends mid-record, so any standalone processing of this chunk alone is incomplete.

### Study notes
- Clear conjugation/sign symmetry is exercised (`+0/-0` and ±imaginary inputs).
- Near purely real unit points: expected `cacos(1+0i)=0` with signed-zero imaginary parts preserved.
- For large magnitudes, real part trends toward branch-limit values while imaginary magnitude grows; tiny real components can trigger underflow/`ERANGE`.
- Cross-format outputs differ by last bits as expected under rounding mode changes.

### Chunk 2: `chunk-22930a98ad9b-00002-of-00020`

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk `22930a98ad9b-00002-of-00020`)

**Purpose**
- This chunk is an auto-generated numeric oracle for `cacos` (complex arc-cosine) in glibc/libm tests.
- It records expected outputs and floating-point exception expectations for many input pairs, formats, and rounding modes.

**Important Symbols / Configuration Seen**
- Test record pattern:  
  `= cacos <rounding> <format> <x_re> <x_im> : <y_re> <y_im> : <status flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations: `inexact-ok`, `underflow`, `errno-erange-ok`, and occasional `xfail:ibm128-libgcc`.

**Dependencies / Coupling**
- Depends on glibc libm test harness semantics for rounding-mode control and per-format comparison.
- Depends on architecture-specific long double / quad variants (`intel96`, `m68k96`, `ibm128`) and their runtime behavior.

**Integration Role**
- Acts as expected-result data for regression testing `cacos` correctness and exception behavior.
- Encodes cross-platform tolerances/expectations directly in golden-output form, including known expected failures.

**Notable Behaviors in This Chunk**
- Heavy coverage of sign/near-zero/subnormal boundaries (`±0`, very tiny values like `0x8p-152`, `0x4p-1076`, `0xf.8p-16388`).
- Consistent branch-cut/sign behavior checks via mirrored positive/negative imaginary inputs.
- For inputs near real values beyond `|x|>1` (e.g., `±1.5`), expected tiny real parts and nonzero imaginary parts include underflow/errno expectations in some formats.
- Rounding-mode-dependent ULP differences are explicitly enumerated.

**Risks / Maintenance Concerns**
- Very brittle to implementation or toolchain changes; tiny ULP shifts can produce large diff noise.
- Format-specific `xfail` markers (notably `ibm128-libgcc`) can hide regressions if not periodically revalidated.
- Large generated files are hard to review manually; accidental regeneration with changed settings can mask real behavior changes.

**Study Notes**
- Treat this as data, not algorithm source; pair it with the `cacos` implementation and test generator scripts for root-cause analysis.
- When debugging failures, first isolate by `(format, rounding mode, sign of imag input)` since those dimensions drive most divergences here.

### Chunk 3: `chunk-22930a98ad9b-00003-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk `00003/00020`, bytes `524288-786432`)

- **Purpose**
  - This is generated expected-output data for glibc `cacos` (complex arc-cosine) libm tests, not implementation code.
  - It records per-case reference outputs across FP formats and rounding modes.

- **Important symbols/configuration in this chunk**
  - Repeated record form:  
    `= cacos <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : inexact-ok`
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tag is consistently `inexact-ok` in this segment, indicating inexact is expected/accepted for these vectors.

- **What this chunk is exercising**
  - Heavy coverage around branch-sensitive points:
    - Inputs near `±1` and `±0` (including signed zero).
    - Very small/subnormal-like magnitudes (`...p-1000`, `...p-10000`, `...p-16385`, `...p-1076` etc.).
    - Slightly out-of-domain real parts for real acos (`0x1.000002p0`, `-0x1.000002p0`) with tiny imaginary parts.
  - Cross-checks sign behavior of imaginary outputs around branch cuts and endpoint behavior (`0`, `π/2`, `π`-adjacent real outputs).

- **Dependencies / integration role**
  - Depends on glibc’s auto-libm-test generation pipeline and the test runner/parser that consumes these golden lines.
  - Serves as architecture/format-aware oracle data for regression checks in `math` testing; used to validate platform-specific long-double/quad variants and rounding-mode conformance.

- **Risks / caveats**
  - Large autogenerated golden files are hard to review manually; subtle regressions can hide in bulk numeric diffs.
  - `inexact-ok` tolerances reduce strictness on exception behavior, so correctness is primarily numerical/output-sign based here.
  - Platform-format differences (`intel96` vs `m68k96` vs `ibm128`) can produce noisy diffs if toolchains/format assumptions change.

- **Study notes**
  - Treat this as **spec data**, not algorithm source.
  - For future debugging, focus on:
    1. rounding-mode deltas for the same input/format,
    2. sign-of-zero and sign of imaginary component near `±1`,
    3. consistency across extended/quad formats for extreme exponents.

### Chunk 4: `chunk-22930a98ad9b-00004-of-00020`

### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cacos` (bytes 786432–1048576)

**Purpose**
- This chunk is autogenerated expected-output data for `cacos` (complex arc-cosine) libm tests.
- It encodes reference results across floating formats and rounding modes, including expected exception/errno behavior.

**Important symbols / configuration in this chunk**
- Function under test: `cacos`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags: `inexact-ok`, plus occasional `underflow` and `errno-erange-ok`.
- Test vectors emphasize boundary/near-boundary inputs:
  - Real parts around `±1`, `±1.000002`, `±1.0000000000001`.
  - Tiny real/imag parts (`0x1p-52`, `0x1.fp-1025`, `0xf.8p-1028`, signed zero variants).

**Dependencies**
- Consumed by glibc’s auto-libm test harness/parser (not shown in this chunk).
- Depends on platform FP semantics: rounding mode control, format-specific precision, subnormal/underflow handling, and errno/exception conventions.

**Integration role**
- Acts as golden/reference data for regression checks of `cacos` implementations.
- Ensures cross-architecture consistency where possible while allowing format-specific last-bit differences and flagged conditions.
- Validates both numeric outputs and floating-point side effects (inexact/underflow/errno).

**Risks / fragility**
- Very sensitive to last-bit changes; legitimate algorithm improvements can require broad expected-data regeneration.
- Architecture-dependent formats (`intel96`, `m68k96`, `ibm128`) increase maintenance complexity and potential CI divergence.
- Dense autogenerated text is hard to review manually; accidental drift is difficult to detect without tooling.
- This is a partial chunk, so file-level metadata/generation provenance is not visible here.

**Study notes**
- The dataset heavily exercises branch-cut-adjacent behavior of complex `acos` near real-axis endpoints (`±1`) with tiny imaginary perturbations.
- Sign handling is explicitly tested (`+0.0` vs `-0.0`, positive/negative tiny imaginaries), useful for checking conjugation and signed-zero behavior.
- Repeated matrices across rounding modes/formats suggest systematic generation from a common template; differences mostly appear in ulp-level rounding and underflow-tagged tiny results.

### Chunk 5: `chunk-22930a98ad9b-00005-of-00020`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk `00005/00020`)

- **Purpose**: This chunk is autogenerated numeric oracle data for `cacos` (complex arc-cosine) in glibc libm tests, not implementation code.
- **Data shape / symbols**:
  - Case header lines like `cacos <real> <imag>`.
  - Expected-result lines prefixed by `= cacos <rounding> <format> ... : <out_real> <out_imag> : <flags>`.
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations include `inexact-ok`, and sometimes `underflow errno-erange-ok`.
- **What this chunk focuses on**:
  - Boundary and near-boundary inputs around `±1` (e.g., `0x1p+0`, `0x1.0000000000001p+0`, negatives).
  - Signed-zero behavior (`0.0` vs `-0.0`) in both real/imag components.
  - Very small/subnormal imaginary parts (`0x2p-64`, `0x4p-1076`, `0xf.8p-16388`, etc.).
  - Symmetry/conjugation-sensitive cases (`x + i0`, `x - i0`, `±tiny i`).
- **Dependencies / integration role**:
  - Consumed by the libm test harness as expected outputs for cross-format, cross-rounding verification of `cacos`.
  - Encodes architecture/format-specific tolerances and exception expectations.
- **Risks / maintenance concerns**:
  - Highly brittle golden data: small algorithm or constant changes can cause massive diffs.
  - Platform-specific nuances (especially `ibm128` and extended precision) can hide regressions if flags are overly permissive.
  - Exception-policy drift risk: `underflow/errno` allowances must stay aligned with current libc semantics.
- **Study notes**:
  - Treat this as a conformance matrix, not logic.
  - Best way to review is by patterns: branch-cut behavior near `±1`, sign-of-zero propagation, and rounding-direction monotonicity across formats.

### Chunk 6: `chunk-22930a98ad9b-00006-of-00020`

### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cacos` (bytes `1310720-1572864`)

**Purpose**
- This chunk is generated expected-output data for glibc `libm` tests of `cacos` (complex arc-cosine), not implementation code.
- It records reference results for many input edge cases across floating formats and rounding modes.

**Important symbols / configuration observed**
- Function label: `cacos`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations: `inexact-ok`, `underflow`, `errno-erange-ok`.
- Input/output are hex-float pairs (complex real/imag components), e.g. `cacos <re> <im>` and expected `<out_re> <out_im>`.

**Dependencies**
- Depends on glibc libm test harness/parser for this auto-generated format.
- Depends on architecture-specific long-double formats and FP environment behavior (`fenv` rounding, exception/errno behavior).

**Integration role**
- Acts as a cross-platform oracle used by automated math regression tests.
- Encodes tolerated/expected rounding differences per mode and per FP format, especially near branch points and tiny magnitudes.

**Risks**
- Very brittle to algorithm or constant changes: tiny ULP shifts can cause wide diff/failures.
- High maintenance cost if regenerated without strict reproducibility.
- Easy to misread manually due to dense repeated lines and per-ABI variation.
- This is a partial chunk: starts/ends mid-stream, so full case grouping context is incomplete here.

**Study notes**
- Strong focus on boundary cases around `±1`, signed zero (`0.0` vs `-0.0`), and subnormals (`0x4p-1076`, `0xf.8p-16388`, etc.).
- Sign of imaginary output tracks branch-cut behavior and signed-zero inputs.
- Some cases explicitly expect underflow + `ERANGE`, notably for extremely small imaginary outputs near `|x|>1`.

### Chunk 7: `chunk-22930a98ad9b-00007-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk `chunk-22930a98ad9b-00007-of-00020`)

- **Purpose:** This chunk is generated expected-output data for glibc `libm` complex arccos tests (`cacos`). It enumerates exact/rounded reference results across formats, rounding modes, and edge-case inputs.
- **Important symbols/configuration:**  
  - Function under test: `cacos`  
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`  
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`  
  - Status tags: `inexact-ok`, plus occasional `underflow` and `errno-erange-ok`  
  - Inputs are complex components in hex float form (e.g., around `±1`, `±0`, subnormals like `0x1.fp-1025`, `0xf.8p-1028`)
- **Dependencies:** Depends on glibc libm test-generation and parsing infrastructure plus platform FP semantics (rounding control, exception/errno behavior, long-double format variants).
- **Integration role:** Serves as a golden-results corpus for regression testing `cacos` correctness and IEEE-754 behavior per target format/rounding mode; helps catch ULP/sign/exception regressions across architectures.
- **Risks in this area:**  
  - Extremely sensitive to tiny rounding/sign-bit differences, especially signed zero and near-branch-cut values.  
  - Architecture-specific long-double encodings (`intel96`, `m68k96`, `ibm128`) can diverge and create false positives if toolchain/runtime assumptions shift.  
  - Underflow+`errno` expectations are present for some subnormal-adjacent cases; behavior mismatches are easy to introduce.  
  - File is massive/generated; manual edits are high-risk and hard to review.
- **Study notes:**  
  - Record pattern is consistent: header-like input line (`cacos <re> <im>`) followed by many expectation lines (`= cacos <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`).  
  - This chunk concentrates on boundary neighborhoods around `Re(z)≈±1` with tiny imaginary parts and ultra-small magnitudes, where branch/rounding behavior is most fragile.  
  - Chunk is a partial slice (starts/ends mid-stream), so full case grouping/context must be reconstructed from adjacent chunks.

### Chunk 8: `chunk-22930a98ad9b-00008-of-00020`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cacos` (bytes `1835008-2097152`)

- **Purpose**
  - This chunk is generated golden-output data for `cacos` (complex arc-cosine) in glibc libm tests. It records expected results per floating format and rounding mode, including exception/errno expectations.

- **Important symbols/configuration observed**
  - Record pattern:  
    `= cacos <rounding> <fp-format> <real-in> <imag-in> : <real-out> <imag-out> : <status>`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tags include `inexact-ok`, `underflow`, `errno-erange-ok`.
  - Inputs stress branch boundaries and signed-zero behavior: around `±1`, `±0`, tiny/subnormal values (`0x8p-152`, `0xf.8p-1028`, `0x1p-113`, `0x1.fp-16385`), and slightly out-of-domain reals (`1.00000...p+0` with tiny imaginary parts).

- **Dependencies**
  - Depends on glibc libm test harness output format and on target FP ABI behavior (notably long-double variants: x87-style `intel96`, `m68k96`, IBM long double, IEEE quad).
  - Implicitly depends on IEEE-754 rounding semantics and libc errno/exception conventions.

- **Integration role**
  - Acts as a platform-sensitive oracle used by automated libm regression tests to verify `cacos` numerics and floating-point side effects across architectures/rounding modes.

- **Risks**
  - Extremely brittle to tiny last-bit changes in algorithms or FPU behavior.
  - Cross-architecture false deltas are likely if type mapping/ABI assumptions differ.
  - Chunk starts/ends mid-stream (e.g., truncated leading token), so local parsing without full file context can misclassify boundaries.

- **Study notes**
  - Clear symmetry checks are embedded: sign flips for imaginary input and signed zero, behavior near branch cuts at `Re(z)=±1`, and expected real part tending toward `0`, `π/2`, or `π` depending on region.
  - Useful for deriving parser rules and for targeted differential testing of edge-case `cacos` implementations.

### Chunk 9: `chunk-22930a98ad9b-00009-of-00020`

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk-22930a98ad9b-00009-of-00020)

**Purpose**
- Generated oracle/output data for `libm` complex arccos (`cacos`) conformance tests.
- Captures expected results across rounding modes, FP formats, and edge-domain inputs near branch points (`Re(z)≈±1`, tiny signed imaginary parts).

**Important symbols/configuration seen**
- Function under test: `cacos`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers: `inexact-ok`, plus cases with `underflow` and `errno-erange-ok`.
- Inputs emphasize:
  - signed zero imag parts (`0x0p+0`, `-0x0p+0`),
  - subnormals/tiny values (`0x8p-152`, `0x4p-1076`, `0xf.8p-16388` and signed variants),
  - real parts at/near critical values (`±1`, `±1.000002`, `±1.0000000000001`, etc.).

**Dependencies / integration role**
- This is not algorithm code; it is test baseline data consumed by glibc’s libm test harness.
- Integrates with architecture-specific floating-point behavior checks (notably long-double variants and alternate 128-bit formats).

**Risks / fragility**
- Highly sensitive to FP environment details (rounding mode, format, errno/exception policy).
- Cross-platform drift risk: `intel96`/`m68k96`/`ibm128` expectations can diverge with toolchain or ABI changes.
- Branch-cut/sign-of-zero behavior is easy to regress silently without these exhaustive cases.

**Study notes**
- Strong focus on boundary behavior:
  - Near `Re(z)=1`: real part tends to `0`, imaginary part tracks signed tiny terms.
  - Near `Re(z)=-1`: real part tends to `π`, with corresponding signed tiny imaginary parts.
  - Around interior boundary values, many outputs cluster near `π/2` with tiny signed imaginary components.
- Repeated +0/-0 imag variants confirm correct branch-side selection for complex logarithm/square-root internals.
- Underflow-tagged rows mainly occur when expected real component is extremely tiny in out-of-domain-adjacent cases (`|Re(z)|>1` with minuscule imaginary part).

### Chunk 10: `chunk-22930a98ad9b-00010-of-00020`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk `00010/00020`)

### Purpose
This chunk is autogenerated **expected-output data** for glibc `libm` tests of `cacos` (complex arc-cosine).  
It records per-case reference results across floating formats and rounding modes, including expected FP exception/errno behavior.

### Important Symbols / Structure
- Record pattern (dominant):
  - `= cacos <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : <flags>`
- Rounding modes:
  - `downward`, `tonearest`, `towardzero`, `upward`
- Formats:
  - `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status flags seen:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
- Case headers/grouping markers appear as plain lines like:
  - `cacos <real> <imag>`

### Dependencies / Assumptions
- Depends on glibc libm test harness parsing this exact text schema.
- Depends on architecture/ABI-specific long-double formats (`intel96`, `m68k96`, `ibm128`, `binary128`).
- Depends on IEEE-754 environment behavior:
  - rounding mode control
  - signed-zero semantics
  - underflow + errno policy

### Integration Role
- Serves as a **golden baseline** for regression testing `cacos` implementations.
- Validates correctness at hard numerical boundaries:
  - near `±1`, just outside domain edges, tiny/subnormal imaginary parts (`-0x4p-1076`, `-0xf.8p-16388`), and `±0.0`.
- Verifies branch-cut/sign behavior and rounding-direction-sensitive last-bit differences.

### Risks / Fragility
- Extremely large, repetitive numeric corpus: hard to review manually; accidental edits are high-risk.
- Platform-format divergence risk: expected values differ subtly by format/rounding, so mismatched test configuration can cause noisy failures.
- This chunk ends mid-line (`... inexact-ok under`), indicating chunk boundary truncation; parsing must rely on full file, not chunk-local completeness.
- `errno-erange-ok` appears only in some format/magnitude combinations, so policy drift in libm/errno handling can create selective regressions.

### Study Notes
- Strong emphasis on:
  - signed zero propagation in imaginary outputs
  - branch behavior around `real = ±1`
  - consistency of monotonic rounding-direction changes in ulp-level tails
- Useful way to analyze:
  1. Group by input family (`±1`, near-`±1`, `0`, `±0.ffffff`, `±0.5`).
  2. Compare same case across rounding modes.
  3. Compare same case across formats to isolate representation-specific expectations.

### Chunk 11: `chunk-22930a98ad9b-00011-of-00020`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk-22930a98ad9b-00011-of-00020)

### Purpose
This chunk is generated expected-output data for `cacos` (complex arc-cosine) tests in glibc/libm. It records per-case reference results and expected floating-point exception behavior across formats and rounding modes.

### Important symbols / format
- `cacos <real> <imag>`: starts a test input case (complex input components in hex-float).
- `= cacos <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`: expected result line.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status flags seen: `inexact-ok`, `underflow`, `errno-erange-ok`.

### Dependencies
- Depends on glibc libm test-generation pipeline (auto-generated file, not hand-authored).
- Consumed by libm test harness that validates numeric outputs plus FP/errno behavior.
- Implies architecture-specific long-double backends are in scope (`intel96`, `m68k96`, `ibm128`, `binary128`).

### Integration role
This file is a golden-reference artifact used during regression testing of `cacos`. It ensures implementation changes do not alter:
- correctly rounded outputs per rounding mode,
- signed-zero behavior,
- exception/errno behavior for tiny/subnormal and near-branch inputs,
- cross-format consistency.

### Risks / gotchas
- Very sensitive to platform FP environment and long-double ABI; mismatches can look like regressions.
- `errno-erange-ok` and underflow expectations can differ by backend behavior if test environment is not aligned.
- Huge generated output is hard to review manually; accidental regeneration with different toolchain/options can create noisy diffs.

### Study notes
- This chunk heavily stresses edge regions: near zero, signed zero, tiny/subnormal imaginary parts, and near `±1` on the real axis.
- Clear conjugate/sign symmetry patterns appear (imaginary output sign flips with input imaginary sign).
- Near-branch behavior is explicit: tiny imaginary perturbations produce tiny signed imaginary outputs while real parts sit near expected constants (e.g., around `pi/2`, `0`, or `pi` depending on input region).

### Chunk 12: `chunk-22930a98ad9b-00012-of-00020`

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

### Chunk 13: `chunk-22930a98ad9b-00013-of-00020`

## `sources/base-system/glibc/math/auto-libm-test-out-cacos` (CHUNK `chunk-22930a98ad9b-00013-of-00020`)

- **Purpose**
  - Generated expected-output dataset for glibc `libm` complex arccos tests (`cacos`), used to validate correctly rounded results, exception behavior, and errno behavior across FP formats and rounding modes.

- **Important symbols / structure**
  - Case header lines like `cacos <real> <imag>`.
  - Result lines follow a stable schema:  
    `= cacos <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status...>`.
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats covered repeatedly: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tags observed: `inexact-ok`, `underflow`, `errno-erange-ok`.

- **What this chunk emphasizes**
  - Dense coverage of tiny/subnormal and signed-zero inputs (`±0x0p+0`, `±0x8p-152`, `±0xf.8p-1028`, `0x4p-1076`, etc.).
  - Boundary-near-`±1` behavior (`0x0.ffffffffffffffffp0`, `-0x0.ffffffffffffffffp0`) and tiny imaginary perturbations (`±0x1p-63`).
  - Sign-sensitive imaginary output checks (including preservation/flip around `±0` imaginary parts).
  - Cross-format ULP-level differences in least-significant hex digits by rounding mode.

- **Dependencies / configuration context (implied by content)**
  - Depends on glibc libm test generator + runner, IEEE-754 rounding-mode control, and per-target FP ABI (notably distinct long-double encodings: x87/m68k/IBM128/IEEE128).
  - Depends on errno/exception policy in test harness (`ERANGE` expected on some underflow paths for some formats).

- **Integration role**
  - Acts as oracle data consumed by automated libm regression tests; catches numerical regressions in `cacos` implementations across architectures/toolchains.
  - Provides architecture-format-specific acceptance criteria rather than a single universal numeric answer.

- **Risks / maintenance concerns**
  - High brittleness: tiny backend/compiler/FPU behavior shifts can trigger many diffs.
  - Mixed underflow+errno expectations vary by format; easy to break when changing exception handling.
  - File is extremely repetitive and large; manual edits are error-prone and likely incorrect.
  - Chunk ends mid-record, so interpretation must avoid assuming case completeness.

- **Study notes**
  - Treat this as generated artifact, not hand-authored logic.
  - For debugging failures, first group by `<format, rounding mode, status tags>`, then inspect ULP/sign deltas.
  - Prioritize patterns near branch points (`±0`, near `±1`, subnormal imaginary parts), since this chunk concentrates there.

### Chunk 14: `chunk-22930a98ad9b-00014-of-00020`

## `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk `22930a98ad9b-00014-of-00020`)

**Purpose**
- This chunk is auto-generated expected-output data for `cacos` (complex arccos) tests in glibc `libm`.
- It records per-case reference results across floating-point formats and rounding modes, including expected exception/errno behavior.

**Important symbols/configuration visible**
- Function under test: `cacos`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Case/result schema appears as:
  - header-like input lines such as `cacos <real> <imag>`
  - expectation lines `= cacos <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Status flags include `inexact-ok`, `underflow`, and `errno-erange-ok`.

**Dependencies and assumptions**
- Depends on IEEE-754 behavior, fenv rounding control, and target-specific long-double formats.
- Coupled to glibc’s libm test harness/parser and errno/FP exception reporting rules.

**Integration role**
- Serves as a golden baseline for regression checks of complex `acos` correctness and numerics stability across architectures.
- Encodes ulp-level differences by rounding mode and type, preventing silent drift in math implementations.

**Observed numerical themes in this chunk**
- Heavy focus on edge regions: near `0`, near `±1`, subnormals, signed zero (`±0`), and tiny imaginary perturbations.
- Conjugation/sign behavior is exercised via mirrored `+imag`/`-imag` inputs.
- Endpoint behavior around `x=±1` shows tiny output components and frequent `inexact`; some formats also expect underflow+`ERANGE`.

**Risks / gotchas**
- Not human-maintainable by hand; accidental edits are hard to review and can invalidate many tests.
- Architecture-specific expectations (`intel96`/`m68k96`/`ibm128`) are easy to misinterpret as bugs if platform format differences are ignored.
- Signed-zero and rounding-mode sensitivity means parser/normalization changes can create false regressions.
- This is a partial chunk; conclusions should be merged with other chunks before making global claims.

### Chunk 15: `chunk-22930a98ad9b-00015-of-00020`

## `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk `00015`)
### Purpose
This chunk is auto-generated conformance output for `cacos` (complex arc-cosine) in glibc `libm`, enumerating expected results across many floating-point formats, rounding modes, and edge-case inputs.

### Important symbols/configuration in this chunk
- Test case header pattern: `cacos <real_in> <imag_in>`
- Per-mode result pattern:  
  `= cacos <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : <status>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status tags seen:
  - `inexact-ok`
  - `underflow errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure path)

### Dependencies
- Depends on glibc libm test harness and parser for this textual format.
- Relies on architecture/toolchain FP behavior (extended precision types, `ibm128`, rounding control, errno handling).
- Implicit dependency on IEEE-754 semantics including signed zero and subnormal handling.

### Integration role
- Acts as a golden-output artifact for regression checking `cacos`.
- Encodes cross-platform numeric expectations, including architecture-specific tolerance/exception behavior.
- Supports CI/port validation by catching behavior drift in rounding, underflow signaling, and sign-of-zero propagation.

### Risks and fragility points
- Extremely sensitive to platform FP details; harmless toolchain changes can produce diffs.
- `ibm128` has explicit expected failures; masking real regressions is possible if xfail scope is too broad.
- Underflow/`errno` expectations are precise and easy to break with implementation refactors.
- Large generated file size makes manual review difficult; parser robustness matters.

### Study notes
- This chunk heavily stresses near-zero and subnormal imaginary parts (`0x8p-152`, `0x4p-1076`, `0xf.8p-16388`) and signed zero combinations.
- Observed behavior is consistent with `cacos` near the origin: real part near `pi/2`, imaginary part sign-flips relative to input `imag`, with tiny-magnitude rounding/underflow differences by mode.
- Good focus areas for deeper review:
  - signed-zero behavior (`0.0` vs `-0.0`)
  - rounding-mode deltas in last bits
  - where `underflow errno-erange-ok` is expected versus plain `inexact-ok`
  - `ibm128` xfail entries around subnormal/zero-boundary cases.

### Chunk 16: `chunk-22930a98ad9b-00016-of-00020`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk-22930a98ad9b-00016-of-00020)

### Purpose
This chunk is an **auto-generated expected-output corpus** for glibc `libm` tests of `cacos` (complex arc-cosine), not implementation code.  
It records reference results and expected FP exceptions for many edge-case inputs.

### Important symbols / configuration seen
- Test record shape:
  - `= cacos <rounding> <fp-format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Rounding modes:
  - `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs:
  - `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status expectations:
  - `inexact-ok`, `underflow`, `errno-erange-ok`
  - Known expected failure tags like `xfail:ibm128-libgcc`
- Numeric patterns:
  - Frequent `0x1.921fb...p+0` (≈ π/2 real part)
  - Many subnormal/tiny inputs (`0x4p-1076`, `0xf.8p-16388`, `0x8p-152`)
  - Near-branch values around ±1 (`0x1p+0`, `0xf.fffffp-4`, `0xf.ffffffffffff8p-4`)

### Dependencies and integration role
- Depends on glibc’s libm test generator and target-format metadata.
- Consumed by the libm test harness as an oracle for correctness across:
  - architecture-dependent long-double formats
  - rounding-mode behavior
  - exception/errno semantics

### Risks / fragility points
- High susceptibility to platform/toolchain drift (especially `ibm128` + `libgcc`).
- Sign-of-zero and tiny imaginary parts are heavily validated; minor backend changes can fail many cases.
- Underflow/errno behavior differs by format, so false regressions are possible if environment expectations are misconfigured.

### Study notes
- This chunk focuses on **boundary/near-boundary complex inputs** and validates exact rounding-direction deltas in outputs.
- It is useful for understanding required numerical contracts (rounding + exception behavior), but not for understanding `cacos` algorithm internals directly.

### Chunk 17: `chunk-22930a98ad9b-00017-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk `22930a98ad9b-00017-of-00020`)

**Purpose**
- This chunk is generated **golden-output data** for glibc `libm` testing of `cacos` (complex arccos), not implementation code.
- It enumerates expected results for many edge and near-edge inputs, per rounding mode and FP format.

**Important symbols/configuration in this chunk**
- Function under test: `cacos`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
- Record shape is consistent:  
  `= cacos <rounding> <format> <re> <im> : <out_re> <out_im> : <flags>`
- Scenario headers like `cacos <re> <im>` mark grouped test vectors.

**Dependencies and integration role**
- Depends on glibc’s libm test generator/harness conventions (format names, rounding labels, flag expectations).
- Acts as expected-output input to regression tests; runtime test drivers compare computed `cacos` outputs against these lines.
- Integrates architecture-specific long-double behavior (`intel96`, `m68k96`, `ibm128`) into one canonical dataset.

**What this chunk specifically covers**
- Heavy focus on boundary-sensitive inputs:
  - real part near `±1` (`0xf.fffffp-4`, `0xf.ffffffffffff8p-4`, `0xf.fffffffffffffffp-4`, etc.)
  - tiny imaginary parts (`±0x8p-152`, `±0xf.8p-1028`, `±0x1p-105`)
  - signed-zero combinations (`±0x0p+0` in real/imag parts)
  - moderate imag inputs around `±0.5` with tiny real perturbations
- Cross-checks symmetry/sign behavior by pairing `+im`/`-im` and `+0`/`-0` cases.
- Includes underflow/errno expectations mainly in some `ibm128` cases.

**Risks / maintenance concerns**
- Very high sensitivity to:
  - rounding-mode handling
  - long-double ABI/format differences
  - errno/underflow policy differences across platforms
- File is mechanically generated and massive; manual edits are error-prone.
- This chunk is partial and ends mid-record (`... tonearest ibm128 0xf.8p-1028 0x8p`), so analysis must avoid assumptions beyond visible lines.

**Study notes**
- Useful invariants to verify while reading neighboring chunks:
  - Imaginary sign generally flips with input imaginary sign in conjugate-like pairs.
  - Near `x=1`, real output tends toward `0`; near `x=-1`, real output tends toward `π`.
  - Signed-zero handling is explicitly tested and preserved in outputs.
- If debugging failures, first localize by `(format, rounding mode, near-±1 cases)` since most fragile mismatches appear there.

### Chunk 18: `chunk-22930a98ad9b-00018-of-00020`

### CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-cacos` (partial)

- **Purpose**
  - This chunk is auto-generated **expected-output data** for `cacos` (complex arc-cosine) in glibc libm testing.
  - It records exact hex results and status expectations across many FP formats and rounding modes.

- **Important symbols / configuration visible**
  - Function under test: `cacos`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations: `inexact-ok`, `underflow`, `errno-erange-ok`.
  - Record pattern:
    - Case header like `cacos <real> <imag>`.
    - Expected lines like `= cacos <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`.

- **Dependencies**
  - Depends on glibc’s libm test harness/parser for this output format.
  - Depends on platform FP behavior (rounding-mode support, long-double format family, exception/errno semantics).
  - Tied to architecture-specific representations (`intel96` vs `m68k96`, IEEE quad vs IBM long double).

- **Integration role**
  - Acts as a regression oracle for cross-architecture/libm validation.
  - Verifies numerically sensitive areas: near signed zero, subnormals (`0x8p-152`, `0x4p-1076`), tiny imaginary parts, and values near `±1`.
  - Confirms both value bits and floating-point side effects (inexact/underflow/errno behavior).

- **Risks / maintenance concerns**
  - Extremely brittle to last-bit changes; small algorithm/toolchain shifts can cause broad diffs.
  - Architecture-specific errno/underflow expectations may fail if FE/errno policy changes.
  - Manual editing risk is high due to scale/repetition; file should remain generator-owned.
  - This is a partial chunk ending mid-stream, so full-case grouping context is incomplete here.

- **Study notes**
  - Track by case header first, then compare per `(rounding, format)` matrix.
  - Use key anchors:
    - `0x1.921fb...` patterns (near `pi/2` real-part behavior).
    - Imaginary outputs around `±0xe.1a1b...p-4` for near-unit inputs.
    - Presence/absence of `underflow errno-erange-ok` as behavior signals.
  - For debugging failures, prioritize one format+rounding lane at a time (e.g., `binary64/tonearest`) before cross-format comparison.

### Chunk 19: `chunk-22930a98ad9b-00019-of-00020`

### CHUNK Notes — `auto-libm-test-out-cacos` (chunk-22930a98ad9b-00019-of-00020)

File: [sources/base-system/glibc/math/auto-libm-test-out-cacos](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/math/auto-libm-test-out-cacos)

- **Purpose**
  - This chunk is generated expected-output data for `cacos` (complex arc-cosine) tests in glibc/libm.
  - It enumerates expected results for many boundary-value inputs, not implementation logic.

- **Important symbols/configuration in this chunk**
  - Test record shape: `= cacos <rounding> <format> <real-in> <imag-in> : <real-out> <imag-out> : <flags>`.
  - Rounding modes exercised: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats exercised: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations repeatedly used: `inexact-ok`, plus frequent `underflow errno-erange-ok` near tiny imaginary components.
  - Input sweeps heavily target branch/boundary zones: values at/near `±1`, `±0`, tiny/subnormal magnitudes (`0x8p-152`, `0x4p-1076`, `0xf.8p-16388`), and sign-of-zero variants.

- **Dependencies / external coupling**
  - Coupled to glibc math test harness/parser that consumes this text format.
  - Coupled to target floating-point model/ABI per format (`intel96`, `ibm128`, etc.), including rounding-mode behavior and exception/errno conventions.

- **Integration role**
  - Acts as oracle data for regression/conformance testing of `cacos` across architectures and FP modes.
  - Verifies correct branch handling, signed-zero behavior, tiny-imaginary underflow paths, and 1-ulp-level rounding differences.

- **Risks / fragility**
  - Highly platform-sensitive: extended-precision formats and rounding semantics differ by target, so expected lines are architecture-dependent.
  - Easy false failures if runtime rounding mode, exception handling, or errno policy is misconfigured.
  - Large generated corpus is hard to review manually; accidental regeneration drift can hide real behavior changes.
  - Signed-zero and near-branch-cut cases are especially brittle and easy to regress.

- **Study notes from this chunk**
  - Clear pattern near `Re(z)=±1`: real output tends toward `0` or `π`, while tiny imaginary outputs carry branch/sign information.
  - Conjugate/sign symmetry is visible via paired `±imag-in` cases and corresponding `±imag-out`.
  - `upward`/`downward` often differ by last-bit hex increments, confirming strict rounding-mode sensitivity checks.
  - Underflow+`errno-erange-ok` appears for very small imaginary parts, especially in `binary32/64` and `ibm128` rows.

### Chunk 20: `chunk-22930a98ad9b-00020-of-00020`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk-00020/00020)

**Purpose**
- This chunk is generated **expected-output data** for glibc `libm` tests of complex arc-cosine (`cacos`), not implementation code.
- It encodes reference results for many edge inputs and floating-point environments, used to verify numerical correctness and exception behavior.

**Important symbols / configuration visible in this chunk**
- Test key format: `cacos <real> <imag>` followed by per-mode expectations.
- Per-line qualifiers include:
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tags: `inexact-ok`, `underflow`, `errno-erange-ok`.
- Numeric expectations are hex floating literals for deterministic bit-level comparison.

**Dependencies and assumptions**
- Depends on glibc’s libm test harness/parser that understands this textual oracle format.
- Depends on target-specific floating formats (`intel96`, `m68k96`, `ibm128`) and active IEEE-754 rounding mode control.
- Implies coupling to `fenv` behavior and errno policy in underflow cases.

**Integration role**
- Serves as a regression oracle for `cacos` across architectures and precisions.
- Validates both value correctness and side effects (inexact/underflow/errno), especially near difficult boundaries.

**Risks / fragility**
- Highly brittle to tiny algorithmic/constant changes: 1-ulp shifts can flip expected lines.
- Cross-platform variance risk is high for extended/IBM formats and subnormal handling.
- Large generated file size makes manual review difficult; accidental stale baselines are easy.
- Because this is a chunk-only view, generator metadata and neighboring section boundaries are not visible here.

**Study notes from this chunk**
- Heavy focus on edge cases:
  - Signed zeros (`0.0`, `-0.0`) and sign propagation in imaginary outputs.
  - Inputs near branch-sensitive regions (around `±1`, very small real/imag parts).
  - Subnormal/tiny magnitudes (`0x1p-112`, `0x8p-152`, `0x4p-1076`, `0xf.8p-16388`) with explicit underflow expectations.
  - Mixed finite complex points (e.g., `0.75+1.25i`, `-2-3i`) to cover general-domain behavior.
- Pattern confirms expected monotonic rounding differences between modes and format-specific last-bit divergence.
