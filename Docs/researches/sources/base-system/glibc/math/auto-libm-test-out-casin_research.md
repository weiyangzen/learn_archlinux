# Research: sources/base-system/glibc/math/auto-libm-test-out-casin

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-casin`
Chunk count: 20

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00001-of-00020_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00002-of-00020_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00003-of-00020_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00004-of-00020_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00005-of-00020_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00006-of-00020_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00007-of-00020_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00008-of-00020_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00009-of-00020_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00010-of-00020_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00011-of-00020_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00012-of-00020_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00013-of-00020_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00014-of-00020_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00015-of-00020_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00016-of-00020_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00017-of-00020_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00018-of-00020_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00019-of-00020_research.md` |
| 20 | 4980736-5088943 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casin/chunk-35ce2ac3977f-00020-of-00020_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-35ce2ac3977f-00001-of-00020`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk-35ce2ac3977f-00001-of-00020)

### Purpose
This chunk is generated expected-output data for `casin` (complex arc-sine) tests in glibc’s libm test suite. It acts as an oracle: for each input, rounding mode, and floating format, it records the expected result and exception/errno expectations.

### Key Symbols / Data Format
- Case header lines: `casin <real> <imag>` define the input complex value.
- Result lines follow pattern:  
  `= casin <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Common status flags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`

### Dependencies
- Depends on glibc’s auto-libm test generation/execution pipeline.
- Depends on target-specific floating-point format behavior (`long double` variants and IEEE/IBM formats).
- Uses libc/libm floating environment semantics (rounding mode + exception behavior).

### Integration Role
- Serves as regression baseline for `casin` correctness across architectures and precisions.
- Validates both numeric results and FP side effects (rounding-sensitive last bits, underflow, errno expectations).
- Helps detect platform-specific drift in complex math implementation.

### Risks / Fragility
- Very sensitive to tiny implementation or compiler/FPU changes; low-bit differences can break expectations.
- Cross-arch `long double` handling (`intel96`, `m68k96`, `ibm128`) is especially brittle.
- Mixed signaling (`underflow` + `errno-erange-ok`) can vary by toolchain/runtime policy.
- Chunk is partial and ends mid-record, so full-case continuity is not visible here.

### Study Notes
- Strong coverage of edge domains:
  - signed zero combinations (`±0, ±0`)
  - branch-boundary values (`±0.5, ±1, ±1.5`)
  - huge magnitudes (`2^50`, `2^500`, `2^5000`, near max exponent values)
  - tiny/subnormal magnitudes (underflow-triggering cases)
- Observable invariants/patterns:
  - sign-sensitive zero propagation is explicitly tested.
  - large real inputs trend real output toward about `±pi/2`; imaginary part grows.
  - very large imaginary inputs produce tiny real parts with underflow in some formats.
  - almost all nontrivial cases are `inexact-ok`, confirming rounding-path coverage.

### Chunk 2: `chunk-35ce2ac3977f-00002-of-00020`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk-35ce2ac3977f-00002-of-00020)

### Purpose
This chunk is machine-generated expected-output data for glibc `libm` tests of complex arc-sine (`casin`). It records per-case expected results plus FP exception/errno expectations under multiple rounding modes and floating-point ABIs.

### Important symbols / configuration seen
- Test target: `casin`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure on that config).
- Input patterns stress:
  - near-zero/subnormal magnitudes (e.g., `0x4p-1076`, `0xf.8p-16388`)
  - sign variants including `+0`/`-0`
  - branch-boundary-adjacent values around `±1`, and out-of-unit values like `±1.5`.

### Dependencies
- glibc libm auto-test harness that emits this oracle file.
- Platform FP environment behavior (rounding mode control, exceptions, errno semantics).
- Toolchain/runtime support for extended formats, especially `ibm128`/`libgcc`.

### Integration role
Acts as regression oracle data for libc math CI: computed runtime `casin` outputs are compared against these expected values per mode/type, including exception/errno behavior. This is cross-architecture conformance data, not implementation code.

### Risks / caveats
- Architecture/toolchain specificity is high; tiny last-bit differences are expected and encoded.
- `xfail:ibm128-libgcc` can hide real regressions if not periodically revalidated.
- Heavy reliance on decimal/hex literal exactness makes diffs noisy and hard to review manually.
- Chunk ends mid-record, so full case group/context is incomplete here.

### Study notes
- Strong symmetry patterns are visible across sign-flipped inputs (real/imag sign relationships).
- Rounding mode mostly changes ulp-level tail digits; behavior is consistent across formats.
- Underflow + `ERANGE` expectations are concentrated in very small-magnitude inputs and vary by format (`binary32`/`binary64` vs wider types).
- Results near `x=±1` show expected branch-sensitive behavior (real part near `π/2` with small imaginary perturbations).

### Chunk 3: `chunk-35ce2ac3977f-00003-of-00020`

## `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk `35ce2ac3977f-00003-of-00020`)

### Purpose
This chunk is generated **test oracle data** for `casin` (complex arc-sine) in glibc `libm`, not implementation code.  
It enumerates expected outputs and floating-point exception expectations for many edge-case inputs.

### Important symbols/configuration seen
- Function under test: `casin`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Record shape:
  - `= casin <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : <status>`
- Status tags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure on that target/toolchain combo)

### Dependencies
- Depends on the glibc/libm test harness and parser for `auto-libm-test-out-*` files.
- Depends on platform-specific FP behavior (format, long-double ABI, libgcc/runtime).
- Depends on `fenv` rounding-mode handling and errno/exception reporting.

### Integration role
- Acts as a regression baseline for `casin` across architectures and rounding modes.
- Covers numerically sensitive zones:
  - branch points near `±1`
  - signed zero behavior (`±0`)
  - tiny/subnormal values (`0x4p-1076`, `0x8p-152`, very small exponents like `-10000`, `-16385`)
  - symmetry/sign combinations of real/imag parts

### Risks
- High brittleness: tiny formatting/ULP changes can cause widespread diffs.
- Cross-platform divergence is expected; must preserve `xfail` semantics.
- Easy to misread as source logic; this is data, so edits should usually come from generator/test updates, not manual changes.
- This chunk is partial (starts/ends mid-stream), so full-case grouping is not visible here.

### Study notes
- Real part often tracks tiny input perturbations; imaginary part often sits near constants around `~π/4` or `~π/2`-adjacent regions depending on branch.
- Rounding-mode deltas are explicit and useful for diagnosing ULP-level regressions.
- Underflow + `errno-erange-ok` combinations are concentrated in subnormal/extreme exponent cases.

### Chunk 4: `chunk-35ce2ac3977f-00004-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk `35ce2ac3977f-00004-of-00020`)

**Purpose**
- This chunk is autogenerated expected-output data for `casin` (complex arc-sine) tests in glibc `libm`.
- It captures reference results across formats, rounding modes, and exception/errno expectations.

**Important symbols / configuration seen**
- Function under test: `casin`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations: `inexact-ok`, `underflow`, `errno-erange-ok`.
- Input/output encoding is hex float for complex values `(real imag)`.

**Dependencies**
- Depends on glibc libm test harness that parses these vectors and compares computed outputs/flags.
- Depends on IEEE-754 behavior, FENV rounding control, underflow signaling, and `errno` semantics.
- Depends on target long-double ABI differences (`intel96`/`m68k96`/`ibm128`/`binary128`).

**Integration role**
- Acts as a golden baseline in regression tests; implementation changes in `casin` are validated against this file.
- Provides cross-architecture expectations so one logical test case is checked per FP format and rounding mode.

**Risks / fragility**
- Extremely sensitive to last-bit rounding; tiny implementation or toolchain changes can cause widespread diffs.
- Cross-platform variance risk is high, especially for non-IEEE-ish behaviors and extended formats.
- Branch-cut and near-singularity regions (`|Re(z)| ≈ 1`, tiny imaginary parts, signed zero) are heavily represented and easy to regress.
- Underflow+`errno` coupling can fail if platform/libc behavior differs.

**Study notes**
- Chunk appears to focus on boundary neighborhoods: `±1`, `±1.000002`, `±1.0000000000001`, tiny imag parts (`2^-129`, `2^-52`, `2^-1025`, etc.), and signed-zero permutations.
- Symmetry checks are explicit: sign flips of real/imag input and corresponding sign behavior in outputs.
- Grammar pattern in chunk:
  - Case header: `casin <in_re> <in_im>`
  - Expected lines: `= casin <round> <type> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- This is data, not algorithm code; reasoning about behavior should be done alongside generator/test harness files.

### Chunk 5: `chunk-35ce2ac3977f-00005-of-00020`

## `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk `00005/00020`)

- **Purpose**
  - This chunk is machine-generated oracle data for `casin` (complex arc-sine) in glibc/libm tests.
  - It records expected outputs for many edge-case inputs, floating-point formats, and rounding modes.

- **Important symbols/configuration seen**
  - Function under test: `casin`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Result annotations: `inexact-ok`, `underflow`, `errno-erange-ok`, and expected failures like `xfail:ibm128-libgcc`.
  - Test case blocks start with lines like `casin <real> <imag>`, followed by per-format/mode expectations.

- **Dependencies**
  - Depends on glibc’s libm test harness and FP environment control (rounding mode + exception behavior).
  - Depends on target/toolchain long-double/128-bit implementations (notably `ibm128` differences).

- **Integration role**
  - Acts as a golden-reference output used by automated math regression tests.
  - Verifies cross-architecture consistency and captures accepted arch/toolchain-specific deviations (`xfail`).

- **Risks / fragility**
  - High sensitivity to compiler/libgcc/FPU behavior; small toolchain changes can shift last-bit expectations.
  - `xfail` entries can hide real regressions if not periodically revalidated.
  - Large generated files are hard to review manually; accidental drift is easy.
  - This is a partial chunk (ends mid-line), so full case boundaries/context are not visible here.

- **Study notes from this chunk**
  - Heavy focus on boundary/near-boundary inputs around `|x|≈1`, signed zero handling, and tiny/subnormal real parts.
  - Expected outputs vary by rounding direction in the last bits, confirming strict rounding-mode validation.
  - Underflow/errno behavior is explicitly checked for very small magnitudes.
  - Sign symmetry patterns are exercised (`+0/-0`, `±x`, `±imag`) to validate branch/sign handling in complex results.

### Chunk 6: `chunk-35ce2ac3977f-00006-of-00020`

## CHUNK Research Notes: `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk-35ce2ac3977f-00006-of-00020)

- **Purpose**
  - This chunk is autogenerated expected-output data for `casin` (complex arc-sine) tests in glibc/libm.
  - It encodes reference results for many edge/near-edge inputs, not implementation logic.

- **Important symbols/configuration visible in chunk**
  - Function under test: `casin`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status expectations: `inexact-ok`, `underflow`, `errno-erange-ok`, and expected failures like `xfail:ibm128-libgcc`.
  - Test-vector structure: case header (`casin <re> <im>`) followed by per-format/per-rounding expected outputs.

- **Dependencies and assumptions**
  - Depends on glibc math test harness parsing this textual format.
  - Depends on platform long-double formats (`intel96`, `m68k96`, `ibm128`) and IEEE-754 rounding/exception behavior.
  - `xfail:ibm128-libgcc` indicates known toolchain/runtime dependency (libgcc behavior for IBM 128-bit format).

- **Integration role**
  - Acts as a golden baseline in repository-wide libm verification.
  - Validates cross-architecture consistency, rounding correctness, exception flags, and errno behavior for complex-domain branch-cut cases.

- **Risks / fragility**
  - Highly sensitive to tiny last-bit rounding differences; can produce noisy regressions across toolchains/architectures.
  - `underflow` + `errno-erange-ok` behavior can vary by environment and standards interpretation.
  - Existing `xfail` entries can become stale (either masking real regressions or failing after toolchain fixes).

- **Study notes for this chunk**
  - Concentrates on numerically delicate regions: inputs near `±1`, subnormals (`0x4p-1076`, `0x8p-152`, `0xf.8p-16388`), and signed zeros (`±0`).
  - Repeated patterns show branch-cut behavior: real part near `±pi/2` (`0x1.921fb...`) with small imaginary corrections whose sign tracks input sign conventions.
  - Good target for parser/schema extraction: `(function, rounding, format, input, expected complex output, flags, xfail tags)`.

### Chunk 7: `chunk-35ce2ac3977f-00007-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk `35ce2ac3977f-00007-of-00020`)

**Purpose**
- This chunk is generated expected-output data for `casin` (complex arcsine) tests, not implementation code.
- It enumerates reference results for many input pairs near sensitive regions: real part around `±1`, tiny imaginary parts (`0x4p-108`, `0x8p-152`, `0xf.8p-1028`, signed zero), and sign permutations.

**Important symbols / configuration visible**
- Record shape:  
  `= casin <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status...>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations include `inexact-ok`, `underflow`, `errno-erange-ok`.
- Signed-zero behavior is explicitly tested (`0x0p+0` vs `-0x0p+0`) in outputs.

**Dependencies (inferred from format)**
- Depends on glibc/libm test harness parsing these lines as oracle vectors.
- Depends on floating-point environment control (rounding mode) and per-format backends.
- Depends on architecture-specific long-double/quad representations (`intel96`, `ibm128`, etc.).

**Integration role**
- Acts as a regression oracle for `casin` correctness and exception behavior across rounding modes and platforms.
- Especially validates branch-cut and near-singularity behavior around `Re(z)=±1` with tiny `Im(z)`, where tiny ULP and sign differences matter.

**Risks / maintenance concerns**
- Very high brittleness: tiny numeric/text differences can fail tests.
- Cross-ABI expectations (`intel96` vs `ibm128`) are easy to misread; wrong baseline update can mask real regressions.
- Exception/errno expectations (`underflow`, `errno-erange-ok`) are platform-sensitive.
- Large autogenerated files are hard to review manually; this chunk itself is truncated at the end, so local context is incomplete.

**Study notes**
- Group cases by anchor inputs (`±1`, `±1.000002`, `±1.000...0008`, tiny/zero imaginary parts) before diffing.
- Treat each tuple `(rounding, format)` as a separate oracle lane.
- When debugging failures, first check sign-of-zero and rounding-mode lane, then underflow/errno flags, then mantissa ULP drift.

### Chunk 8: `chunk-35ce2ac3977f-00008-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk `35ce2ac3977f-00008-of-00020`)

- **Purpose**
  - This chunk is generated expected-output data for `casin` (complex arcsine) libm tests, not implementation code.
  - It encodes reference results across floating-point formats and rounding modes.

- **Important symbols / configuration visible in chunk**
  - Record pattern:  
    - `= casin <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : inexact-ok`
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status flag repeatedly present: `inexact-ok`.
  - Case headers like `casin <re> <im>` introduce grouped vectors.
  - Boundary-heavy inputs: values around `±1`, `±1.000002`, `±1.0000000000001`, signed zero (`±0x0p+0`), tiny terms (`0x8p-152`, `0xf.8p-1028`, `0x8p-116`), and quad-precision epsilon-like forms.

- **Dependencies**
  - Depends on glibc’s libm test harness/parser expecting this textual schema.
  - Depends on platform FP ABI differences (`intel96`/`m68k96`/`ibm128`) and runtime rounding-mode control.
  - Depends on hex-float exact formatting conventions for cross-platform comparison.

- **Integration role**
  - Acts as golden/reference oracle for regression checks of `casin` numerical behavior.
  - Verifies branch/edge behavior consistency across architectures and rounding directions.
  - Particularly exercises near-cut/near-singular regions (inputs close to `|re|=1`, tiny imaginary perturbations, signed-zero combinations).

- **Risks / fragility**
  - Extremely sensitive to tiny last-bit differences; easy to break with algorithm, compiler, or FPU-mode changes.
  - Architecture-specific formats increase maintenance burden and false-positive risk if environment mismatches expectations.
  - Signed-zero and rounding-direction handling are explicitly tested; accidental normalization can cause failures.
  - File is very large/repetitive, making manual review error-prone.

- **Study notes**
  - Around `re≈±1`, outputs cluster near `±0x1.921fb...p+0` (≈ `±π/2`) with tiny imaginary parts whose sign tracks input sign/branch choice.
  - For `re=±0` and `im≈±1`, imaginary outputs near `0xe.1a1b30...p-4` (consistent with `asinh(1)` magnitude) are visible.
  - This chunk appears to focus on continuity and rounding correctness at boundary neighborhoods rather than broad random-domain coverage.

### Chunk 9: `chunk-35ce2ac3977f-00009-of-00020`

## `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk `00009/00020`)

### Purpose
This chunk is generated oracle data for `casin` (complex arc-sine) tests in glibc/libm. It records expected outputs and floating-point status behavior for many edge-case inputs.

### Important symbols / configuration seen
- Record shape:  
  `= casin <rounding-mode> <fp-format> <real-in> <imag-in> : <real-out> <imag-out> : <status-tags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags repeatedly used:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - expected failures like `xfail:ibm128-libgcc`.

### Dependencies and coupling
- Depends on the libm test harness format and parser.
- Coupled to target FP ABI variants (`long double` format differences).
- Coupled to runtime/compiler math behavior (notably `ibm128` + `libgcc` xfails).

### Integration role
- Acts as baseline expected output for regression checks of `casin`.
- Validates not just numeric result, but also rounding-direction sensitivity, signed zero behavior, exception/errno behavior, and format-specific differences.

### Risks / fragility
- Highly platform-sensitive: tiny ULP/last-bit deltas across formats and rounding modes can break tests.
- `xfail:ibm128-libgcc` indicates known unresolved behavior; risk of masking real regressions in that lane.
- Heavy emphasis on subnormal/tiny-imaginary inputs means environment changes (FENV handling, errno policy) can cause widespread failures.
- Large generated text is hard to review manually; accidental oracle drift is possible.

### Study notes
- This chunk focuses on branch-boundary neighborhoods around real part `±1` with very small imaginary parts (`±0`, subnormal magnitudes, extreme tiny exponents).
- It explicitly checks sign-preservation of zero in outputs and directional rounding effects in both real/imag components.
- The repeated symmetry of `+/-` input pairs helps verify odd/even-like consistency properties of complex `asin` implementation across formats.

### Chunk 10: `chunk-35ce2ac3977f-00010-of-00020`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-casin` (bytes 2359296–2621440)

### Purpose
This chunk is generated **test output data** for `casin` (complex arc-sine) in glibc’s libm test suite, not implementation code.  
It records expected/accepted results for many edge and near-edge inputs across rounding modes and floating-point formats.

### Important symbols / configuration visible
- Function under test token: `casin`.
- Per-case header form: `casin <real> <imag>`.
- Result rows use:
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tags: `inexact-ok`, and in underflow cases `underflow errno-erange-ok`.
- Numeric literals are hex floats (e.g. `0x1.000002p+0`, `-0x8p-152`) to pin exact bit-level expectations.

### Dependencies
- Depends on glibc/libm auto-test harness conventions (line grammar and status tags).
- Depends on platform-specific long-double representations (`intel96`, `m68k96`, `ibm128`) and IEEE rounding behavior.
- Implicitly depends on `fenv`/rounding-mode handling and errno/exception policy used by the test framework.

### Integration role
- Acts as a **reference oracle/output baseline** for regression testing `casin`.
- Verifies consistency of results across architectures and rounding modes, especially near branch cuts and boundary values.
- Supports CI/port validation when libm internals, compiler, or target ABI behavior changes.

### Risks / fragility
- Highly sensitive to last-bit rounding differences; benign toolchain/CPU changes can cause noisy diffs.
- Large generated files are hard to review manually and easy to misinterpret as source logic.
- Cross-format divergence is expected in ulp-level details; incorrect normalization/comparison rules can produce false failures.
- Boundary-heavy cases (`±1`, tiny imaginary parts, signed zero, subnormals) are easy spots for regressions.

### Study notes
- This slice heavily targets:
  - Inputs near `Re(z)=±1` with tiny `Im(z)` perturbations.
  - Signed-zero combinations (`0.0`, `-0.0`) to validate sign propagation.
  - Small/subnormal real or imaginary parts causing `underflow` + `errno-erange-ok`.
  - Symmetry checks across sign flips (`z`, `-z`, conjugate-like variants).
- The repeated pattern across all rounding modes/formats is the key structure to understand before comparing failures.

### Chunk 11: `chunk-35ce2ac3977f-00011-of-00020`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-casin` (`chunk-35ce2ac3977f-00011-of-00020`)

**Purpose**
- This chunk is generated conformance output for complex arc-sine, `casin`, in glibc’s libm test corpus.
- It records expected results for many input pairs plus floating-point status expectations (rounding-sensitive values and exception/errno behavior).

**Important symbols/configuration seen**
- Function under test: `casin`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Per-case flags include `inexact-ok`, `underflow`, `errno-erange-ok`.
- Test record shape (inferred):  
  `= casin <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`  
  with case headers like `casin <in_re> <in_im>`.

**Dependencies / assumptions**
- Depends on glibc/libm test-generation infrastructure and target-specific floating-point ABI support.
- Assumes correct handling of IEEE-754 rounding modes, subnormals, signed zero, exception flags, and errno mapping.

**Integration role**
- Acts as a golden-output artifact for automated libm regression testing.
- Cross-format entries make it a portability/ABI guardrail, not just a single-platform numeric check.

**Risks / fragility**
- Highly platform/format-specific expected hex outputs can be brittle across toolchains/FP environments.
- Rounding-mode and errno checks are sensitive to runtime FP control state.
- Large autogenerated data is hard to audit manually; failures can be noisy.
- This is a partial chunk (starts/ends mid-stream), so local interpretation can miss neighboring context.

**Study notes**
- This segment heavily stresses edge regions: tiny/subnormal magnitudes, signed zero combinations, near-`±1` inputs, and mixed tiny/large components.
- Repeated `underflow` + `errno-erange-ok` mainly appears in very small-input cases (notably `binary32`, and some extreme tiny cases in other formats like `ibm128`).
- The data appears to validate expected symmetry/sign behavior across `(±x, ±y)` variants and rounding-direction-dependent last-bit changes.

### Chunk 12: `chunk-35ce2ac3977f-00012-of-00020`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-casin` (bytes 2883584–3145728)

### Purpose
This chunk is an auto-generated **oracle/output dataset** for `casin` (complex arc-sine) conformance tests in glibc `libm`, not implementation code. It records expected results across floating-point formats and rounding modes.

### Important symbols / configuration seen
- Function under test: `casin`.
- Per-case format appears as:
  - input header line (e.g., `casin 0x... 0x...`)
  - many expected lines like `= casin <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Result-status markers: `inexact-ok`, plus frequent `underflow errno-erange-ok` for tiny/subnormal regimes.
- Stress points heavily represented:
  - branch/endpoint neighborhoods near `±1` and values just below (`0xf.ffff...p-4`, `0xf.ffff...p0`-style encodings),
  - signed zeros (`0.0`, `-0.0`),
  - subnormals/tiny magnitudes (`0x1.fp-1025`, `0xf.8p-1028`, `0x8p-152`),
  - sign-symmetry pairs and conjugate-like variants (`x±iy`, `-x±iy`).

### Dependencies (inferred from file role/name and content)
- Consumed by glibc/libm test harness as expected-output reference.
- Coupled to platform FP semantics (rounding mode control, type width/encoding).
- Likely generated from higher-precision reference machinery during glibc test generation.

### Integration role
- Acts as a regression baseline for `casin` correctness across architectures/ABIs.
- Validates not only numerical outputs but also FP exception/errno behavior in edge zones (notably underflow paths).

### Risks / review attention
- High brittleness: tiny ULP changes can flip expected hex literals and fail tests.
- Architecture sensitivity: `ibm128` often diverges in low bits/underflow behavior; easy source of cross-target failures.
- Signed-zero handling is explicitly tested; implementations that normalize `-0` to `+0` can regress.
- Chunk is partial and ends mid-record (`... inexact-o`), so conclusions must be limited to observed slice.

### Study notes
- Use this chunk to map **where** `casin` is most fragile: near branch boundaries and in subnormal imaginary/real components.
- If investigating failures, first classify by:
  1. rounding mode,
  2. FP format family,
  3. exception/errno expectation (`underflow errno-erange-ok` vs plain `inexact-ok`).
- Symmetric case blocks suggest quick consistency checks for odd/even/sign properties before deep numeric debugging.

### Chunk 13: `chunk-35ce2ac3977f-00013-of-00020`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk-35ce2ac3977f-00013-of-00020)

### Purpose
This chunk is generated **expected-output data** for glibc `casin` (complex arc-sine) tests, not implementation code. It enumerates numerically sensitive cases across floating-point formats and rounding modes.

### Important symbols/configuration seen
- Function under test: `casin`
- Per-case schema appears as:  
  `= casin <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status markers:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure path)

### Dependencies
- Depends on libm test infrastructure that can:
  - set/check IEEE-754 rounding mode and exceptions,
  - compare per-format outputs bit-precisely,
  - validate errno/underflow behavior.
- Architecture/libgcc dependent behavior is explicitly encoded (notably `ibm128` xfails).

### Integration role
- Acts as a **golden baseline** for regression testing `casin` across platforms and precisions.
- Encodes corner behavior for:
  - signed zeros (`+0` vs `-0` propagation),
  - subnormals/tiny magnitudes (e.g., `0x8p-152`, `0x4p-1076`, `0xf.8p-16388`),
  - near-branch-boundary values around `|real|≈1` and tiny imaginary perturbations,
  - direction-dependent one-ulp differences under non-default rounding.

### Risks
- Very brittle to toolchain/platform changes; even one-ulp shifts or errno policy differences can fail tests.
- `ibm128` has known expected mismatches (`xfail`), so portability assumptions must be guarded.
- This is a partial chunk (ends mid-record), so conclusions must avoid assuming full-file completeness/order.

### Study notes
- Hex constants reveal analytic landmarks:
  - `0x1.921fb...p+0` ≈ `π/2` (real part near `asin(±1)` branch),
  - `0xe.1a1b30...p-4` ≈ `asinh(1)` (imag part when input is near `i` axis).
- Repeated sign/permutation blocks show deliberate validation of odd/even symmetry and sign-of-zero handling.
- Underflow+inexact combinations are central here: many tiny real components intentionally test whether results flush/round correctly per mode.

### Chunk 14: `chunk-35ce2ac3977f-00014-of-00020`

### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-casin`

- **Purpose**
  - This chunk is autogenerated expected-output data for `casin` (complex arcsine) conformance/regression testing in glibc `libm`.
  - It records expected results and FP exception behavior for many edge inputs, not implementation code.

- **Important symbols / configuration seen**
  - Function under test: `casin`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations: `inexact-ok`, `underflow`, `errno-erange-ok`, and expected-failure tags like `xfail:ibm128-libgcc`.
  - Case headers like `casin <real> <imag>` followed by per-mode/per-format expected lines.

- **What this chunk specifically covers**
  - Heavy coverage around sensitive regions:
    - inputs near real-axis branch boundaries (`±1`, just below/above by ULP-like offsets),
    - signed-zero combinations (`0.0`, `-0.0` in real/imag parts),
    - subnormal/tiny magnitudes (`0x4p-1076`, `0x8p-152`, `0xf.8p-16388`),
    - symmetry pairs (`x, y`, `-x, y`, `x, -y`, `-x, -y`).
  - Shows expected tiny output differences by rounding mode and type precision.

- **Dependencies / integration role**
  - Depends on glibc’s libm test harness and per-format target support (especially long-double variants).
  - Acts as a golden-result dataset consumed by math test runs to detect numerical/exception regressions across architectures/toolchains.

- **Risks / fragility**
  - Highly platform/toolchain-sensitive (notably `ibm128` with explicit `xfail` expectations).
  - Easy to misread as source logic; this is oracle data.
  - Small rounding/underflow/errno behavior changes can trigger large diff noise.
  - Signed-zero and subnormal handling are regression-prone areas highlighted by this chunk.

- **Study notes**
  - Read line structure as: expected result for one `(rounding mode, FP format)` tuple plus allowed exception flags.
  - For debugging failures, first group by format and rounding mode; then isolate edge families (`±1`, `±0`, tiny imaginary/real parts).
  - Treat `xfail:*` lines as known expected divergences rather than immediate function bugs.

### Chunk 15: `chunk-35ce2ac3977f-00015-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk `00015/00020`)

- **Purpose**
  - This chunk is generated test output for `casin` (complex arcsine) in glibc/libm.
  - It records expected/result pairs across many FP formats, rounding modes, and edge-case inputs.

- **Important tokens / configuration visible**
  - Record shape:  
    - Case header: `casin <real> <imag>`  
    - Per-mode result: `= casin <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status flags: `inexact-ok`, `underflow`, `errno-erange-ok`, and expected-failure tags like `xfail:ibm128-libgcc`.

- **Dependencies and coupling**
  - Depends on glibc’s auto-libm test harness and FP environment handling (rounding mode + exceptions).
  - Tied to target floating-point ABIs and libgcc behavior (notably `ibm128` xfails).

- **Integration role**
  - Acts as architecture/format-aware oracle data for regression testing `casin`.
  - Validates numeric results plus side effects (underflow + errno behavior), not just value closeness.

- **Observed risk points in this chunk**
  - **Platform fragility:** repeated `xfail:ibm128-libgcc` indicates known divergence in `ibm128` underflow/rounding behavior.
  - **Rounding sensitivity:** many outputs differ by 1 ulp between modes; easy to regress with algorithm/refactor changes.
  - **Signed-zero semantics:** many cases preserve `+0`/`-0` in real/imag outputs; sign handling bugs would be subtle.
  - **Extreme-range stress:** dense coverage of subnormals/tiny magnitudes (`0x4p-1076`, `0x8p-152`, `0xf.8p-16388`) where underflow and errno behavior are critical.

- **Study notes**
  - This segment heavily focuses on near-zero real/imag combinations and sign permutations.
  - Pattern shows mode-dependent last-bit movement, especially for tiny imaginary outputs.
  - When reviewing future diffs, prioritize:
    - new/removed `xfail` lines,
    - changed exception flags (`underflow`, `errno-erange-ok`),
    - sign flips on `-0x0p+0` results,
    - 1-ulp mode-specific shifts.

### Chunk 16: `chunk-35ce2ac3977f-00016-of-00020`

## `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk `35ce2ac3977f-00016-of-00020`)

### Purpose
This chunk is auto-generated **numeric oracle data** for `casin` (complex arc-sine) in glibc/libm tests.  
It enumerates expected outputs and FP-status expectations for many inputs, precisions, and rounding modes.

### Important symbols / configuration seen
- Function under test: `casin`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/targets: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Per-case status annotations:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failures on that toolchain path)
- Case structure in this chunk:
  - Header-like lines such as `casin <real> <imag>`
  - Followed by per-format/mode expected output tuples `<real_out> <imag_out>`

### Dependencies and coupling
- Coupled to glibc libm test harness/output parser conventions.
- Coupled to floating-point environment behavior (rounding mode handling and exception/errno semantics).
- Coupled to target-specific long-double/128-bit implementations (`intel96`, `m68k96`, `ibm128`) and libgcc behavior.

### Integration role
- Acts as a **regression baseline** for cross-architecture correctness of `casin`.
- Validates not just value accuracy, but also IEEE-754 side effects and `errno` behavior.
- Encodes platform differences explicitly (including expected xfails) to keep CI signal stable.

### Risks / maintenance concerns
- Large generated text is hard to review manually; accidental drift is easy.
- `xfail` entries can hide real regressions if not periodically revalidated.
- Tiny/subnormal and signed-zero cases are very sensitive to backend/toolchain changes.
- Cross-format expectations may fail from environment misconfiguration (rounding mode, libc/libgcc variants).

### Study notes
- This chunk heavily stresses:
  - subnormals/underflow edges,
  - near-unit boundary inputs (`~±1`),
  - signed-zero symmetry (`+0` vs `-0`),
  - complex conjugate/sign symmetry patterns.
- For future analysis, treat this as data (not logic): parse and diff by `(input, format, rounding)` key.
- Because this is a middle chunk, file-level metadata/generation provenance is not visible here and should be confirmed from neighboring chunks or generator scripts.

### Chunk 17: `chunk-35ce2ac3977f-00017-of-00020`

## CHUNK Research Notes: `auto-libm-test-out-casin`

**File scope**
- Source file (partial view): [sources/base-system/glibc/math/auto-libm-test-out-casin](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/math/auto-libm-test-out-casin)
- This chunk is a **generated test-output dataset** for `casin` (complex arc-sine), not implementation code.
- The excerpt starts/ends mid-record, so interpretation is limited to observed line patterns.

**Purpose**
- Encodes expected `casin` results across floating formats and rounding modes.
- Captures numerically sensitive cases near branch/edge values (for example around `±1`, `±0`, tiny/subnormal imaginary parts, and mixed tiny/finite pairs).
- Also encodes expected floating-point exception behavior (`inexact`, `underflow`) and `errno` expectations.

**Important symbols / configuration in this chunk**
- Operation label: `casin`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Float formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
- Record shape observed:
  - Case header like `casin <real> <imag>`
  - Per-mode/type expected line like `= casin <rounding> <type> <in_re> <in_im> : <out_re> <out_im> : <flags...>`

**Dependencies (implied by data format)**
- Depends on libm `casin` behavior under IEEE-754 rounding modes.
- Depends on architecture-specific long-double/quad representations (`intel96`, `m68k96`, `ibm128`, `binary128`).
- Depends on test harness support for FP exceptions and `errno` validation.

**Integration role**
- Serves as baseline oracle data for glibc/libm auto tests.
- Harness likely reads these lines and compares runtime outputs/flags against expected values per mode/type.
- Enables cross-platform conformance checks for complex transcendental math behavior.

**Risks / fragility**
- Highly sensitive to platform FP semantics and long-double ABI; easy source of arch-specific diffs.
- Tiny hex-float constants and 1-ULP distinctions can produce noisy failures if FP environment is not strictly controlled.
- `errno-erange-ok`/underflow expectations may vary with toolchain/libm policy changes.
- Because this chunk is partial, single-line anomalies at boundaries may be chunk artifacts, not real dataset issues.

**Study notes**
- This region heavily targets sign/rounding symmetry (`±0`, `±0.5`, `±1`, tiny perturbations).
- Good focus for understanding expected branch-cut and signed-zero behavior in `casin`.
- If you need semantic certainty for one case, inspect contiguous lines around each `casin <x> <y>` header in the full file (this chunk truncates context).

### Chunk 18: `chunk-35ce2ac3977f-00018-of-00020`

### CHUNK `chunk-35ce2ac3977f-00018-of-00020`  
**Source:** `sources/base-system/glibc/math/auto-libm-test-out-casin`

**Purpose**
- This chunk is auto-generated oracle output for `casin` (complex arcsine) in glibc’s libm test suite.
- It records expected results across many floating-point formats and rounding modes, including status expectations (`inexact`, `underflow`, `errno` behavior).

**Important symbols / configuration in this chunk**
- Function under test token: `casin`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure path on specific toolchain/format combos).
- Record shape appears as:
  - Case header: `casin <real-in> <imag-in>`
  - Expected row: `= casin <rounding> <type> <rounded-in...> : <expected-out...> : <flags...>`

**Dependencies**
- glibc libm complex math implementation (`casin`) and test harness/parser for this output format.
- Floating-point environment control (`fenv`) for per-rounding validation.
- Toolchain/runtime behavior for long/quad formats, notably `ibm128` + `libgcc`.
- errno and exception semantics (underflow/inexact checks).

**Integration role**
- Acts as golden reference data consumed by automated libm regression tests.
- Ensures cross-architecture consistency and correct rounding-sensitive behavior for `casin`, especially at edge values (signed zero, near ±1 imaginary boundaries, tiny/subnormal inputs).

**Risks / maintenance concerns**
- Very high-volume generated data is hard to review manually; regressions can be buried in noise.
- `xfail` entries (e.g., `ibm128-libgcc`) may mask real improvements/regressions if not revisited.
- Architecture/ABI-specific precision differences can cause fragile expectations if generator/test runtime drift.

**Study notes**
- This slice heavily stresses boundary and subnormal behavior, including `0x4p-1076`, `0xf.8p-16388`, and signed-zero variants.
- Many checks validate one-ULP directional differences between rounding modes, confirming correct rounding-mode observability.
- A useful next analysis step is to map these rows back to the generator inputs/templates in glibc’s `auto-libm-test` machinery to understand case families rather than line-by-line values.

### Chunk 19: `chunk-35ce2ac3977f-00019-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk `35ce2ac3977f-00019-of-00020`)

- **Purpose**
  - Autogenerated expected-results table for `casin` (complex arcsine) in glibc/libm tests.
  - This chunk is dense with edge-case vectors near branch boundaries (`Re(z)≈±1`), tiny/subnormal imaginary parts, signed zero variants, and extreme exponents.

- **Important symbols / structure**
  - Record pattern:  
    `= casin <rounding> <float-format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations include: `inexact-ok`, `underflow`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
  - Special-case anchors include signed zeros (`±0x0p+0`) and near-limit literals (`0xf.ffffffff...p-4`, `0x4p-1076`, `0xf.8p-16388`).

- **Dependencies**
  - Depends on glibc’s libm test harness/parser format and floating-point environment handling.
  - Behavior is ABI/toolchain-sensitive (notably `ibm128` with `libgcc` xfails).
  - Implicitly tied to `fenv` rounding-mode control and errno/exception semantics.

- **Integration role**
  - Serves as a golden baseline for cross-architecture conformance checks of `casin`.
  - Verifies both numeric outputs and side effects (inexact/underflow/errno) per mode/type combination.

- **Risks / fragility**
  - `xfail:ibm128-libgcc` can mask true regressions if expectations become stale.
  - Platform-specific long-double/quad behavior may cause noisy diffs.
  - Underflow+errno expectations are historically brittle across runtime/compiler changes.
  - Signed-zero behavior is subtle; easy to regress without obvious magnitude error.
  - Chunk ends mid-record, so local continuity validation is incomplete here.

- **Study notes**
  - This segment heavily exercises branch-cut neighborhoods and symmetry (`±x`, `±y`, `±0`).
  - Many outputs around `0x1.921fb...` indicate the expected `Re(casin)` near `π/2` when `Re(z)` is near `±1`.
  - Imaginary outputs around `0xe.1a1b...p-4` align with stable constants used in `casin` edge behavior.
  - Good focal points for future debugging: `ibm128` xfails, underflow+`ERANGE` cases, and rounding-mode deltas of 1 ulp.

### Chunk 20: `chunk-35ce2ac3977f-00020-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk `35ce2ac3977f-00020-of-00020`)

**Purpose**
- This chunk is the tail of an auto-generated expected-output dataset for complex arc-sine `casin`.
- It captures reference results for many edge-case inputs, mainly tiny magnitudes, signed zeros, subnormals, and a few larger complex values.

**Important symbols / configuration visible**
- Function under test: `casin`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Result/status tags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure path on that config)
- Record pattern appears as:
  - case header: `casin <real-in> <imag-in>`
  - per-mode/per-format expectation lines: `= casin <mode> <format> <in...> : <out-real> <out-imag> : <flags...>`

**Dependencies**
- Depends on glibc/libm test generation infrastructure (this is output data, not algorithmic source).
- Platform/compiler floating-point behavior is encoded (notably `ibm128` + `libgcc` expected failures).

**Integration role**
- Acts as a golden-output oracle consumed by libm test runners to validate `casin` behavior across rounding modes and floating formats.
- Encodes cross-architecture tolerances and exception expectations, including where behavior is intentionally marked xfail.

**Risks / maintenance concerns**
- Very high sensitivity to tiny rounding differences; accidental regeneration with changed toolchain/FP environment can cause broad diffs.
- `xfail:ibm128-libgcc` entries can mask real regressions if not periodically revalidated.
- Large repetitive output makes manual review hard; parser/tooling correctness is critical.

**Study notes**
- This chunk heavily stresses sign-preservation and near-zero behavior (`±0`, `±0x1p-112`, subnormals like `0x4p-1076`, extreme exponents like `0xf.8p-16388`).
- It also includes nontrivial sanity points (`casin 0.75 1.25`, `casin -2 -3`) showing full complex outputs beyond near-zero regimes.
- For future analysis, focus on comparing mode-dependent least-significant-bit flips and exception-flag consistency rather than raw hex volume.
