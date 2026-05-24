# Research: sources/base-system/glibc/math/auto-libm-test-out-cacosh

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-cacosh`
Chunk count: 20

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00001-of-00020_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00002-of-00020_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00003-of-00020_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00004-of-00020_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00005-of-00020_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00006-of-00020_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00007-of-00020_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00008-of-00020_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00009-of-00020_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00010-of-00020_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00011-of-00020_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00012-of-00020_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00013-of-00020_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00014-of-00020_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00015-of-00020_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00016-of-00020_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00017-of-00020_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00018-of-00020_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00019-of-00020_research.md` |
| 20 | 4980736-5187578 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cacosh/chunk-400702661263-00020-of-00020_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-400702661263-00001-of-00020`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (bytes `0-262144`)

### Purpose
This chunk is a generated **golden-output test oracle** for `cacosh` (complex inverse hyperbolic cosine) in glibc/libm.  
It enumerates expected results across rounding modes and floating-point formats.

### Important Symbols / Configuration Seen
- Function under test: `cacosh`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Line structure:
  - `cacosh <x> <y>` test-case header
  - `= cacosh <rounding> <format> <x> <y> : <real_out> <imag_out> : <status>`
- Status markers seen: `inexact-ok`, `underflow`, `errno-erange-ok`

### Dependencies
- IEEE-754 behavior (rounding direction, signed zero, subnormal/underflow semantics)
- ABI/target-specific long-double formats (`intel96`, `m68k96`, `ibm128`)
- A harness that parses this text and compares runtime libm results to expected hex-float outputs.

### Integration Role
This file acts as reference data for libc math regression/accuracy tests.  
It validates correctness, exception behavior, and cross-format consistency of `cacosh` implementations.

### Risks / Fragility
- Extremely sensitive to rounding and format details; tiny libm/internal algorithm changes can shift last bits.
- Platform variance risk is high, especially around `long double` families and `errno`/underflow signaling.
- Chunk is partial (ends mid-record), so full case coverage (e.g., NaN/Inf regions) is not visible here.

### Study Notes
- Signed-zero branch behavior is explicit (`±0` in inputs changes output imaginary sign).
- Branch-cut behavior is visible for negative real inputs (imaginary part near `±pi`).
- Large-magnitude cases show asymptotic behavior and tiny imaginary components (often underflowing in lower precision).
- Good anchor cases for manual validation:
  - `cacosh(1, ±0) -> 0 ± 0i`
  - `cacosh(0, ±0) -> 0 ± pi/2 i`
  - very large real/imaginary inputs showing `underflow errno-erange-ok` in some formats.

### Chunk 2: `chunk-400702661263-00002-of-00020`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (bytes 262144–524288)

**Purpose**
- This chunk is machine-generated expected-output data for `cacosh` (complex inverse hyperbolic cosine) tests in glibc/libm.
- It records per-case reference results and floating-point exception expectations.

**Important symbols / configuration seen**
- Function under test: `cacosh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags: `inexact-ok`, `underflow`, `errno-erange-ok`, and expected-failure marker `xfail:ibm128-libgcc`.
- Record structure:
  - Case header like `cacosh <real_in> <imag_in>`
  - Result lines like `= cacosh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`

**Dependencies inferred from chunk**
- Depends on glibc/libm test harness consuming this output format.
- Depends on target floating-point ABI/type support (notably `intel96`, `m68k96`, `ibm128`).
- `xfail:ibm128-libgcc` indicates known dependency/behavior differences involving `ibm128` + libgcc runtime behavior.

**Integration role**
- Acts as oracle/baseline data for regression testing of `cacosh` across architectures, precisions, and rounding modes.
- Verifies numerical value correctness plus FP side effects (`underflow`, `errno`), not just approximate magnitude.

**Risks / fragility**
- Very strict hex-exact expectations can be brittle across toolchains/ABIs.
- Underflow + errno behavior is platform/runtime sensitive.
- Known expected failures for `ibm128` can hide real regressions if not periodically reevaluated.
- Large generated file size makes manual review difficult; errors can persist unnoticed.

**Study notes**
- This chunk heavily stresses branch-cut and near-singular behavior:
  - Inputs near `±1`, `±1.5`, `±0.5`, `±0.25`, with tiny real/imag perturbations (`0x8p-152`, `0x4p-1076`, `0xf.8p-16388`, etc.).
  - Signed-zero sensitivity (`-0x0p+0`) and conjugate/sign symmetry are explicitly exercised.
- Good follow-up checks:
  - Compare this chunk with neighboring chunks for NaN/Inf coverage and other special classes.
  - Track all `xfail:*` entries separately for portability debt.

### Chunk 3: `chunk-400702661263-00003-of-00020`

## `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (chunk `00003/00020`)

### Purpose
This chunk is machine-generated **expected-output data** for `cacosh` tests in glibc `libm`. It records per-case reference results across floating formats and rounding modes, not implementation code.

### Important symbols / structure
- Case header lines: `cacosh <real> <imag>` define an input.
- Result lines follow pattern:  
  `= cacosh <rounding> <format> <in_real> <in_imag> : <out_real> <out_imag> : inexact-ok`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Frequent constants indicate branch behavior:
  - `0x1.921fb...p+0` (≈ π/2)
  - `0x3.243f...p+0` (≈ π)

### Dependencies
- Depends on IEEE-754 semantics, runtime rounding-mode control, and target long-double format variants (`intel96`, `m68k96`, `ibm128`).
- Consumed by glibc’s libm test harness and auto-generated baseline comparison flow.

### Integration role
- Acts as a cross-architecture oracle for `cacosh` correctness and reproducibility.
- Validates both numeric value and sign/rounding-sensitive behavior (including signed zero and tiny/subnormal inputs).

### Risks
- Highly brittle to formatting or generator changes (non-semantic diffs can be huge).
- Architecture-specific last-bit differences can be misread as regressions if baselines are stale.
- `inexact-ok` emphasis may hide attention from other FP exception expectations unless checked elsewhere.

### Study notes
- This segment stresses **branch-cut and near-singularity zones**:
  - inputs near `±1` with tiny imaginary parts,
  - very small/subnormal real/imag parts (`p-1000`, `p-10000`, `p-16385`, etc.),
  - sign combinations around `±0`.
- Clear symmetry patterns appear:
  - conjugate/sign flips in input generally mirror in imaginary output sign,
  - `-1 ± 0i` paths produce imaginary parts near `±π`,
  - `+1 ± 0i` paths collapse toward zero result components.
- Good chunk for auditing rounding-mode sensitivity and signed-zero handling in complex elementary functions.

### Chunk 4: `chunk-400702661263-00004-of-00020`

### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (bytes `786432-1048576`)

**Purpose**
- This chunk is generated expected-output data for `cacosh` (complex inverse hyperbolic cosine) in glibc libm tests.
- It records per-case expected real/imaginary results plus floating-point exception expectations.

**Important symbols / structure**
- Repeated record form:
  - `= cacosh <rounding-mode> <fp-format> <re> <im> : <out_re> <out_im> : <status>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags seen: `inexact-ok`, and for tiny outputs also `underflow errno-erange-ok`.

**What this chunk focuses on**
- Heavy concentration around branch/conditioning boundaries:
  - Inputs near `±1` (e.g. `0x1.000002p+0`, `0x1.0000000000001p+0`, negatives).
  - Tiny/subnormal components (e.g. `0x1p-52`, `0x1.fp-1025`, `0xf.8p-1028`, `0x8p-152`).
  - Signed zeros (`0.0`, `-0.0`) and sign-sensitive quadrants.
- Cross-format expected differences are explicit (last-bit deltas by rounding mode and format).

**Dependencies / coupling**
- Depends on glibc libm test harness conventions and architecture-specific long-double encodings (`intel96`, `m68k96`, `ibm128`).
- Implicitly coupled to IEEE-754 rounding semantics and errno/exception policy in the test framework.

**Integration role**
- Acts as oracle data for regression testing `cacosh` implementations across architectures and precision types.
- Ensures deterministic conformance for corner cases where branch cuts, signed zeros, underflow, and rounding are easy to break.

**Risks**
- Very brittle to algorithmic or constant-tuning changes: tiny numeric shifts can invalidate large blocks.
- Platform-specific behavior (especially `ibm128` underflow/errno cases) can cause false failures if environment/config differs.
- File is machine-generated and massive; manual edits are error-prone.
- Chunk ends mid-token (`inex...`), so this is a partial view and not self-contained.

**Study notes**
- The dataset strongly validates branch-cut/sign conventions (not just magnitudes), especially around `x≈±1` with tiny `y`.
- Inference from entries: negative-real-axis cases keep imaginary outputs near `±π`, with sign behavior tied to input imaginary sign and signed zero.
- For near-`x=1` with tiny imaginary parts, outputs probe subnormal/underflow handling and errno policy in addition to numeric accuracy.

### Chunk 5: `chunk-400702661263-00005-of-00020`

## CHUNK Research Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (bytes `1048576-1310720`)

**Purpose**
- This chunk is a generated expected-results table for `cacosh` (complex inverse hyperbolic cosine) across many edge-case inputs.
- It records reference outputs per floating format and rounding mode, plus expected exception behavior.

**Important Symbols / Configuration**
- Function under test: `cacosh`.
- Per-case schema is effectively:
  `= cacosh <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : <flags>`.
- Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats present: `binary32`, `binary64`, `binary128`, `intel96`, `m68k96`, `ibm128`.
- Status/exception markers: `inexact-ok`, and in rare cases `underflow errno-erange-ok`.
- Case separators like `cacosh <x> <y>` indicate grouped input points.

**Dependencies**
- Depends on IEEE-754 behavior, per-target floating ABI (`long double` variants), and runtime rounding-mode control.
- Depends on math error signaling conventions (`underflow`, `errno` expectations).

**Integration Role**
- Acts as a golden-output artifact for glibc/libm validation of `cacosh`.
- Provides cross-architecture/regression coverage for branch-cut behavior, signed zero, subnormals, and near-threshold values around `±1`.

**Risks**
- Highly ABI-specific expectations (especially `intel96`/`m68k96`/`ibm128`) are brittle if toolchain/runtime FP semantics drift.
- `errno-erange` expectations can fail if math error handling policy changes.
- Large generated tables are hard to review manually; accidental regeneration diffs can be noisy.

**Study Notes**
- This region emphasizes boundary behavior near `Re(z)=±1`, tiny imaginary parts (`±0`, subnormals), and extremely small real parts.
- Imaginary outputs near negative real axis track expected branch values near `±π` (hex around `0x3.243f6a...`), with sign tied to input-side approach and signed zero.
- Real outputs near `x≈1` show tiny positive magnitudes and rounding-mode-sensitive ulp changes.
- One notable anomaly pattern: `ibm128` lines occasionally include `underflow errno-erange-ok`, unlike most other formats in this chunk.

### Chunk 6: `chunk-400702661263-00006-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (chunk `00006/00020`)

- **Purpose**
  - Auto-generated expected-results table for `cacosh` (`complex acosh`) in glibc libm tests.
  - This chunk focuses on hard boundary cases: values near `x = ±1`, tiny imaginary parts, signed zero variants, and subnormal/extreme-magnitude inputs.

- **Important symbols/configuration visible in this chunk**
  - Test record shape:  
    `= cacosh <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : <status...>`
  - Rounding modes exercised: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers: `inexact-ok`, plus some `underflow errno-erange-ok`.
  - Special-case headers like `cacosh <x> <y>` separate grouped vectors.

- **Dependencies and context (from format, not code)**
  - Depends on glibc’s libm test harness and generated reference data for multi-format/multi-rounding validation.
  - Data is architecture-sensitive (`intel96`, `m68k96`, `ibm128`) and rounding-mode-sensitive by design.

- **Integration role**
  - Acts as a numeric oracle for regression testing: verifies that `cacosh` behavior (value, sign of zero, exceptions/errno behavior) matches expected semantics across floating-point implementations.
  - Critical for detecting subtle regressions in complex branch-cut handling and near-underflow behavior.

- **Risks / fragility points**
  - Extremely sensitive to tiny ULP differences; harmless algorithm/toolchain changes can cause large textual diffs.
  - Sign-of-zero in imaginary outputs (`+0` vs `-0`) is explicitly checked and easy to break.
  - Underflow/`errno` expectations vary by format/path; nonuniform behavior across ABIs is a common failure source.

- **Study notes**
  - This chunk is dominated by symmetry and branch-cut checks around `±1 ± i·0`, `±1 ± i·subnormal`.
  - Imaginary outputs near `±π/2` and `±π` appear repeatedly for negative-real-side branch behavior.
  - For tiny imaginary inputs, outputs often show mode-dependent last-bit flips, confirming directed-rounding coverage rather than pure value-only checks.

### Chunk 7: `chunk-400702661263-00007-of-00020`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (bytes 1572864–1835008)

- **Purpose**
  - This chunk is an auto-generated expected-output table for `cacosh` (complex inverse hyperbolic cosine) tests.
  - It encodes reference results for many edge-case inputs, not implementation code.

- **Important symbols / structure**
  - Repeating record format:  
    `= cacosh <rounding-mode> <fp-format> <real-in> <imag-in> : <real-out> <imag-out> : <flags>`
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations include `inexact-ok`, and in tiny/subnormal regions also `underflow errno-erange-ok`.

- **What this chunk stresses**
  - Inputs around branch/singularity-sensitive points: near `±1`, `±0`, tiny/subnormal values (`0x1p-106`, `0xf.8p-1028`, etc.), and signed zero (`±0x0p+0`).
  - Sign-dependent imaginary outputs near multiples of `pi`/`pi/2` (hex values like `0x3.243f6a...` and `0x1.921fb5...` show up repeatedly).
  - Cross-format rounding differences in last bits, especially for extended/quad formats.

- **Dependencies and integration role**
  - Depends on glibc’s libm test harness format and per-format math backends.
  - Serves as the oracle data used during regression testing to verify `cacosh` correctness and FP exception/errno behavior across architectures and rounding modes.

- **Risks / maintenance concerns**
  - Highly brittle to tiny numeric drift; a 1-ULP change can fail tests.
  - Platform-specific long-double formats (`intel96`, `m68k96`, `ibm128`) can produce expected divergences; wrong target-format mapping will cause false failures.
  - Signed-zero and underflow/`errno` expectations are easy to regress in refactors.

- **Study notes**
  - Treat this as **data**, not logic: investigate generator/input specs when updating behavior.
  - When debugging failures, first classify by dimension: rounding mode, FP format, signed-zero polarity, and near-`±1` branch behavior.

### Chunk 8: `chunk-400702661263-00008-of-00020`

## `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (chunk `00008/00020`)

### Purpose
This chunk is a **generated expected-results dataset** for `cacosh` (complex inverse hyperbolic cosine) in glibc/libm tests.  
It enumerates exact hex outputs and status flags for many edge-case inputs.

### Important symbols / configuration visible in chunk
- Function under test: `cacosh`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Input/output structure pattern:
  - `= cacosh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Flags observed:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`

### Dependencies
- Depends on libm test harness behavior for:
  - per-rounding execution (fenv)
  - target-specific floating formats/long double variants
  - exception/errno checking policy
- Data implicitly depends on platform math ABI differences (especially `intel96`/`m68k96`/`ibm128`).

### Integration role
- Acts as a **golden baseline** for automated regression checks.
- Validates numerics at branch cuts and near-singular points across rounding modes and type formats.
- Confirms both value correctness and FP side effects (`inexact`, `underflow`, errno expectations).

### Risks / gotchas
- Extremely brittle to legitimate implementation or toolchain changes (ULP-level differences).
- Easy to misread: this is output data, not algorithm source.
- Cross-format differences are intentional; normalizing them away would hide ABI-specific regressions.
- Underflow/errno expectations vary by format (`ibm128` often shows explicit `errno-erange-ok`).

### Study notes
- This chunk heavily targets `x≈±1`, tiny imaginary parts (`±0`, subnormal magnitudes like `0x8p-152`, `0xf.8p-1028`), and sign-of-zero behavior.
- Imaginary result sign flips and near-`pi` constants (`0x3.243f...`, `0x1.921fb...`) track branch-cut conventions.
- For analysis, group by:
  1. input family (`±1`, `±1+ulp`, tiny `im`)
  2. rounding mode
  3. format
  to separate mathematical behavior from representational/ABI effects.

### Chunk 9: `chunk-400702661263-00009-of-00020`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (bytes 2097152–2359296)

### Purpose
This chunk is generated numeric oracle data for `cacosh` (complex inverse hyperbolic cosine) in glibc’s libm tests. It records expected outputs and floating-point exception expectations for many edge-case inputs.

### Important symbols / configuration seen
- Function under test: `cacosh`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status tags:
  - `inexact-ok` (very common)
  - `underflow` + `errno-erange-ok` (appears for tiny/subnormal-result cases in some formats)
- Input/output encoding: hexadecimal floating literals for real/imag parts.

### Dependencies and assumptions
- Depends on per-format floating behavior and rounding-mode control (`fenv` semantics).
- Depends on target long-double format differences (`intel96`/`m68k96`/`ibm128`) being modeled explicitly.
- As test-output data, it is consumed by glibc math test harness logic rather than executed directly.

### Integration role
- Acts as a regression baseline for cross-architecture correctness of `cacosh`.
- This region focuses heavily on branch-sensitive neighborhoods:
  - real part near `±1`
  - signed zero and tiny imaginary parts (`0x0`, `±0x8p-152`, `0x4p-1076`, `0xf.8p-16388`)
- Verifies both numeric value and exception/errno behavior, not just approximate magnitude.

### Risks / fragility
- Very sensitive to rounding and long-double ABI; small implementation/runtime changes can cause expected-last-bit mismatches.
- Underflow+errno expectations are platform-dependent hot spots and likely failure points in ports/toolchain changes.
- File is auto-generated and huge; manual edits are high-risk and hard to review.

### Study notes
- Line pattern is effectively:  
  `= cacosh <round> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Observed behavior in this chunk:
  - Near `x=+1`, outputs can collapse to very small real/imag components (including exact zeros).
  - Near `x=-1`, imaginary outputs cluster around values near `±pi`-related branch values (seen as hex around `0x3.243f...`).
  - Sign-of-zero and tiny-sign propagation are explicitly tested (`0x0p+0` vs `-0x0p+0`).
- Since this is chunked data, coverage conclusions should be limited to these near-branch and tiny-input regions only.

### Chunk 10: `chunk-400702661263-00010-of-00020`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (chunk-00010)

- **Purpose**
  - This is generated oracle/output data for `cacosh` libm tests, not implementation code.
  - It records expected complex results and FP-status expectations across many edge-case inputs.

- **Important symbols / configuration visible in chunk**
  - Function tag: `cacosh`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Result/status annotations: `inexact-ok`, `underflow`, `errno-erange-ok`.
  - Inputs/outputs are hex-float real+imag pairs, with explicit signed zero (`0x0p+0`, `-0x0p+0`).

- **Dependencies / assumptions**
  - Depends on glibc auto-libm test generation + runtime comparison harness.
  - Assumes IEEE-754 behavior, platform-specific long-double formats, rounding-mode control, exception/errno handling.
  - Encodes per-format expected last-bit differences.

- **Integration role**
  - Acts as a golden baseline for regression/portability testing of `cacosh`.
  - Verifies branch-cut/sign conventions (notably around negative real axis), tiny/subnormal handling, and rounding-direction correctness.

- **Risks / maintenance concerns**
  - Very brittle to tiny algorithmic or toolchain FP changes (1 ulp shifts cause diffs).
  - Cross-arch format differences (`intel96`/`m68k96`/`ibm128`) can create noisy failures if environment mismatches.
  - Mixed value+status expectations (`underflow` + `errno`) raise false failures if libc exception policy changes.
  - This is a partial chunk; final line is truncated, so local interpretation must avoid assuming completeness.

- **Study notes (from observed patterns)**
  - Strong symmetry coverage: sign-flipped imaginary inputs, `±0` handling, and near-axis conjugate behavior.
  - Heavy focus near critical points: around `x≈±1`, tiny imaginary parts (`-0x8p-152`, `-0x4p-1076`, `-0xf.8p-16388`), and near-unit magnitudes (`0x0.ffffffp0`).
  - For negative-real branch cases, imaginary outputs cluster near `±pi` (hex around `0x3.243f6a...`), validating branch choice.
  - Multiple entries explicitly check subnormal/underflow propagation and rounding-mode-dependent endpoint selection.

### Chunk 11: `chunk-400702661263-00011-of-00020`

### `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (chunk `00011/00020`)

**Purpose**
- Generated reference-output data for `cacosh` tests in glibc `libm`.
- Encodes expected complex results across rounding modes and floating formats for difficult edge/near-branch inputs.

**Important symbols / structure in this chunk**
- Case header lines: `cacosh <real> <imag>`.
- Expected-result lines: `= cacosh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status-flags>`.
- Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status flags observed: `inexact-ok`, plus many `underflow errno-erange-ok` for tiny-result regimes.

**Dependencies**
- Depends on glibc’s `libm-test` harness output format and per-type backends.
- Depends on floating-point environment behavior (`fenv`) for rounding-mode-sensitive checks.
- Depends on architecture ABI/type models (`long double` variants: `intel96`, `m68k96`, `ibm128`, `binary128`).

**Integration role**
- Acts as a golden baseline consumed by automated math tests.
- Verifies cross-platform numerical consistency and exception/errno behavior for `cacosh`.
- Helps detect regressions in branch-cut handling, signed-zero behavior, and subnormal/underflow handling.

**Notable coverage in this chunk**
- Extensive sign combinations around tiny values: `±0`, `±1p-23`, `±1.fp-129`, `±1p-52`, `±1.fp-1025`.
- Near-critical points around `|imag|≈1` and `real≈±1` (e.g., `0x0.fffffffffffff8p0`, `-0x1p+0`), where branch behavior is sensitive.
- Consistent per-rounding one-ulp shifts in real/imag outputs, confirming directed-rounding expectations.

**Risks**
- File is very large and mechanically generated; manual edits are high-risk and likely to desync from generator logic.
- Platform-specific type/rounding differences can cause noisy failures if toolchain/ABI assumptions change.
- `errno`/underflow expectations are subtle; changes in exception policy can produce broad test churn.

**Study notes**
- Read this as a specification artifact, not hand-written logic.
- Focus first on pattern families: same input over all formats and roundings, then compare only delta fields.
- For debugging failures, isolate one input tuple and inspect: rounding direction, format, expected status flags, and signed-zero polarity.

### Chunk 12: `chunk-400702661263-00012-of-00020`

### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (bytes `2883584-3145728`)

- **Purpose:** This is autogenerated expected-output data for glibc `libm` testing of `cacosh` (complex inverse hyperbolic cosine). It enumerates reference results and accepted FP exceptions/errno behavior.
- **Observed record format:**  
  `= cacosh <rounding-mode> <fp-format> <real-in> <imag-in> : <real-out> <imag-out> : <status-flags>`
- **Important symbols/configuration in this chunk:**
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers: `inexact-ok`, `underflow`, `errno-erange-ok`.
  - Hex-float literals dominate (`0x...p...`) for exact cross-platform reproducibility.
- **Input regimes covered heavily here:**
  - Branch-cut-adjacent points around real axis and \|x\|≈1 (`±1`, `±0.5`, `±0.ffff...p-4`).
  - Signed-zero combinations (`+0.0`, `-0.0`) in both real/imag parts.
  - Subnormal/tiny magnitudes (`0x8p-152`, `0xf.8p-1028`, `0x1.fp-1025`) to stress underflow handling.
- **Integration role:** This file is a golden-output corpus consumed by glibc’s auto-libm test harness; runtime `cacosh` outputs are checked against these per-format, per-rounding expectations.
- **Risks / fragility points:**
  - Platform-specific long-double behavior (`intel96`/`m68k96`/`ibm128`) can differ by 1 ulp and exception signaling.
  - Signed-zero and branch-cut sign conventions are easy regression points for complex functions.
  - `underflow errno-erange-ok` appears in many tiny-input cases (notably `ibm128` too), so errno/exception policy changes can cause widespread expected-output churn.
- **Study notes:**
  - Lines beginning with `cacosh <re> <im>` appear to start a new input block; following `=` lines enumerate modes/formats.
  - This chunk is clearly mid-file and repetitive by design; avoid manual editing and treat as generated artifact.

### Chunk 13: `chunk-400702661263-00013-of-00020`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (bytes 3145728–3407872)

### Purpose
This chunk is generated expected-output data for `cacosh` (complex inverse hyperbolic cosine) tests in glibc/libm. It records per-case reference results and accepted FP/errno behavior across multiple floating-point formats and rounding modes.

### Important symbols/configuration seen
- Function under test: `cacosh`.
- Rounding modes encoded in each line: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Result annotations/acceptance flags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
- Test-vector style:  
  `= cacosh <rounding> <format> <re-in> <im-in> : <re-out> <im-out> : <flags>`

### What this chunk focuses on
- Dense coverage around branch-sensitive regions:
  - signed zero combinations (`±0`, `±0x0p+0`)
  - tiny/subnormal values (`0x8p-152`, `0xf.8p-1028`, very small exponents)
  - values near `±1` (`0x0.ffffffffffffffffp0`, `-0x1p+0`, etc.)
- Shows expected sign behavior of imaginary outputs around branch cuts (e.g., `±pi/2`-like and near-`pi`-like outputs depending on quadrant/signs).
- Captures architecture/format-specific last-bit differences, especially for `ibm128` and extended-precision formats.

### Dependencies and integration role
- Depends on the libm test generator/harness format (not shown in this chunk) and IEEE-754 rounding/exception semantics.
- Acts as golden baseline data consumed by test runners to validate `cacosh` correctness and acceptable exceptions per target FP format/ABI.

### Risks / maintenance concerns
- Highly brittle to implementation or toolchain changes at LSB level; tiny numeric drift can cause broad diff noise.
- Cross-architecture variance is intentional here, but easy to misread as regressions if format/rounding context is ignored.
- `errno`/underflow expectations are platform-policy-sensitive (`errno-erange-ok` appears selectively).
- Because this is a partial chunk, generator metadata and case provenance are missing, limiting root-cause traceability from this excerpt alone.

### Study notes
- When triaging failures, group first by `(format, rounding mode)` before per-case inspection.
- Prioritize edge families in this chunk: near-zero signed inputs, subnormals, and near-`±1` branch-boundary cases.
- Treat `inexact-ok` and `errno-erange-ok` as explicit acceptance criteria, not incidental output text.

### Chunk 14: `chunk-400702661263-00014-of-00020`

## `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (chunk `00014/00020`)

- **Purpose:** This chunk is generated test oracle data for `cacosh` in glibc libm, listing expected complex outputs and floating-point exception behavior for many edge-case inputs.
- **Important symbols/configuration:**  
  - Record shape: `= cacosh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status...>`  
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`  
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`  
  - Status markers include `inexact-ok`, `underflow`, `errno-erange-ok`.
- **Dependencies:** Tied to IEEE-754 semantics, active rounding mode behavior, long-double ABI variants (80-bit/96-bit, IBM128, IEEE128), and glibc’s libm test harness/parser for these auto-generated files.
- **Integration role:** Acts as a platform-aware expected-output baseline used by automated libm regression tests; implementation changes in `cacosh` are validated against these exact per-format/per-rounding expectations.
- **Risks/fragility:**  
  - Extremely sensitive to 1-ULP differences and sign-of-zero handling.  
  - Branch-cut behavior around real-axis boundary points (near `±1`, tiny imaginary perturbations) can regress silently if only coarse tests are used.  
  - `underflow`/`errno` expectations differ by format (notably some `ibm128` cases), so cross-platform test interpretation is nontrivial.
- **Study notes from this chunk:**  
  - Heavy focus on near-boundary inputs: `±0`, `±1`, `±(1−ε)`, and tiny/subnormal imaginary parts (`0x8p-152`, `0x4p-1076`, `0xf.8p-16388`).  
  - Repeated signed-zero variants verify branch selection and imaginary-sign conventions.  
  - Imaginary outputs near `±pi/2` and near-`pi` branch values are exercised with rounding-mode LSB shifts.  
  - The chunk is a partial slice; it ends mid-stream, so full-case grouping must be read with adjacent chunks.

### Chunk 15: `chunk-400702661263-00015-of-00020`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (bytes `3670016-3932160`)

- **Purpose**: This chunk is generated numeric baseline output for `cacosh` (complex inverse hyperbolic cosine) in glibc/libm tests, not implementation code. It encodes expected results per floating format and rounding mode.
- **Important symbols/configuration**:
  - Test record shape: `= cacosh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status-flags>`.
  - Rounding modes exercised: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats exercised: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations seen: `inexact-ok`, `underflow`, `errno-erange-ok`, and expected-failure marker `xfail:ibm128-libgcc`.
- **What this chunk focuses on**:
  - Heavy coverage of **near-zero / subnormal** inputs (`0x8p-152`, `0x4p-1076`, `0xf.8p-16388`, `0x1p-63`) and signed zeros.
  - Symmetry/sign behavior across `±0`, `±tiny`, and `±0.5` in real/imag parts.
  - Branch-sensitive outputs near `pi/2` and near `pi` (imaginary component around `0x1.921fb...` and around `0x3.24...`).
- **Dependencies / coupling**:
  - Coupled to glibc libm test harness and platform FP ABI details (notably long-double variants `intel96`, `m68k96`, and IBM double-double `ibm128`).
  - Depends on rounding-mode control and floating exception/errno behavior from runtime/libgcc/libc math stack.
- **Integration role**:
  - Acts as oracle data for regression testing `cacosh` correctness across architectures/toolchains.
  - Validates both numerical values and exception-policy behavior (inexact/underflow/errno).
- **Risks / fragility**:
  - Very sensitive to tiny last-bit differences across toolchains/CPUs; benign drift can fail textual comparisons.
  - `ibm128` `xfail` entries indicate known unresolved behavior; changes there can flip expected outcomes.
  - Underflow/errno expectations are easy to break when algorithms or compiler flags change.
- **Study notes**:
  - In this region, outputs show consistent conjugation/sign patterns for `±imag` inputs and signed-zero propagation.
  - For tiny imaginary inputs with moderate real inputs, real output often underflows while imaginary output stays near analytic branch values.
  - Because this is a mid-file chunk and ends truncated (`= c`), interpretation should be limited to observed cases only.

### Chunk 16: `chunk-400702661263-00016-of-00020`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (bytes `3932160-4194304`)

### Purpose
This chunk is generated expected-output data for `cacosh` libm tests. It records per-platform/per-rounding expected results for complex inputs concentrated around numerically sensitive regions: tiny/subnormal values, signed zero, and values near branch points (`~±1` with very small imaginary/real perturbations).

### Important symbols and configuration visible in chunk
- Test record form:
  - Header cases like `cacosh <real> <imag>`
  - Result lines like `= cacosh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Rounding-mode coverage:
  - `downward`, `tonearest`, `towardzero`, `upward`
- Floating-format/ABI coverage:
  - `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Exception/behavior markers:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - expected known-failure marker: `xfail:ibm128-libgcc`
- Numerically meaningful constants repeatedly appearing in outputs:
  - `0x1.921fb...` (pi/2 scale)
  - `0x3.243f6a...` (pi scale)

### Dependencies and integration role
- This data depends on:
  - `cacosh` implementation behavior
  - active rounding mode
  - target floating ABI/backend behavior (notably 96-bit extended and 128-bit variants)
- Integration role:
  - Baseline oracle for glibc math regression testing
  - Used to detect output/exception drift across architectures and toolchains
  - Encodes both strict expectations and tolerated known deviations (`xfail`)

### Risks and fragility
- Highly sensitive to:
  - tiny ULP-level differences across formats and rounding directions
  - underflow/errno handling policy differences
  - backend/libgcc-specific behavior (`ibm128` shows explicit xfails)
- Potential maintenance risk:
  - Large generated files are hard to review manually; accidental regeneration diffs can be noisy and obscure real regressions.

### Study notes
- Focus areas in this chunk:
  - Signed-zero behavior (`±0` input components) and sign of imaginary output.
  - Branch-cut vicinity near `Re(z)≈±1` with tiny imaginary perturbations, where output imag part tracks near `±pi/2` or `±pi`.
  - Underflow handling for subnormal real-part outputs and how that differs by format/rounding.
- For deeper analysis, compare one input tuple across all four rounding modes and all formats to isolate format-specific vs rounding-specific effects.

### Chunk 17: `chunk-400702661263-00017-of-00020`

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (chunk-00017)

- **Purpose**
  - This chunk is auto-generated expected-output data for glibc `libm` tests of complex inverse hyperbolic cosine, `cacosh`.
  - It encodes oracle results for many edge-case inputs, floating-point formats, and rounding modes.

- **Important symbols / structure**
  - Record form is:
    - `= cacosh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status flags>`
  - Case headers like `cacosh <x> <y>` introduce a test-point block.
  - Rounding modes shown: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats shown: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status flags include `inexact-ok`, and for some tiny-result paths `underflow` plus `errno-erange-ok`.

- **What this chunk is stressing**
  - Branch-cut and sign behavior near real-axis boundaries (`±1`, `±0.ffff...`, signed zero inputs/outputs).
  - Tiny/subnormal imaginary parts (`0x8p-152`, `0xf.8p-1028`) to validate underflow/rounding handling.
  - Cross-format consistency with expected last-bit differences by type and rounding mode.
  - Correct imaginary branch selection (values around `±pi/2` and near `pi` are visible in hex constants).

- **Dependencies / integration role**
  - Depends on glibc’s libm-test generator/harness conventions and hex-float parser.
  - Consumed by the libm regression test runner as golden expected results, not handwritten logic.
  - Serves as architecture-aware conformance data for `cacosh` behavior across floating-point ABIs.

- **Risks / maintenance concerns**
  - Very large, repetitive generated data is hard to review manually; accidental edits are high risk.
  - Small textual differences can be valid per-format rounding, so naïve diff review can misclassify failures.
  - Platform-specific formats (`intel96`, `m68k96`, `ibm128`) increase portability/debug complexity.

- **Study notes**
  - Treat this as a data oracle file; debugging should map failing lines back to input tuple + rounding mode.
  - Signed-zero handling is prominent here; many checks ensure correct sign propagation in imaginary outputs.
  - Underflow+`errno-erange-ok` appears selectively (not all formats/paths), which is important for expected-flag validation.

### Chunk 18: `chunk-400702661263-00018-of-00020`

## `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (chunk 18/20)

- **Purpose**: This is expected-output data for glibc `cacosh` libm tests, not implementation code. It records reference results for many inputs, rounding modes, and FP formats.
- **Important symbols/structure**:
  - Case header lines like `cacosh <real> <imag>` define the input pair.
  - Result lines use `= cacosh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status flags>`.
  - Rounding modes seen: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats seen: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers include `inexact-ok`, plus occasional `underflow errno-erange-ok`.
- **What this chunk focuses on**:
  - Very small/subnormal inputs (`0x1p-105`, `0x8p-152`, `0x4p-1076`, `0x1.fp-1025`, `0x1.fp-16385`).
  - Signed-zero sensitivity (`0.0` vs `-0.0`) in real/imag parts.
  - Values near branch-sensitive boundaries (`±1`, `±0x0.ffffffff...p0`, and tiny imaginary perturbations).
  - Cross-format consistency and expected last-bit differences by rounding mode.
- **Dependencies (from visible format)**:
  - Depends on a test harness that can set rounding mode and evaluate `cacosh` per floating-point format.
  - Depends on parser logic for hex-float literals and status annotations.
- **Integration role**:
  - Acts as golden/reference output for automated libm conformance/regression checks across architectures and FP ABIs.
  - Encodes behavior expectations for edge cases (branch cuts, underflow signaling, signed-zero handling).
- **Risks / maintenance concerns**:
  - Extremely dense numeric baselines are fragile to tiny ULP shifts; unrelated implementation changes can trigger large diffs.
  - Architecture-specific formats (`intel96`, `m68k96`, `ibm128`) increase portability/debug complexity.
  - Distinguishing acceptable flag differences (`inexact`, `underflow`, `errno`) from real regressions is nontrivial.
- **Study notes**:
  - Treat this as data-spec for `cacosh` behavior at boundaries.
  - For debugging failures, first match: input tuple, rounding mode, FP format, then compare ULP and flags.
  - Signed-zero and near-`|imag|=1` cases are prominent in this chunk and likely high-value for targeted review.

### Chunk 19: `chunk-400702661263-00019-of-00020`

### CHUNK Notes: [sources/base-system/glibc/math/auto-libm-test-out-cacosh](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/math/auto-libm-test-out-cacosh) (chunk 19/20)

- **Purpose**
  - This chunk is auto-generated expected-output data for `cacosh` libm tests, not algorithm code.
  - It enumerates cross-platform/cross-format numeric expectations for sensitive complex inputs near branch boundaries and tiny/subnormal magnitudes.

- **Important symbols / configuration visible in this chunk**
  - Function under test token: `cacosh`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations: `inexact-ok`, plus frequent `underflow errno-erange-ok` on tiny-real outputs.
  - Inputs heavily stress:
    - Signed zeros (`0x0p+0`, `-0x0p+0`).
    - Values near `±1` and `±0.ffff...p-4` (branch-cut edges).
    - Very small imaginary/real parts (`0x8p-152`, `0x4p-1076`, `0xf.8p-16388`).
  - Outputs show expected phase constants around `π/2` (`0x1.921fb...p+0`) and near `π` (`0x3.243f...p+0`) depending on quadrant/sign.

- **Dependencies and integration role**
  - Depends on glibc’s libm test harness/parser conventions (line schema and flags).
  - Acts as oracle data consumed by automated math regression tests for `cacosh` implementations across target floating-point formats and rounding modes.
  - Integration value: catches ABI/architecture-specific last-bit and exception/errno behavior drift.

- **Risks / maintenance concerns**
  - High brittleness: many expected values differ by 1 ulp across rounding modes and formats; accidental regeneration with changed toolchain/FP environment can create noisy diffs.
  - Signed-zero and branch-cut behavior is subtle; “fixes” in implementation can break many lines if principal value conventions shift.
  - Mixed underflow/errno expectations (`errno-erange-ok`) are platform-sensitive and prone to false regressions if fenv/errno handling changes.

- **Study notes**
  - Read this as a behavior matrix, not hand-maintained test logic.
  - Focus review on pattern-level invariants:
    - Conjugate/sign symmetry between `+0` and `-0` imaginary parts.
    - Correct branch-side imaginary angle (`±π/2`, near `π`) for `Re(z)` around `[-1,1]` and `< -1`.
    - Rounding-mode monotonic last-bit movement in each format.
  - For debugging failures, group by `(format, rounding mode, input family near ±1/tiny)` before inspecting single-line ulp mismatches.

### Chunk 20: `chunk-400702661263-00020-of-00020`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cacosh` (chunk `00020/00020`)

### Purpose
This chunk is generated test-output data for `cacosh` (complex inverse hyperbolic cosine), not implementation code.  
It records expected per-platform/per-rounding results for many edge and near-branch inputs.

### Important symbols / configuration visible in chunk
- Function under test: `cacosh`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Result annotations: `inexact-ok`, plus occasional `underflow errno-erange-ok`
- Record shape:
  - Case header: `cacosh <real> <imag>`
  - Expected line: `= cacosh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`

### Dependencies inferred from this chunk
- Depends on a test harness that can set rounding mode and evaluate multiple floating formats.
- Depends on architecture/libc floating ABI differences (`intel96`, `m68k96`, `ibm128`) being explicitly modeled.
- Depends on exception/errno tracking (underflow + ERANGE checks).

### Integration role
- Acts as oracle data for libm regression tests: implementation outputs are compared against these expected hex-float results and flags.
- Covers numerically sensitive regions: near `±1`, signed zeros (`±0.0`), tiny/subnormal inputs (`0x1p-112`, `0x4p-1076`, `0xf.8p-16388`), and mixed-sign complex quadrants.
- Validates branch/sign behavior of imaginary part (notably around `±pi/2` and `±pi`) across modes/formats.

### Risks
- Very high brittleness to tiny ULP shifts; small algorithm/toolchain changes can cause widespread diff churn.
- Cross-platform false positives possible if long-double or quad semantics differ from expected ABI assumptions.
- `underflow errno-erange-ok` expectations are platform-policy-sensitive; errno behavior may diverge without a true math regression.

### Study notes
- Signed-zero propagation is heavily exercised (`0.0`, `-0.0` on both real/imag parts).
- Near-boundary values around `|x|≈1` show tiny real outputs and large phase-sensitive imaginary outputs, useful for branch-cut verification.
- The tail includes both “small perturbation” cases and ordinary complex points (e.g., `0.75 + 1.25i`, `-2 - 3i`) to confirm general correctness after edge-case sweeps.
