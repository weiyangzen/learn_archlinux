# Research: sources/base-system/glibc/math/auto-libm-test-out-casinh

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-casinh`
Chunk count: 20

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00001-of-00020_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00002-of-00020_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00003-of-00020_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00004-of-00020_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00005-of-00020_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00006-of-00020_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00007-of-00020_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00008-of-00020_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00009-of-00020_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00010-of-00020_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00011-of-00020_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00012-of-00020_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00013-of-00020_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00014-of-00020_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00015-of-00020_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00016-of-00020_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00017-of-00020_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00018-of-00020_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00019-of-00020_research.md` |
| 20 | 4980736-5134325 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-casinh/chunk-a1925ca5983d-00020-of-00020_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a1925ca5983d-00001-of-00020`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (bytes 0-262144)

- **Purpose**: This is an auto-generated expected-output dataset for `casinh` (complex inverse hyperbolic sine) in glibc `libm` testing. It enumerates input/output pairs and accepted FP exception behavior.
- **Important symbols/config**:
- `casinh` test cases are expanded across rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Multiple floating formats are covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags include `inexact-ok`, plus `underflow` and `errno-erange-ok` for some extreme/subnormal cases.
- **What this chunk covers**:
- Signed-zero behavior (`0`, `-0`) for real/imag components, preserving signs in outputs.
- Moderate values (`±0.5`, `±1.0`, `±1.5`) showing branch/rounding-sensitive ulp differences.
- Very large magnitude inputs (`0x1p50`, `0x1p500`, `0x1p5000`, near max finite) with tiny imaginary parts and frequent underflow handling.
- Cross-quadrant/sign combinations (`±x ±iy`) and symmetric cases (e.g., equal huge real/imag).
- **Dependencies**:
- Depends on glibc’s libm test generator/oracle pipeline (this file is data, not executable logic).
- Consumed by libm test harness that compares runtime `casinh` results against these expected lines per rounding mode/format.
- **Integration role**:
- Acts as a conformance baseline to catch regressions in numerical accuracy, sign handling, rounding, and exception/errno behavior across architectures and FP ABIs.
- **Risks**:
- Architecture/format-specific baselines are brittle; small implementation or toolchain changes can cause widespread diff churn.
- Exception policy coupling (`underflow` + `errno-erange-ok`) can hide or expose behavior changes depending on platform libc/FP environment.
- This chunk is truncated mid-stream, so complete file-level coverage and terminator consistency are not visible here.
- **Study notes**:
- The dataset strongly validates sign propagation and branch-cut-adjacent behavior.
- Large-input patterns indicate expected asymptotic behavior with tiny secondary component outputs (often subnormal/underflow-prone).
- Useful follow-up is to map this output file to its source `.inc`/generator inputs to understand how expected values are derived and maintained.

### Chunk 2: `chunk-a1925ca5983d-00002-of-00020`

### CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (bytes 262144–524288)

**Purpose**
- This chunk is generated reference output for glibc `libm` tests of complex inverse hyperbolic sine, `casinh`.
- It records expected results per floating-point format and rounding mode, including FP/errno exception expectations.

**Important symbols/configuration seen**
- Function under test: `casinh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags: `inexact-ok`, `underflow`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
- Record pattern appears as:
  - Case header: `casinh <real> <imag>`
  - Expected line: `= casinh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`

**Dependencies**
- Depends on glibc math test generator/harness (`auto-libm-test` pipeline).
- Depends on platform FP semantics (`fenv` rounding behavior, long double format variants, quad/IBM128 behavior).
- Depends on libgcc/runtime behavior for some `ibm128` paths (explicit `xfail:ibm128-libgcc` markers).

**Integration role**
- Serves as a golden-output artifact used by libm regression tests.
- Encodes cross-architecture expected numerics, exception behavior, and signed-zero handling, enabling deterministic comparison in CI/toolchain validation.

**Risks / caveats**
- Generated numeric baselines are extremely sensitive to rounding, ABI, and libgcc changes; false positives/negatives are possible if toolchain shifts.
- `xfail` lines can hide real regressions if not periodically revalidated.
- Underflow/errno expectations are implementation-sensitive and easy to break during refactors.
- This is a partial chunk (ends mid-record), so complete case grouping/context is not fully visible here.

**Study notes**
- Heavy focus in this slice: tiny/subnormal real or imaginary parts combined with values near branch-sensitive regions (`±1`, `±1.5`), plus signed-zero variants.
- Consistent checks for:
  - signed zero propagation (`±0x0p+0` in outputs),
  - tiny imaginary parts causing `underflow` + `errno-erange-ok`,
  - per-rounding last-bit differences across all formats.
- Good quick sanity anchors in this chunk:
  - around `(0.5, ±1.0)`, `(1.0, ±0.5)`, `(1.0, ±0.25)`,
  - around tiny imag/real (`0x1.fp-10`, `0x1.fp-30`, `0x1.fp-100`, `0x1.fp-129`, `0x1.fp-1000`),
  - `ibm128` special-case `xfail` behavior for extreme-underflow cases.

### Chunk 3: `chunk-a1925ca5983d-00003-of-00020`

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00003-of-00020)

**Purpose**
- This chunk is generated expected-output data for `casinh` (complex inverse hyperbolic sine) tests in glibc `libm`.
- It encodes per-case reference results across rounding modes and floating-point formats, including expected exception/errno behavior.

**Important symbols / configuration visible in this chunk**
- Test record pattern:
  - `= casinh <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : <status...>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers: `inexact-ok`, `underflow`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
- Inputs heavily target branch/edge zones:
  - real/imag near `±1`, signed zeros, subnormals (`0x4p-1076`, `0x8p-152`, etc.), and ultra-small magnitudes (`p-10000`, `p-16388`).

**Dependencies**
- Depends on IEEE-754 mode control and multi-format libm implementations.
- Depends on platform-specific long-double behavior (`intel96`, `m68k96`, `ibm128`) and libgcc behavior for IBM 128-bit paths.
- Consumed by glibc math test harness that compares runtime outputs against this oracle text.

**Integration role**
- Acts as golden-output baseline for regression testing `casinh` numerical correctness and exception semantics.
- Validates consistency across architectures/ABIs and rounding modes, not just nominal value accuracy.

**Risks / hotspots**
- Branch-cut-sensitive points around imaginary parts near `±1` and signed-zero handling can regress subtly.
- Underflow + errno expectations vary by type/ABI; `ibm128` has known expected failures (`xfail:ibm128-libgcc`), so test interpretation must preserve these annotations.
- Any formatting/parser drift in this auto-output format can break harness consumption.

**Study notes**
- Read this as an oracle table, not algorithm source.
- Focus on patterns:
  - Imaginary component near `±π/2` (`0x1.921fb...`) around `±1` inputs.
  - Directional last-bit changes across rounding modes.
  - Where underflow is expected to still carry `inexact-ok` and sometimes `errno-erange-ok`.
- For root-cause debugging, pair this file with:
  - casinh implementation source,
  - auto-test generator scripts,
  - test harness parser/driver for these `auto-libm-test-out-*` files.

### Chunk 4: `chunk-a1925ca5983d-00004-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk `a1925ca5983d-00004-of-00020`)

- **Purpose**
  - This chunk is generated expected-output data for `casinh` complex math tests, not implementation code.
  - It records reference results for many inputs and platform/format combinations, including expected exception behavior.

- **Important symbols / structure**
  - Test case header form: `casinh <real> <imag>`.
  - Per-result lines encode:
    - Rounding mode: `downward`, `tonearest`, `towardzero`, `upward`.
    - FP format/ABI: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
    - Output complex value as two hex-floats.
    - Status tags like `inexact-ok`, `underflow`, `errno-erange-ok`.
  - Coverage in this chunk heavily targets edge domains:
    - Values near branch boundaries around imaginary parts `±1`, `±1.000002`.
    - Tiny/subnormal real or imaginary components (`0x1p-52`, `0x1.fp-1025`, `0xf.8p-1028`, signed zero).
    - Sign-variant symmetry checks (`+0.0` vs `-0.0`, ±tiny inputs).

- **Dependencies**
  - Depends on glibc/libm test generation machinery and deterministic hex-float formatting.
  - Depends on floating-point environment semantics (rounding modes, underflow/inexact flags, errno policy).
  - Depends on target long-double model differences (`intel96`, `m68k96`, `ibm128`, `binary128`).

- **Integration role**
  - Acts as oracle data consumed by libm regression tests to validate `casinh` numerics and exception behavior across ABIs/architectures.
  - Encodes tolerated behavior differences per format rather than forcing a single cross-format bit pattern.

- **Risks / fragility**
  - Highly brittle to formatting/schema changes in test emitters.
  - Small algorithm/toolchain changes can cause large diff churn due to ULP-level expected-value updates.
  - Platform-specific long-double behavior makes cross-target maintenance noisy and easy to misread as regressions.
  - `underflow` + `errno-erange-ok` expectations are particularly sensitive to environment/compiler/libm policy shifts.

- **Study notes**
  - Treat this as data; debugging should pivot to the generator/harness and the `casinh` implementation, not this file directly.
  - When reviewing diffs, prioritize pattern-level regressions (wrong sign, wrong quadrant/imag branch, missing exception tags) over tiny mantissa deltas.
  - Signed-zero propagation and near-`imag=±1` behavior are key hotspots evidenced by dense case coverage here.

### Chunk 5: `chunk-a1925ca5983d-00005-of-00020`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00005-of-00020)

### Purpose
This chunk is generated expectation data for `casinh` complex-math tests in glibc’s libm test corpus. It records exact per-case outputs (hex floats) plus expected floating-point exception behavior.

### Important symbols / configuration observed
- Function under test: `casinh`.
- Test dimensions encoded in each line:
  - Rounding mode: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP ABI/format: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Complex input/output as hex real+imag pairs.
  - Status markers: `inexact-ok`, `underflow`, `errno-erange-ok`.
- Strong focus on boundary/conditioning cases:
  - Real parts near `±1` and nearby representable neighbors (`0x1.0000000000001p+0`, `0x1.000002p+0`).
  - Imaginary parts at `±0`, tiny subnormals, and extreme tiny exponents (`0x8p-152`, `0x4p-1076`, `0xf.8p-16388`).
  - Signed-zero preservation (`0x0p+0` vs `-0x0p+0`) and sign symmetry checks.
  - Near-branch behavior with imaginary outputs around `±0x1.921fb...p+0` (near `±π/2`).

### Dependencies and integration role
- Depends on the libm auto-test harness parser that consumes this exact textual format.
- Integrates as architecture-sensitive oracle data: validates that `casinh` implementation and FP environment handling match expected rounding/exception semantics across supported long-double formats.

### Risks / fragility
- Extremely brittle to formatting and least-significant-bit differences; tiny toolchain/FPU changes can cause widespread diffs.
- Cross-architecture variance is intentional here; treating one format’s output as universal would create false failures.
- Exception expectations (`underflow`, `errno-erange-ok`) are coupled to libc/FP-mode behavior and can regress subtly.

### Study notes
- Read this file as a conformance matrix, not algorithm code.
- For debugging failures, compare by tuple: `(rounding mode, format, input pair)` before comparing value bits.
- The repeated sign/near-zero permutations indicate this dataset is heavily exercising branch-cut and signed-zero semantics for complex inverse hyperbolic sine.

### Chunk 6: `chunk-a1925ca5983d-00006-of-00020`

## Chunk `chunk-a1925ca5983d-00006-of-00020` — `sources/base-system/glibc/math/auto-libm-test-out-casinh`

- **Purpose:** This chunk is generated numeric expectation data for `casinh` tests. It records expected real/imaginary outputs and FP-status expectations for many inputs.
- **Observed structure:** Most lines are `= casinh <rounding> <format> <re> <im> : <out_re> <out_im> : <flags>`. There are also case-header lines like `casinh ... ...`.
- **Important symbols/config:**
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers: `inexact-ok`, `underflow`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
  - Branch-cut related imag outputs around `±0x1.921fb...p+0` (close to `±pi/2`), plus signed-zero-sensitive outputs.
- **Dependencies implied by data:**
  - Depends on libm complex `casinh` behavior under IEEE rounding-mode control.
  - Depends on target floating-point format implementations (notably separate handling for `ibm128` and `intel96`/`m68k96`).
  - `xfail:ibm128-libgcc` indicates known dependency limitations in that backend/toolchain path.
- **Integration role:** Serves as a golden-output table for glibc math regression tests, validating exact bit patterns and FP exception/errno behavior across architectures and rounding modes.
- **Risks/attention points:**
  - Extremely sensitive to 1-ULP differences; small toolchain/runtime changes can cause widespread diff noise.
  - Signed zero and subnormal handling are heavily exercised; regressions here are easy to introduce.
  - Known `ibm128` expected-failure cases must remain intentionally tracked, not silently “fixed” by baseline drift.
  - Chunk ends mid-record, so interpretation should be combined with adjacent chunks for complete case boundaries.
- **Study notes:**
  - This segment focuses on values near branch points (`re≈±1`, tiny `im`, `±0`), where `casinh` is numerically delicate.
  - Good follow-up is to map these cases to the generating test spec and the `casinh` implementation path to understand why each mode/format differs.

### Chunk 7: `chunk-a1925ca5983d-00007-of-00020`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (`chunk-a1925ca5983d-00007-of-00020`)

- **Purpose:** This chunk is auto-generated reference output for `casinh` (complex inverse hyperbolic sine) in glibc/libm tests. It records expected results across floating-point formats and rounding modes, including exception/errno expectations.

- **Observed record structure:**  
  `= casinh <rounding> <format> <real-in> <imag-in> : <real-out> <imag-out> : <flags>`  
  plus case headers like `casinh <real-in> <imag-in>`.

- **Important symbols/configuration seen in this chunk:**
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers: `inexact-ok`, `underflow`, `errno-erange-ok`.
  - Heavy signed-zero coverage: `0x0p+0` vs `-0x0p+0`.
  - Boundary-focused inputs near branch/conditioning points: around `±1`, tiny values like `0x1p-106`, `0x8p-152`, `0xf.8p-1028`, and extended-precision literals.

- **Numerical behavior emphasized by this chunk:**
  - Sensitivity to rounding direction at ULP level (last hex digit flips by mode).
  - Cross-format differences in expected last bits.
  - Sign/symmetry checks for positive/negative real and imaginary parts.
  - Near `imag ≈ ±1`, outputs commonly show imaginary parts near hex `0x1.921fb...` (π/2 neighborhood), with tiny real/imag companions depending on input quadrant and mode.
  - Underflow+errno expectations are explicitly encoded for very small imaginary components in some formats.

- **Dependencies/integration role:**
  - Serves as golden data consumed by glibc’s math test harness (auto-libm tests).
  - Implicitly depends on platform FP format support, rounding-mode control (`fenv` behavior), and libm/errno exception policy.
  - Used to validate `casinh` correctness and reproducibility across architectures/ABIs.

- **Risks / review hotspots:**
  - Extremely brittle to implementation or toolchain changes (tiny last-bit differences can cause large diffs).
  - Architecture-specific format expectations (`intel96`/`m68k96`/`ibm128`) can mask portability issues.
  - Underflow + `errno` behavior may vary with configuration/compiler/libc settings, causing false failures if policy changes.
  - This is a partial chunk; no global pass/fail summary or generation metadata is visible here.

- **Study notes:**
  - When auditing regressions, group diffs by `(format, rounding mode, flag set)` first.
  - Prioritize cases with `underflow`/`errno-erange-ok` and signed-zero transitions; these are most policy-sensitive.
  - Treat hex-float literals as exact expectations, not approximate decimal values.

### Chunk 8: `chunk-a1925ca5983d-00008-of-00020`

### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00008-of-00020)

**Purpose**
- This chunk is generated expected-output data for `casinh` (complex inverse hyperbolic sine) tests, not implementation code.
- It records reference results across floating-point formats, rounding modes, and exception/errno expectations.

**Important symbols / structure observed**
- Repeated record form:  
  `= casinh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status-flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers include: `inexact-ok`, `underflow`, `errno-erange-ok`.

**Key numeric/configuration coverage in this chunk**
- Dense focus near branch-sensitive points:
  - Real parts near `±1` (`0x1p+0`, `0x1.000002p+0`, `0x1.0000000000001p+0`, etc.).
  - Imaginary parts at `±0`, tiny subnormals (`0x8p-152`, `0xf.8p-1028`, `0x1p-113`).
  - Purely imaginary inputs near `±1i` with outputs near `±pi/2` in imaginary component.
- Explicit signed-zero behavior is tested (`0.0` vs `-0.0`) in both input and output components.
- Architecture/format-specific exception behavior appears, especially `ibm128` showing expected `underflow errno-erange-ok` in cases where others only show `inexact-ok`.

**Dependencies / integration role**
- Depends on glibc/libm test generation conventions and per-format math ABI behavior.
- Serves as oracle data for automated libm regression tests; test harness likely compares runtime results/flags against these exact entries.

**Risks / maintenance concerns**
- Extremely brittle to parser or formatting changes (textual golden-file style).
- Cross-architecture divergence is intentional; naive normalization could break valid expectations.
- Errno/underflow semantics differ by format/platform; easy source of false regressions if environment assumptions change.
- High density around branch cuts means tiny numeric drift can cause many diffs.

**Study notes**
- Treat this as conformance data, not algorithm insight.
- When debugging failures, first classify by:
  1. rounding mode,
  2. FP format,
  3. signed-zero path,
  4. exception/errno expectations.
- Special attention points in this chunk: near `|z|` around `1` on imaginary axis, and tiny imaginary perturbations around zero.

### Chunk 9: `chunk-a1925ca5983d-00009-of-00020`

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00009-of-00020)

**Purpose**
- This chunk is expected-output data for `casinh` test cases in glibc’s auto-libm test corpus.
- It records reference results across floating-point formats, rounding modes, and edge-case inputs (especially near branch points and subnormals).

**Important symbols / configuration seen**
- Function under test: `casinh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags: `inexact-ok`, `underflow`, `errno-erange-ok`, `xfail:ibm128-libgcc`.
- Inputs heavily target:
  - Real parts around `±1`, `±1.000002`, `±1.0000000000001`, etc.
  - Very small imaginary parts (`0x8p-152`, `0x4p-1076`, `0xf.8p-16388`, signed zero).
  - Signed-zero combinations (`0x0p+0`, `-0x0p+0`).

**Dependencies / coupling**
- Depends on a parser/runner that understands this textual schema (`= casinh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`).
- Coupled to target floating-point environment behavior (rounding mode control, errno behavior, underflow handling) and ABI-specific long-double formats.

**Integration role**
- Serves as a golden-output oracle for regression testing libm complex `asinh`.
- Validates numerics and conformance details (rounding-sensitive last bits, underflow signaling, errno expectations, known expected failures).

**Risks**
- Extremely brittle to tiny algorithmic/ABI changes; last-bit shifts can cause broad diffs.
- Platform-specific expected failures (`ibm128-libgcc`) can mask new regressions if not reviewed carefully.
- Large autogenerated text is hard to review manually; accidental corruption/truncation is easy.
- Signed-zero and branch-cut-sensitive cases are subtle and can regress silently without this coverage.

**Study notes**
- This region focuses on branch-cut-adjacent behavior where `Im(casinh)` is near `±π/2` (`0x1.921fb...p+0`) and `Re(casinh)` can be tiny.
- Output sign/rounding behavior is explicitly checked for `+0` vs `-0` and for each rounding mode.
- Many cases check tiny-imaginary propagation/underflow semantics rather than only value accuracy.
- The chunk starts/ends mid-stream, so full case grouping and generator metadata are outside this excerpt.

### Chunk 10: `chunk-a1925ca5983d-00010-of-00020`

### CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00010-of-00020)

**Purpose**
- This chunk is generated test oracle data for complex inverse hyperbolic sine (`casinh`) in glibc `libm`.
- It records expected outputs and FP-exception expectations for many input pairs, not implementation code.

**Important symbols / configuration visible in chunk**
- Function under test: `casinh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers: `inexact-ok`, `underflow`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
- Line structure is consistent:  
  `= casinh <rounding> <format> <input-re> <input-im> : <output-re> <output-im> : <flags>`

**Dependencies**
- Depends on glibc’s libm test generator/harness and target-specific floating-point format support.
- Depends on runtime/compiler math backend behavior (explicitly visible via `xfail:ibm128-libgcc` cases).

**Integration role**
- Acts as a reference output file used by automated libm validation.
- Verifies numerics across rounding modes and extended formats, including signed zero behavior, subnormals, underflow signaling, and errno behavior.

**Risks / fragility**
- Highly platform-sensitive expectations (especially `intel96`, `m68k96`, `ibm128`).
- `xfail` entries can mask real regressions if not periodically revalidated.
- Tiny hex-difference expectations are brittle to toolchain/math backend changes.
- Very large generated data is hard to review manually; parsing/compare tooling quality matters.

**Study notes from this chunk**
- Coverage concentrates on branch-sensitive regions: near `±1`, near `±0.ffffffp0`, tiny perturbations (`0x1p-23`, `0x1.fp-129`), and signed-zero combinations.
- Imaginary outputs near `±0x1.921fb...p+0` (close to `±π/2`) appear repeatedly for near-branch inputs, matching expected analytic behavior.
- Many cases validate sign propagation of `±0` in outputs, and symmetry patterns for sign-flipped inputs.
- Underflow + `errno-erange-ok` is explicitly checked for tiny components; `inexact-ok` is expected almost everywhere in these boundary cases.

### Chunk 11: `chunk-a1925ca5983d-00011-of-00020`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00011-of-00020)

### Purpose
This chunk is machine-generated expected-output data for `casinh` (complex inverse hyperbolic sine) tests.  
It records per-input expected real/imag results across rounding modes, FP formats, and exception expectations.

### Important symbols / configuration seen
- Test case header form: `casinh <real> <imag>`
- Result line form:  
  `= casinh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status flags include: `inexact-ok`, `underflow`, `errno-erange-ok`

### Dependencies
- Depends on glibc/libm test harness consuming this text format as an oracle.
- Depends on IEEE-754 behavior (rounding modes, signed zero, subnormals, underflow signaling).
- Depends on platform-specific long-double encodings (`intel96`, `m68k96`, `ibm128`).

### Integration role
Acts as golden reference output for regression tests of `casinh` implementations across architectures and floating-point ABIs.

### Notable coverage in this chunk
- Symmetry-heavy cases: ±0.5 with tiny imaginary parts, ±tiny real with ±0.5, ±0 with tiny imaginary parts.
- Signed-zero behavior is explicitly exercised (`0.0` vs `-0.0` in inputs/outputs).
- Extreme tiny magnitudes/subnormals (`0x1.fp-129`, `0x1.fp-1025`, `0xf.8p-1028`) with expected underflow/errno behavior.
- Near branch-sensitive imaginary values around `±1` and `±0x0.fffffffffffff8p0`.
- Consistent mode-dependent last-bit differences showing rounding sensitivity.

### Risks
- Highly brittle by design: any tiny numerical algorithm, rounding, or errno/exception policy change can break expected lines.
- Cross-format differences (especially `ibm128` and 96-bit formats) are easy sources of false regressions if environment/config differs.
- Large generated file size makes manual review difficult; tooling/parsing correctness is critical.

### Study notes
- For future analysis, focus on invariants:
  - Conjugation and odd-symmetry patterns across sign-flipped inputs.
  - Correct signed-zero propagation.
  - Correct per-rounding last-bit movement.
  - Underflow + `errno-erange-ok` expectations only where specified (not uniform across all formats).

### Chunk 12: `chunk-a1925ca5983d-00012-of-00020`

### CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (bytes `2883584-3145728`)

**Purpose**
- This chunk is expected-output data for `casinh` tests in glibc’s auto-generated libm test corpus.
- It records reference results across FP formats, rounding modes, and exception/errno expectations.

**Important symbols / configuration observed**
- Test target: `casinh` (complex inverse hyperbolic sine).
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP ABI/format variants: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers include:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
- Record shape is consistent:
  - `= casinh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`

**Dependencies / assumptions**
- Depends on architecture-specific floating-point format behavior and rounding control (`fenv`-style mode switching).
- Depends on libc/libm errno + exception policy for tiny/subnormal results.
- As data, not code, it is consumed by test comparison tooling rather than compiled.

**Integration role**
- Serves as oracle data for regression validation of `casinh` correctness and conformance.
- Cross-format entries ensure one function implementation strategy remains correct under multiple ABI floating-point models.

**Notable patterns in this chunk**
- Heavy coverage around sensitive regions:
  - Real part near `±1`, `±0.5`, `±(1-ulp)` style values.
  - Imaginary part at `±0`, tiny subnormals (`0x8p-152`, `0xf.8p-1028`), and sign-variant pairs.
- Signed-zero propagation is explicitly exercised (`0.0`, `-0.0` in both components).
- Symmetry/sign behavior is checked by mirrored positive/negative input grids.
- Underflow+`ERANGE` expectations appear primarily for very small imaginary/real components, especially in `binary32`, `binary64`, and `ibm128` cases.

**Risks / review cautions**
- This is a partial chunk; context boundaries can cut test groups mid-block (chunk ends mid-record), so parsing must tolerate incomplete tail lines.
- High redundancy means manual diffing is error-prone; machine parsing is preferable.
- `ibm128` entries frequently include `errno-erange-ok`; platform policy drift could trigger widespread failures if runtime semantics change.

**Study notes**
- For downstream tooling, key fields to normalize are: function, rounding mode, format, inputs, outputs, and flags.
- A good first pass is grouping by `(input pair, format)` to inspect rounding deltas between the four modes.
- Another useful pass is filtering all `underflow` cases to map expected errno behavior by format.

### Chunk 13: `chunk-a1925ca5983d-00013-of-00020`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (bytes 3145728–3407872)

### Purpose
This chunk is generated **expected-output data** for `casinh` complex math tests in glibc’s auto-libm test corpus.  
It records reference results plus accepted FP exception behavior across rounding modes and FP formats.

### Important symbols / configuration visible in this chunk
- Record prefix: `= casinh ...`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status tags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
- Data shape:
  - Inputs are complex pairs `(real imag)` in hex-float form.
  - Outputs are expected `(real imag)` in hex-float form.
- Strong focus areas in this chunk:
  - tiny/subnormal magnitudes (`0x8p-152`, `0xf.8p-1028`, `0x4p-1076`, `0x1.fp-16385`)
  - signed-zero combinations (`±0`, `-0x0p+0`)
  - values near branch-sensitive points (`imag ~ ±1`, e.g. `0x0.ffffffffffffffffp0`, `±0x1p+0`)

### Dependencies
- Depends on glibc’s libm test-generation pipeline (this file is data, not implementation code).
- Depends on platform FP semantics:
  - rounding mode handling
  - underflow/errno behavior
  - long-double format differences (notably `ibm128` vs IEEE-like formats).

### Integration role
- Feeds the libm regression/validation harness as oracle data for `casinh`.
- Ensures behavior is checked across architectures and rounding modes, not just default nearest rounding.
- Captures acceptable exception behavior (`inexact`, underflow + errno expectations) alongside numeric outputs.

### Risks / review concerns
- **Parser fragility risk:** line format is dense; any tooling that parses this must handle per-format/per-rounding variants.
- **Architecture divergence risk:** `ibm128` frequently includes `underflow errno-erange-ok` where others may not; tests must not over-generalize.
- **Signed-zero correctness risk:** many cases distinguish `+0` vs `-0` in outputs.
- **Partial-chunk caveat:** this chunk ends mid-line, so local reasoning here is incomplete by itself.

### Study notes
- Treat this as a conformance matrix: same input swept over all rounding modes and FP formats.
- Repeated constants (e.g. `0x1.921fb5...`) indicate stable analytic targets (branch-related imaginary parts).
- For debugging failures, compare in order:
  1. rounding mode mismatch,
  2. FP format/ABI mismatch,
  3. exception-tag mismatch (`underflow` / `errno-erange-ok`),
  4. sign-of-zero mismatch.

### Chunk 14: `chunk-a1925ca5983d-00014-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-casinh` (CHUNK `a1925ca5983d-00014-of-00020`)

**Purpose**
- This chunk is generated oracle data for `casinh` (complex inverse hyperbolic sine) in glibc/libm tests.
- It records expected outputs and floating-point exception expectations for many edge-case inputs across types and rounding modes.

**Important symbols/configuration seen**
- Function under test: `casinh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers: `inexact-ok`, `underflow`, `errno-erange-ok`, `xfail:ibm128-libgcc`.
- Test-case headers (e.g. `casinh ... ...`) separate input regions.

**Dependencies**
- Depends on glibc math test harness conventions for parsing these lines.
- Depends on target-specific long-double/quad behavior and libc/libgcc backend behavior (notably `ibm128` xfails).
- Implicitly tied to IEEE-754 rounding/exception semantics and errno policy in glibc tests.

**Integration role**
- Acts as reference output consumed by automated libm regression tests.
- Validates cross-architecture consistency and intentional differences at ulp-level boundaries.
- Captures expected behavior for signed zero, near-branch points (`~±1`, `~±0.ffff...p-4`), and subnormal tiny components (`p-1076`, `p-16388` scale).

**Risks / attention points**
- `xfail:ibm128-libgcc` entries indicate known platform/toolchain discrepancies; stale xfails can mask real regressions.
- Extremely dense ulp-sensitive data is brittle to formatter/parser changes.
- Mixed underflow+errno expectations vary by type/ABI; easy source of false positives if runtime FP environment differs.

**Study notes**
- Line schema is effectively: `= casinh <rounding> <type> <re_in> <im_in> : <re_out> <im_out> : <flags>`.
- This chunk heavily exercises symmetry/sign behavior (`±0`, `±re`, `±im`) and rounding-direction flips in the least significant bits.
- No algorithm implementation is shown here; this is oracle/output data only.

### Chunk 15: `chunk-a1925ca5983d-00015-of-00020`

## `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk `a1925ca5983d-00015-of-00020`)

- **Purpose**
  - This chunk is expected-output data for `casinh` (complex inverse hyperbolic sine) in glibc’s libm test corpus.
  - It enumerates reference results across many input tuples and floating-point environments, not implementation code.

- **Important symbols/configuration visible**
  - Function under test: `casinh`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `binary128`, `intel96`, `m68k96`, `ibm128`.
  - Status annotations: `inexact-ok`, `underflow`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
  - Inputs stress signed zero and tiny/subnormal magnitudes (e.g. `0x4p-1076`, `0xf.8p-16388`, `0x1.fp-16385`) plus mixed sign combinations.

- **Dependencies and assumptions**
  - Depends on IEEE-754 behavior, active rounding mode control (`fenv`), and errno semantics for underflow paths.
  - Depends on target long-double format and toolchain/library behavior (notably `ibm128` + `libgcc`, where expected failures are explicitly marked).

- **Integration role**
  - Acts as a golden oracle consumed by glibc’s auto-generated libm test harness.
  - Validates per-architecture/per-rounding correctness of both real and imaginary `casinh` outputs and exception behavior.

- **Risks / fragility**
  - Highly platform-sensitive: tiny last-bit differences vary by format/backend; stale `xfail` rules can hide regressions or block legitimate improvements.
  - Dual checking of numeric result + errno/underflow can fail if runtime/compiler changes exception handling.
  - Large autogenerated files are hard to review manually; noise can obscure meaningful regressions.

- **Study notes**
  - Read each record as: `= casinh <rounding> <format> <input_re> <input_im> : <expected_re> <expected_im> : <flags>`.
  - This chunk heavily targets near-zero behavior and sign propagation (`+0/-0`) in both components.
  - The chunk is partial and ends mid-line (`= casinh downwar...`), so conclusions should be limited to observed patterns only.

### Chunk 16: `chunk-a1925ca5983d-00016-of-00020`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00016-of-00020)

### Purpose
This chunk is **generated expected-output data** for `casinh` libm tests (complex inverse hyperbolic sine), not implementation code.  
It captures per-platform/per-rounding expected results and exception behavior.

### Important symbols/configuration seen
- Function under test: `casinh`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status annotations:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure path)

### Dependencies and assumptions (from data shape)
- Depends on libm test harness that can:
  - set rounding mode,
  - execute typed variants,
  - compare exact hex-float real/imag outputs,
  - validate exceptions/errno.
- Depends on target long-double/128-bit backend behavior (`intel96`, `m68k96`, `ibm128`, `binary128`).

### Integration role
- Acts as a **golden baseline** for regression testing.
- Encodes numerically sensitive behavior around:
  - subnormals/tiny magnitudes (`p-1076`, `p-16388`, etc.),
  - signed zeros (`-0x0p+0`),
  - near-branch values around imaginary parts near `±1`,
  - sign combinations consistent with conjugation/odd-symmetry expectations.

### Risks / maintenance concerns
- High brittleness across toolchains and FP backends; many last-bit differences by rounding mode.
- `xfail:ibm128-libgcc` entries indicate known unresolved discrepancies that can mask regressions if overused.
- Underflow + errno expectations are ABI/runtime-sensitive and can drift with compiler/libgcc/libm changes.
- File size and density make manual review difficult; accidental baseline churn is hard to audit.

### Study notes
- Record format in this chunk is consistent with:
  - `= casinh <round> <type> <in_re> <in_im> : <out_re> <out_im> : <flags...>`
- Case header lines like `casinh <re> <im>` appear to delimit input scenario groups.
- This chunk is heavily focused on edge-case numerics rather than general-value coverage, suggesting other chunks likely hold broader domain cases.

### Chunk 17: `chunk-a1925ca5983d-00017-of-00020`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00017-of-00020)

### Purpose
This chunk is an auto-generated expected-output dataset for `casinh` complex math tests in glibc `libm`. It records reference outputs and expected FP exception behavior across data formats and rounding modes.

### Important symbols / configuration seen
- Function under test: `casinh`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Per-case status tags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
- Record shape (observed):  
  `= casinh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags...>`

### Dependencies
- Depends on glibc libm test harness/parser honoring this textual oracle format.
- Depends on target-specific FP formats (notably `ibm128` vs `binary128`) and runtime errno/exception behavior.

### Integration role
- Acts as a golden-result source for regression checks of `casinh` correctness and IEEE-754 behavior.
- Encodes cross-architecture expectations, especially where results/flags differ slightly by format and rounding mode.

### Risks / maintenance concerns
- Very high brittleness/noise: tiny ULP-level differences and rounding-mode sensitivity.
- Platform-specific flag expectations (`underflow errno-erange-ok` appears frequently for `ibm128`) can cause false failures if environment/ABI behavior changes.
- Large auto-generated files are merge-conflict-prone and hard to review manually.
- Chunk boundaries can cut lines (this chunk starts/ends mid-record), so single-chunk interpretation can miss context.

### Study notes
- Strong coverage of edge zones:
  - Near branch-related imaginary values around `±1` (`~π/2` outputs appear as `0x1.921fb...`).
  - Signed zeros (`0.0` vs `-0.0`) and sign propagation in outputs.
  - Subnormal/tiny inputs (`0xf.8p-1028`, `0x1p-105`, `0x1.fp-1025`) with underflow/errno expectations.
- Behavior patterns visible:
  - Small-input regime approximates identity-like mapping (`casinh(z) ~ z`) for tiny magnitudes.
  - Conjugate/sign symmetry is exercised via mirrored positive/negative real/imaginary cases.
  - Rounding-mode deltas are usually last-bit changes in either real or imaginary component.

### Chunk 18: `chunk-a1925ca5983d-00018-of-00020`

## `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk `a1925ca5983d-00018-of-00020`)

### Purpose
This chunk is autogenerated expected-output data for `casinh` (complex inverse hyperbolic sine) in glibc’s libm test suite. It records reference results and floating-point exception expectations across formats and rounding modes.

### Important symbols/configuration seen
- Test record form: `= casinh <rounding> <format> <input_re> <input_im> : <expected_re> <expected_im> : <flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status markers/flags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - occasional leading `act-ok`
- Case headers like `casinh <re> <im>` introduce grouped vectors.

### Dependencies and coupling
- Depends on glibc libm-test harness parsing this textual oracle format.
- Coupled to architecture-specific `long double` models (`intel96`, `m68k96`, `ibm128`) and their rounding behavior.
- Coupled to libc math errno/exception policy (not just numeric value checking).

### Integration role
- Serves as a regression oracle for numerics + FP environment behavior.
- Validates correctness near sensitive regions: subnormals, signed zeros, near-branch points (`Im(z)≈±1`), and extreme exponents (`p-1076`, `p-16388` scale).
- Ensures consistency of `casinh` behavior across target ABIs and rounding modes.

### Risks / maintenance concerns
- High brittleness: tiny last-bit differences vary by format/rounding; easy to regress with implementation or toolchain changes.
- Large autogenerated diffs are hard to review manually.
- Underflow/`errno` expectations are platform-policy-sensitive.
- Signed-zero behavior is explicitly checked and easy to break.
- Chunk ends mid-record, so local interpretation must treat this as partial context only.

### Study notes
- Strong emphasis here is on:
  - symmetry/sign behavior for `±0`, `±tiny` real/imag parts,
  - near-`Im=±1` behavior where output imaginary part tracks values near `π/2` (`0x1.921fb...`),
  - denormal/underflow handling with and without required `ERANGE`.
- For deeper understanding, map these vectors to `casinh(z)=asinh(x+iy)` branch-cut expectations and glibc’s per-format ulp tolerances in the surrounding test framework files.

### Chunk 19: `chunk-a1925ca5983d-00019-of-00020`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00019-of-00020)

### Purpose
This chunk is generated expected-output data for `casinh` libm tests, not implementation code.  
It enumerates many edge-case results for complex inverse hyperbolic sine across floating formats, rounding modes, and exception expectations.

### Important Symbols / Configuration Seen
- Function under test: `casinh`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status markers:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure cases)
- Data layout pattern:
  - Case header lines like `casinh <real> <imag>`
  - Per-mode expected lines like `= casinh <rounding> <format> <in> : <out> : <flags>`

### Dependencies
- Depends on glibc/libm test harness that can:
  - set rounding mode,
  - run per-format variants,
  - compare hex-float complex outputs,
  - validate errno/FP exception behavior.
- Depends on architecture-specific long-double semantics (`intel96`, `m68k96`, `ibm128`, `binary128`).

### Integration Role
- Acts as a golden-output oracle for regression testing `casinh`.
- Validates numerics near difficult regions:
  - very small/subnormal inputs (`0x4p-1076`, `0x8p-152`, `0xf.8p-16388`),
  - branch-cut-adjacent imaginary parts near `±1`,
  - signed-zero behavior (`0.0` vs `-0.0`),
  - symmetry across sign flips of real/imaginary components.

### Risks / Fragility
- Very high sensitivity to backend/toolchain differences; small last-bit drift can fail tests.
- `ibm128` has explicit `xfail` entries, showing known platform/toolchain instability.
- Large generated file size and repetitive structure increase maintenance and parser brittleness risk.
- Truncated line at chunk end (`inexact-o`) indicates this is a partial view; conclusions must stay local to this chunk.

### Study Notes
- Imaginary outputs around `0x1.921fb...` and `0x1.920914...` indicate checks near key transcendental boundaries.
- Repeated sign-mirrored blocks suggest explicit verification of odd/even and conjugation-related behavior of complex `casinh`.
- Underflow + errno checks are frequent when tiny imaginary inputs are paired with near-unit real parts, highlighting emphasis on correct tiny-result handling.

### Chunk 20: `chunk-a1925ca5983d-00020-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk `a1925ca5983d-00020-of-00020`)

**Purpose**
- This chunk is generated test-output data for complex inverse hyperbolic sine (`casinh`) across many inputs near sensitive numeric boundaries.
- It records expected/observed per-format results under all IEEE rounding modes, plus floating-point exception expectations.

**Important symbols / configuration visible in chunk**
- Function under test: `casinh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Float formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations: `inexact-ok`, `underflow`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
- Input/output representation: hexadecimal floating literals for real and imaginary parts.

**Dependencies and assumptions**
- Depends on glibc/libm test harness conventions for parsing these lines and validating mode-specific outputs.
- Depends on architecture/ABI floating-point formats (notably `intel96`, `m68k96`, `ibm128`).
- Depends on runtime/libgcc behavior for `ibm128` paths (explicitly reflected by `xfail` markers).

**Integration role**
- Acts as a golden-output artifact for regression testing `casinh` numerics.
- Encodes expected behavior for:
  - signed zero propagation (`0.0` vs `-0.0` in components),
  - tiny/subnormal handling with underflow signaling,
  - mode-dependent 1-ULP differences,
  - quadrant/sign behavior for mixed-sign real/imaginary inputs.

**Risks / fragility**
- Highly platform-sensitive: small backend/compiler/libgcc differences can cause benign mismatches.
- Large generated text is difficult to review manually; accidental edits are hard to detect semantically.
- `xfail:ibm128-libgcc` indicates known unresolved discrepancies; if toolchain/runtime changes, these expectations may become stale.
- Underflow + errno expectations are especially sensitive to environment and math error-handling configuration.

**Study notes**
- Line pattern is effectively:
  - `= casinh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- This tail chunk emphasizes edge cases:
  - values around `±1`, `±0`, near-subnormal magnitudes (`p-1076`, `p-16388`),
  - tiny perturbations (`0x1p-112`, `0x1.fp-16385`),
  - symmetry checks across sign combinations.
- Useful focus points for future research:
  - why specific `ibm128` cases are `xfail`,
  - signed-zero behavior invariants across rounding modes,
  - consistency of underflow+errno expectations across formats.
