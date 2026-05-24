# Research: sources/base-system/glibc/math/auto-libm-test-out-catanh

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-catanh`
Chunk count: 17

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00001-of-00017_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00002-of-00017_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00003-of-00017_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00004-of-00017_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00005-of-00017_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00006-of-00017_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00007-of-00017_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00008-of-00017_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00009-of-00017_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00010-of-00017_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00011-of-00017_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00012-of-00017_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00013-of-00017_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00014-of-00017_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00015-of-00017_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00016-of-00017_research.md` |
| 17 | 4194304-4444383 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catanh/chunk-cd35f0521003-00017-of-00017_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cd35f0521003-00001-of-00017`

### CHUNK Research Notes: `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk 1/17)

**Purpose**
- This is an auto-generated libm conformance/accuracy output fixture for `catanh` (complex inverse hyperbolic tangent).
- It encodes expected results across rounding modes and floating-point formats for many edge/stress inputs (signed zero, huge magnitudes, mixed-sign components).

**Important Symbols / Configuration Encoded**
- Function under test: `catanh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations:
  - `inexact-ok`
  - `underflow` / `underflow-ok`
  - `errno-erange-ok`
  - expected failures like `xfail:ibm128-libgcc`.
- Test record structure appears as:
  - input header line: `catanh <real> <imag>`
  - per-mode expected line: `= catanh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags...>`.

**Dependencies / Coupling**
- Coupled to glibc math test harness parser for this text format.
- Coupled to platform FP implementations and ABI-specific long-double variants.
- Coupled to libgcc behavior for `ibm128` (explicit xfail markers indicate known toolchain variance).

**Integration Role**
- Serves as a golden-output baseline for regression testing of `catanh` in glibc/libm across architectures and rounding modes.
- Validates both numeric values and FP exception/errno behavior.

**Observed Numerical Patterns (from this chunk)**
- Large real inputs produce tiny real outputs and imaginary parts near `±π/2` (`0x1.921fb...p+0`), consistent with expected asymptotics.
- Sign propagation for `+0/-0` is explicitly tested and preserved in outputs.
- Extreme-magnitude cases trigger underflow/`ERANGE` expectations in some formats.
- Architecture-dependent tail-bit differences are explicitly encoded.

**Risks / Maintenance Concerns**
- Very large generated file size increases review/merge noise and makes manual diffing difficult.
- Architecture- and toolchain-specific expected values can drift; fragile if regenerated with different compiler/libgcc behavior.
- `xfail` entries can mask real regressions if not periodically revalidated.
- Chunk ends mid-line (`inexac`), so this is an incomplete view; full-file conclusions should wait for all chunks.

**Study Notes**
- To understand failures, prioritize parsing rules + flag semantics before numeric deltas.
- Treat `ibm128`/extended-precision lanes separately when triaging.
- Compare failures by grouping first on `(input, format)`, then by rounding mode; many differences are 1-ulp mode-dependent rather than algorithmic bugs.

### Chunk 2: `chunk-cd35f0521003-00002-of-00017`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk `00002/00017`)

### Purpose
This chunk is golden-output data for glibc libm tests of complex inverse hyperbolic tangent (`catanh`). It records expected results across floating-point formats, rounding modes, and edge-case inputs (very large magnitudes, signed zeros, sign combinations).

### Important symbols/configuration seen
- Test record pattern:
  - Case header: `catanh <real> <imag>`
  - Expected lines: `= catanh <rounding> <format> <in> : <out-real> <out-imag> : <flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failures for specific ibm128/libgcc paths).

### Dependencies
- Depends on libm complex `catanh` implementation behavior.
- Depends on IEEE-754 rounding-mode control and per-format semantics.
- Depends on libc/libgcc behavior for underflow + errno signaling.
- Depends on architecture-specific long-double backends (`intel96`, `m68k96`, `ibm128`).

### Integration role
- Acts as a baseline expected-output artifact consumed by glibc math test harnesses.
- Verifies numerics and exception behavior are stable across targets and rounding modes.
- Captures cross-platform differences explicitly (including xfails) so CI can distinguish regressions from known platform quirks.

### Risks / fragility
- Highly brittle to tiny last-bit changes; harmless numeric shifts can cause large textual diffs.
- Platform/toolchain coupling is strong (notably `ibm128-libgcc` xfails).
- This chunk is a partial window (starts/ends mid-stream), so case completeness cannot be assessed here.
- Exception/errno expectations can drift with compiler/libgcc/libm changes, generating noisy failures.

### Study notes
- For huge `|z|`, output matches expected asymptotics: real part trends to tiny values (`~1/x`, often underflowing), imaginary part trends near `±π/2` (`0x1.921fb...p+0`).
- Signed-zero propagation is explicitly validated for imaginary component sign (`+0.0` vs `-0.0`) and output sign.
- Symmetry/sign patterns are exercised thoroughly (`x`, `-x`, `y`, `-y` combinations).
- The dataset includes extreme exponents (`2^900`, `2^10000`, near `2^1023`, `2^16383`) to stress boundary behavior in each floating format.

### Chunk 3: `chunk-cd35f0521003-00003-of-00017`

### CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-catanh` (524288–786432)

**Purpose**
- Generated oracle data for glibc `catanh` (complex inverse hyperbolic tangent) tests.
- Encodes expected outputs across rounding modes and floating formats, including exception/errno expectations.

**Important symbols / configuration observed**
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags: `inexact-ok`, `underflow`, `errno-erange-ok`, `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc`.
- Line structure pattern:  
  `= catanh <round> <fmt> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Strong emphasis on edge inputs: signed zeros, very large magnitudes, near-overflow values, tiny powers of two, and `±1` with tiny imaginary parts.

**Dependencies**
- Depends on glibc libm test harness/parser that consumes `auto-libm-test-out-*` expected-value files.
- Implicit dependency on platform FP semantics and libgcc behavior (explicit `ibm128-libgcc` xfails).

**Integration role**
- Serves as architecture/format-specific truth data for regression testing `catanh`.
- Validates not only numeric results but also IEEE-754 behavior (rounding direction, signed zero propagation, underflow signaling, errno handling).

**Risks / pitfalls**
- `xfail` entries can mask true regressions if baseline assumptions change.
- Dense architecture-specific expectations increase maintenance burden and review difficulty.
- Rounding-mode-sensitive ULP differences are easy to misinterpret as bugs.
- Underflow + `errno` expectations are implementation-sensitive and can drift with toolchain/runtime updates.

**Study notes**
- This chunk is dominated by symmetry/antisymmetry sweeps over sign combinations and magnitude classes; compare paired cases (`x,y`, `-x,y`, `x,-y`, `-x,-y`) to verify consistency.
- Large-imaginary inputs trend to imaginary outputs near `±pi/2` with tiny real components; tiny-real perturbations around `±1` exercise branch-cut/conditioning behavior.
- For investigation, prioritize non-`tonearest` mismatches and all `ibm128` xfail-marked lines first.

### Chunk 4: `chunk-cd35f0521003-00004-of-00017`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk-cd35f0521003-00004-of-00017)

- **Purpose**
  - This chunk is generated test oracle data for `catanh` (complex inverse hyperbolic tangent) in glibc/libm.
  - It enumerates expected outputs and flags for many edge-case inputs, especially values near `±1` and tiny perturbations (`2^-13`, `2^-27`, `2^-33`, etc.), where branch behavior and cancellation are sensitive.

- **Important symbols / format**
  - `catanh <x> <y>` lines define one complex input `(real=x, imag=y)`.
  - `= catanh <rounding> <format> <x> <y> : <out_re> <out_im> : inexact-ok` lines encode expected result per environment.
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tag seen here is consistently `inexact-ok` (inexact is expected/accepted).

- **Configuration axes exercised**
  - Architecture/ABI-sensitive long-double variants (`intel96`, `m68k96`, `ibm128`) are explicitly separated.
  - Same mathematical input is validated across multiple rounding modes, proving bit-level rounding expectations, not just approximate value checks.
  - Inputs sweep sign combinations (`±x`, `±y`) to verify symmetry/antisymmetry and branch-cut sign conventions.

- **Dependencies and integration role**
  - Depends on glibc’s auto-libm test harness/parser that consumes this textual oracle format.
  - Integrates into regression testing for libm correctness across targets/toolchains; protects against numerical drift from algorithm/compiler/FPU changes.
  - This file is data, not implementation logic; failures would point to `catanh` implementation or platform rounding behavior, not to this file’s “code.”

- **Risks / maintenance concerns**
  - Extremely brittle to formatting and last-bit changes; regenerated data must match harness expectations exactly.
  - Platform-specific long-double behavior can cause noisy diffs if tests are regenerated in a mismatched environment.
  - Hard to review manually due to volume; subtle real regressions can be buried in large output changes.

- **Study notes**
  - The dominant test theme in this chunk is near-boundary behavior around unit-magnitude components (e.g., `0x1p+0`, `0x1.000...p+0`, `0x0.ffff...p0`) with tiny orthogonal components.
  - Hex outputs like `0xc.90fdaa...p-4` indicate stable reference constants in the imaginary component across many cases (useful anchor when sanity-checking).
  - Best way to analyze regressions is by grouping diffs by `(rounding mode, FP format)` first, then by input family (`near 1`, `near -1`, tiny offsets).

### Chunk 5: `chunk-cd35f0521003-00005-of-00017`

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk `00005/00017`)

- **Purpose:** This chunk is auto-generated reference output for `catanh` (complex inverse hyperbolic tangent) in glibc `libm` testing. It encodes expected results for many edge/near-edge inputs, not implementation code.
- **Important symbols/configuration:** Repeated schema is `= catanh <rounding> <fp-format> <real-in> <imag-in> : <real-out> <imag-out> : inexact-ok`.  
  Key dimensions present here:
  `rounding` = `downward|tonearest|towardzero|upward`  
  `fp-format` = `binary32|binary64|intel96|m68k96|binary128|ibm128`  
  Status is mostly `inexact-ok` (expected inexact rounding).
- **Observed numeric focus in this chunk:** Dense coverage around branch-sensitive regions near `Re(z)≈±1` and very small perturbations (`0x8p-36`, `0x4p-56`, `0x8p-60`, etc.), with sign/quadrant symmetry sweeps. Imaginary outputs frequently cluster around constants equivalent to `π/4` and `π/2` regions (hex forms like `0xc.90fdaa...p-4`, `0x1.921fb5...p+0`).
- **Dependencies:** Depends on glibc’s auto-libm test infrastructure and platform floating-point model definitions (especially long-double variants `intel96`, `m68k96`, `ibm128`, `binary128`).
- **Integration role:** Acts as a golden-results dataset consumed by test runners to validate per-format/per-rounding correctness and regression stability of `catanh`.
- **Risks:**  
  1. Extremely fragile to manual edits; values differ at last bits by rounding mode/format.  
  2. Cross-architecture mismatch risk if format assumptions change.  
  3. Regeneration drift can create noisy diffs if toolchain/MPFR settings differ.
- **Study notes:** Treat as generated oracle data. For debugging, compare by tuple `(input, rounding, format)` and inspect tiny ULP-level output deltas rather than expecting one canonical value across all formats.

### Chunk 6: `chunk-cd35f0521003-00006-of-00017`

### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk 6/17)

**Purpose**
- This chunk is auto-generated golden output for `catanh` libm tests.
- It encodes expected results for complex inputs near branch/singularity boundaries (`Re(z)≈±1`, tiny `Im(z)`), across rounding modes and floating formats.

**Important structures/symbols in this chunk**
- Record format is consistently:
  - `= catanh <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : <flags>`
- Rounding modes seen: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats seen: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status flags seen: mostly `inexact-ok`; some tiny-input cases also include `underflow` and `errno-erange-ok`.
- Group markers like `catanh <x> <y>` separate input families.

**Dependencies**
- Consumed by glibc/libm test harness logic that parses this textual expectation format.
- Semantics depend on per-target floating ABI (notably `long double` variants: `intel96`, `m68k96`, `ibm128`).

**Integration role**
- Acts as architecture-aware oracle data for regression testing `catanh`.
- Verifies not just value closeness but exact rounding-direction behavior and floating exception/errno behavior.

**Risks / fragility**
- Extremely sensitive to implementation or toolchain changes in transcendental kernels and rounding paths.
- Platform-specific `long double` formats can diverge subtly; this file must stay synchronized with target expectations.
- Flag behavior (`underflow`, `errno`) is policy-sensitive and easy to regress.

**Study notes from this chunk**
- Focus is heavily on edge neighborhoods:
  - `±1`, `0x1.000002p0`, `0x0.ffffff...p0`, and very small components (`2^-57`, `2^-64`, `2^-73`, `2^-124`, `2^-126`).
- Strong sign/conjugation symmetry is visible across paired positive/negative cases.
- Imaginary outputs around `±π/2` (hex near `0xc.90fdaa...p-4`) confirm expected branch behavior near `Re(z)=±1`.
- Real part magnitude spikes near the singular boundary, as expected for `atanh`-type logarithmic behavior.

### Chunk 7: `chunk-cd35f0521003-00007-of-00017`

### Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk `00007/00017`)

- **Purpose**
  - Generated conformance/output baseline for `catanh` in glibc `libm` tests.
  - Records expected results for many edge-case complex inputs, across floating formats and rounding modes.

- **Important symbols / structure in this chunk**
  - Test record pattern:  
    `= catanh <rounding-mode> <fp-format> <input-re> <input-im> : <output-re> <output-im> : <status-flags>`
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations repeatedly seen: `inexact-ok`, `underflow`, `errno-erange-ok`.

- **What this chunk is testing specifically**
  - Heavy focus on singular/branch-boundary neighborhoods:
    - Real part near `±1` with extremely small imaginary perturbations (`2^-512`, `2^-1020`, `2^-536`, etc.).
    - Tiny real part with imaginary near `±1`.
    - Inputs just above/below `±1` (`0x1.0000000000001p0`, `0x1.000002p+0`) to verify branch cut behavior.
  - Verifies sign-of-zero propagation (`0x0p+0` vs `-0x0p+0`) and quadrant/sign consistency in outputs.
  - Confirms expected imaginary constants around `π/4` and `π/2` boundaries depending on region.

- **Dependencies / configuration implied**
  - Depends on glibc libm test harness with floating-point environment control (`fesetround`-style behavior).
  - Depends on per-architecture long-double representations (`intel96`, `m68k96`, `ibm128`) and their ABI-specific rounding behavior.
  - Uses errno/exception policy checks (`ERANGE`-compatible underflow cases).

- **Integration role**
  - Acts as a golden-output artifact consumed by automated libm regression tests.
  - Protects cross-platform numerical stability and rounding-correctness for `catanh` implementations.

- **Risks / review points**
  - Architecture-specific expected outputs are brittle; toolchain/ABI drift can cause noisy diffs.
  - Generated-data file is very large and repetitive, making manual review hard and accidental edits risky.
  - Underflow/errno expectations differ by format (notably `ibm128` cases), so portability failures can be subtle.

- **Study notes**
  - Treat this as **data**, not algorithm source.
  - For debugging failures, compare:
    1. same input across rounding modes, then
    2. same mode across formats, then
    3. exception/errno tags.
  - Branch-cut transitions around `Re(z)=±1` are the highest-value region in this chunk for root-causing regressions.

### Chunk 8: `chunk-cd35f0521003-00008-of-00017`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk-cd35f0521003-00008-of-00017)

**Purpose**
- This chunk is an auto-generated expected-results table for `catanh` (complex inverse hyperbolic tangent) tests in glibc `libm`.
- It encodes exact hex-float outputs plus expected floating-point status behavior for many edge-case inputs.

**Important symbols / configuration seen**
- Function tag: `catanh` (with one leading `atanh ...` line likely due to chunk boundary context).
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Result/flag fields include: `inexact-ok`, `underflow-ok`, `underflow`, `errno-erange-ok`.
- Inputs are hex-floats, heavily focused on branch-boundary and subnormal regions (`0x8p-152`, `0x4p-1024`, `0x1p-1022`, values near `±1`, near `±0` including signed zero).

**Dependencies**
- Depends on glibc math test harness parsing this text format and comparing runtime `catanh` outputs/flags per rounding mode and FP type.
- Depends on platform-specific long-double behavior (`intel96` vs `m68k96` vs `ibm128`/`binary128`) and libc `errno`/exception signaling conventions.

**Integration role**
- Acts as a cross-architecture oracle for regression testing `catanh` correctness, especially last-bit rounding and exception semantics.
- Verifies both numerical value and side effects (inexact/underflow/errno), not just approximate equality.

**Risks / fragility**
- Extremely sensitive to 1-ULP differences; small libm or compiler/backend changes can trigger large diff noise.
- Architecture-specific expectations (`ibm128` often carrying `underflow errno-erange-ok`) can fail if runtime environment/ABI differs.
- Signed-zero behavior (`0x0p+0` vs `-0x0p+0`) is explicitly tested and easy to regress.
- Chunk begins/ends mid-stream; standalone parsing of this chunk alone is unsafe without full-file context.

**Study notes**
- Repeated imaginary constants (`0xc.90fdaa...`, `0x1.921fb544...`) indicate branch-cut angle checks (pi-fraction-related constants) around `|imag|≈1` and near-real-axis limits.
- Test patterns are symmetric across sign flips of real/imag parts, useful for validating odd/even/conjugation properties and branch selection consistency.
- Good focal areas for bug triage: near `±1` inputs, denormals, and mode-specific rounding deltas between `tonearest` and directed modes.

### Chunk 9: `chunk-cd35f0521003-00009-of-00017`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-catanh` (`chunk-cd35f0521003-00009-of-00017`)

**Purpose**
- This chunk is auto-generated expected-output data for `catanh` libm tests, not implementation code.
- It encodes reference results for complex inputs across many FP formats and rounding modes, including expected status behavior.

**Important symbols / configuration encoded**
- Function under test: `catanh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Per-case flags: `inexact-ok`, `underflow`, `underflow-ok`, `errno-erange-ok`.
- Case structure appears as:
  - Header input line like `catanh <re> <im>`
  - Result lines `= catanh <round> <type> <in_re> <in_im> : <out_re> <out_im> : <flags>`

**What this chunk is testing (observed focus)**
- Inputs near branch/singularity boundaries: around `±1`, `±1.000...`, and tiny components (`0x8p-152`, `0x4p-1024`, `0x1p-1022`).
- Signed-zero behavior (`0x0p+0` vs `-0x0p+0`) and sign propagation.
- Subnormal/underflow handling in tiny real/imaginary parts.
- Imaginary outputs near `π/2` (`0x1.921fb...`) consistent with `catanh` branch-cut behavior.

**Dependencies / integration role**
- Consumed by glibc’s libm test harness as oracle/golden data.
- Depends on harness support for per-format execution, directed rounding, and exception/errno checks.
- Acts as regression baseline to validate numerical reproducibility across architectures and FP ABIs.

**Risks / maintenance concerns**
- Highly sensitive to FP environment and ABI details; easy to get architecture-specific false failures.
- Large generated datasets are hard to review manually.
- Chunk is partial (ends mid-record), so full-case grouping/context must be validated in adjacent chunks.

**Study notes**
- Track symmetry patterns (sign flips, conjugate-like behavior) to sanity-check new failures quickly.
- Prioritize failures where flags differ (`underflow`/`errno`) even if mantissa drift is tiny.

### Chunk 10: `chunk-cd35f0521003-00010-of-00017`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk 10/17)

### Purpose
This chunk is generated reference output for `catanh` (complex inverse hyperbolic tangent) in glibc libm testing. It enumerates expected results across many inputs, precisions, and rounding modes.

### Important symbols / configuration in this chunk
- Record pattern:  
  - Case header like `catanh <real> <imag>`  
  - Followed by lines like `= catanh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status flags seen: `inexact-ok`, `underflow`, `underflow-ok`, `errno-erange-ok`.
- Numerically sensitive regions covered heavily here:
  - Inputs near branch points (`±1`, values just above/below 1 such as `0x1.000002p+0`, `0x1.000...0008p+0`).
  - Tiny/subnormal real or imaginary parts (`0x8p-152`, `0x4p-1024`, signed zeros).
  - Sign combinations of zero/nonzero imaginary parts, checking branch-cut side behavior.

### Dependencies
- Depends on IEEE-754 behavior plus platform long-double format specifics.
- Depends on floating-point environment/rounding mode control during tests.
- Depends on errno/underflow policy differences by type/platform (notably several `ibm128` lines include `errno-erange-ok` where others don’t).

### Integration role
- Acts as oracle data for libm regression/accuracy tests.
- Verifies that glibc’s `catanh` implementation preserves:
  - Correct principal-branch imaginary values,
  - Correct sign of zero in outputs,
  - Correct last-bit rounding per mode/format,
  - Expected exception/errno behavior for tiny results.

### Risks
- Very brittle to tiny algorithmic or toolchain changes (1-ulp differences can flip expected hex literals).
- Cross-architecture behavior divergence is explicit; adding/changing formats can require large synchronized regen.
- Generated-file size and repetitiveness make manual review/error spotting difficult.
- Partial view risk: this chunk is mid-stream, so full case grouping/metadata likely exists outside this excerpt.

### Study notes
- `0x1.921fb54442d18...p+0` values align with ~`π/2` behavior for `|Re(z)| > 1`-like cases; `0xc.90fdaa...p-4` aligns with ~`π/4` cases (e.g., around `z ≈ i`).
- Many paired lines differ only by LSB between rounding modes; that is expected and is the main signal this dataset captures.
- Signed-zero handling is prominent (`0x0p+0` vs `-0x0p+0`) and should be preserved during any parser/transformation work.

### Chunk 11: `chunk-cd35f0521003-00011-of-00017`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk `cd35f0521003-00011-of-00017`)

- **Purpose**
  - Auto-generated expected-output dataset for glibc `libm` testing of complex inverse hyperbolic tangent (`catanh`).
  - Captures reference results across floating formats and IEEE-754 rounding modes, including expected FP exceptions/errno behavior.

- **Important symbols/configuration visible in this chunk**
  - Test record form is consistently:  
    `= catanh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status-flags>`
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers include `inexact-ok`, `underflow-ok`, `underflow`, and `errno-erange-ok`.
  - Case headers like `catanh <x> <y>` group large blocks of per-mode/per-format expectations.

- **Numerical focus of this chunk**
  - Heavy stress near branch/singularity neighborhoods:
    - Imaginary part near `±1` (`0x1p+0`, `0x1.000002p+0`, `0x1.0000000000001p+0`, etc.).
    - Very small real/imag parts (`0x8p-152`, `0x4p-1024`, signed zero variants `±0x0p+0`).
  - Explicit signed-zero propagation checks (`0x0p+0` vs `-0x0p+0`) in both inputs and outputs.
  - Precision-specific last-bit differences are intentionally encoded (notably `intel96`/`m68k96` vs `binary128`/`ibm128`).

- **Dependencies and integration role**
  - Depends on glibc math test harness and target floating ABI configuration.
  - Used as golden reference output in regression/ULP-exception validation for `catanh` behavior across architectures.
  - Integrates with fenv/rounding-mode-aware test execution and errno checks.

- **Risks / maintenance concerns**
  - Highly platform-sensitive: long double format and `ibm128` behavior can cause large diffs.
  - Fragile around underflow/errno policies; toolchain or runtime changes can flip `errno-erange-ok` expectations.
  - Very large, repetitive auto-generated text is difficult to review manually; chunk begins/ends mid-stream, so local context can be misleading.

- **Study notes**
  - Treat this as a **reference artifact**, not hand-edited logic.
  - For debugging failures, first compare by tuple: function + rounding mode + format + exact hex input.
  - Pay special attention to sign of zero and exception flags; many cases differ only by one ULP or signed-zero convention.

### Chunk 12: `chunk-cd35f0521003-00012-of-00017`

### `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk `cd35f0521003-00012-of-00017`)

- **Purpose**
  - This chunk is a generated expected-results table for complex `catanh` tests in glibc `libm`, not implementation code.
  - It records per-case outputs across FP formats and rounding modes, including expected exception/errno behavior.

- **Observed structure / important symbols**
  - Repeated record form:  
    ``= catanh <rounding> <fp-format> <real-in> <imag-in> : <real-out> <imag-out> : <status-tags>``
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP families: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers seen: `inexact-ok`, `underflow`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.

- **What this chunk focuses on**
  - Dense edge cases around:
    - tiny/subnormal real parts (`0x8p-152`, `0x4p-1024`, `0x4p-1076`, `0x1p-8192`, `0x9.8p-8224`),
    - imaginary parts near `±1`,
    - signed-zero combinations (`0x0p+0`, `-0x0p+0`),
    - branch-point neighborhoods at real `±1` with tiny imaginary perturbations.
  - Imaginary outputs repeatedly cluster near hex values for `±pi/4` (e.g. `0xc.90fdaa...p-4`), consistent with expected branch behavior.

- **Dependencies / coupling**
  - Depends on:
    - active IEEE-754 rounding mode behavior,
    - target-specific long-double format semantics,
    - libm exception and errno conventions,
    - test harness parsing this exact textual format.
  - Cross-architecture expectations are explicit; `ibm128` has known tolerated divergences (`xfail`).

- **Integration role**
  - Acts as an oracle file used by automated libm conformance/regression tests.
  - Helps detect numeric, rounding, and exception regressions per architecture/ABI variant.

- **Risks / maintenance concerns**
  - Very high brittleness to tiny backend changes (compiler, libgcc, long-double handling).
  - `xfail:ibm128-libgcc` indicates known unresolved discrepancies that can mask regressions if overused.
  - Large repetitive text increases review difficulty and can hide accidental generation or merge mistakes.
  - Chunk is partial (starts/ends mid-stream), so local interpretation should avoid assumptions about global case coverage order.

- **Study notes**
  - Good reference for how glibc validates:
    - signed-zero propagation in complex functions,
    - underflow+errno expectations for subnormal outputs,
    - per-rounding-mode last-bit differences,
    - behavior near `catanh` branch points (`z ≈ ±1 ± i*epsilon`).

### Chunk 13: `chunk-cd35f0521003-00013-of-00017`

## `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk `00013/00017`)

### Purpose
This chunk is generated expected-output data for `catanh` libm tests, not implementation code. It encodes per-platform/per-rounding reference results for complex inverse hyperbolic tangent near numerically sensitive regions.

### Important symbols/configuration seen in chunk
- Function under test: `catanh`
- Floating formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- Line schema (observed):  
  `= catanh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status flags>`
- Status/metadata flags:
  - `inexact-ok`
  - `underflow` / `underflow-ok`
  - `errno-erange-ok`
  - expected failures like `xfail:ibm128-libgcc`

### Dependencies
- Depends on glibc/libm auto-test generation pipeline and test harness parser for this text format.
- Implicit dependence on IEEE-754 behavior, signed zero handling, rounding-mode control (`fenv`), and libc `errno` conventions.

### Integration role
- Acts as an oracle dataset used by libm regression tests to validate `catanh` outputs and exception behavior across ABIs/FP formats.
- Captures architecture-specific expected differences (especially `ibm128` and 96-bit extended formats), so CI can distinguish true regressions from accepted target quirks.

### Risks / fragility
- High sensitivity to formatting and token order; parser breakage is easy.
- `xfail:ibm128-libgcc` entries can mask real regressions if not periodically reviewed.
- Dense edge-case coverage around `±1`, tiny subnormals, and signed zeros means small runtime/library changes may produce broad diffs.
- Mixed `underflow` vs `underflow-ok` semantics across targets may be misinterpreted if harness rules are inconsistent.

### Study notes
- This chunk heavily exercises branch-cut-adjacent inputs (`real ≈ ±1`) and ultra-small imaginary/real parts (`p-1076`, `p-16384` scales).
- Imaginary outputs frequently align with encoded π/4- or π/2-related constants (hex forms like `0xc.90fdaa...p-4`, `0x1.921fb...p+0`), matching expected complex-analytic behavior near singularities/cuts.
- Signed-zero propagation (`0x0p+0` vs `-0x0p+0`) is explicitly verified across rounding modes.
- For future analysis, treat this file as generated truth data and correlate with generator inputs rather than hand-editing output rows.

### Chunk 14: `chunk-cd35f0521003-00014-of-00017`

### `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk `chunk-cd35f0521003-00014-of-00017`)

**Purpose**
- This chunk is machine-generated expected-output data for `catanh` (complex inverse hyperbolic tangent) tests in glibc `libm`.
- It encodes per-case reference results across rounding modes and floating-point formats, plus expected FP exception/errno behavior.

**Important symbols / structure**
- Record pattern is mostly:
  - `= catanh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status-flags>`
- Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers include:
  - `inexact-ok`, `underflow`, `underflow-ok`, `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failures on that backend).
- Many cases stress signed zero (`0x0p+0` vs `-0x0p+0`), subnormals (`0x4p-1076`, `0x8p-152`, `0x4p-16384`), and values near branch/singularity boundaries (`±1`, `±0x1.000002p+0`, `±0xf.fffffp-4`, etc.).

**Dependencies**
- Depends on glibc libm test harness/parser understanding this exact textual schema.
- Numerics depend on target FP ABI/format and active rounding mode support.
- Some expectations explicitly depend on toolchain/runtime behavior (`ibm128-libgcc` xfails).

**Integration role**
- Serves as golden/reference output for regression validation of `catanh` across architectures.
- Helps catch bit-level result drift and exception/errno regressions after libm, compiler, or platform changes.

**Risks / maintenance concerns**
- Very high brittleness: tiny last-bit changes can fail tests.
- Platform-specific divergence is intentional in places; careless normalization can hide real regressions or create false failures.
- `xfail` entries can become stale (fixed bugs still marked expected-fail, or new failures untracked).
- Signed-zero and underflow/errno semantics are easy to break unintentionally.

**Study notes**
- This chunk heavily exercises symmetry/sign behavior and near-boundary behavior for imaginary parts around `±1`.
- Repeated `...90fdaa...` imaginary outputs reflect stable constants under mode-dependent rounding (hex-float representation).
- For analysis tooling, parse fields structurally rather than line-diffing raw text; classify by `(rounding, format, input bucket)` to spot meaningful deltas quickly.

### Chunk 15: `chunk-cd35f0521003-00015-of-00017`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk `cd35f0521003-00015-of-00017`)

- **Purpose**
  - This chunk is expected-output data for `catanh` libm tests, not implementation code.
  - It records per-case reference results and floating-point exception expectations across types and rounding modes.

- **Important symbols / configuration visible here**
  - Function under test: `catanh`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations: `inexact-ok`, `underflow`, `underflow-ok`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
  - Data shape per line: input complex pair (hex FP) -> expected complex output (hex FP) + expected flags.

- **Dependencies**
  - Depends on IEEE-754 semantics, per-rounding behavior, signed-zero handling, subnormal handling, and errno/fenv behavior.
  - Architecture/libgcc coupling is explicit via `xfail:ibm128-libgcc` lines.
  - Depends on test harness parsing this exact textual format.

- **Integration role**
  - Acts as oracle data for glibc’s autogenerated libm validation pipeline.
  - Ensures `catanh` behavior is stable across precisions/ABIs and across directed rounding modes.
  - Encodes known platform-specific expected failures without failing the whole suite.

- **Notable patterns in this chunk**
  - Heavy coverage near sensitive regions:
    - real part near `±1` (e.g., `0x1...p+0`, `-0x1...p+0`)
    - tiny imaginary parts (`0x0`, `±0x8p-152`, `±0x4p-1076`, `±0x4p-16384`)
    - signed zero (`±0x0p+0`) and underflow boundaries.
  - Consistent sign/rounding deltas across modes indicate branch-cut and quadrant correctness checks for complex `atanh`.
  - Repeated `ibm128` `xfail` cases show known divergence in some underflow/rounding+errno combinations.

- **Risks**
  - Extremely sensitive golden data: tiny hex-digit changes can be real regressions or toolchain drift.
  - Porting/regenerating across platforms may introduce false diffs due to long-double format differences.
  - Misinterpreting `xfail` as pass/fail regression can hide genuine new issues or trigger noise.

- **Study notes**
  - Read each block as: one logical input case followed by expected outputs for all type+rounding combinations.
  - Prioritize understanding:
    - when output rounds to signed zero vs tiny subnormal,
    - when `underflow` and `errno-erange-ok` are required,
    - where `ibm128-libgcc` exceptions are deliberately tolerated.
  - For debugging failures, first match by `(format, rounding mode, flag set)` before comparing mantissa ulps.

### Chunk 16: `chunk-cd35f0521003-00016-of-00017`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-catanh`

### Purpose
This chunk is generated reference output for `catanh` (complex inverse hyperbolic tangent) in glibc’s libm test corpus.  
It enumerates expected results for many edge/near-edge inputs across rounding modes and FP formats.

### Important symbols / configuration visible in chunk
- Record pattern:  
  `= catanh <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : <status...>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags include:
  - `inexact-ok`
  - `underflow` / `underflow-ok`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failures on that backend/toolchain combo)

### Numerical/behavioral themes in this chunk
- Heavy focus on branch-cut and singular-neighborhood inputs:
  - real parts near `±1` (`0x1p+0`, `0x1.000...p+0`, negative variants)
  - tiny imaginary perturbations (`0x8p-152`, `0x4p-1076`, `0x4p-16384`, signed zeros)
- Signed-zero behavior is explicitly exercised (`0x0p+0` vs `-0x0p+0`) and propagated in outputs.
- Very small imaginary inputs trigger underflow/errno expectations depending on type/mode/backend.
- Output imaginary parts cluster around `±π/2`-like hex constants (`0xc.90fdaa...p-4`), matching expected analytic behavior near branch boundaries.

### Dependencies / integration role
- Depends on libm test harness parsing this exact text format and comparing hex-floating outputs plus exception/errno annotations.
- Integrates with architecture/toolchain-specific math validation (notably long double variants and `ibm128` libgcc behavior).
- Acts as oracle data, not executable logic.

### Risks / maintenance concerns
- Extremely brittle to tiny last-bit changes: any algorithm/compiler/FENV drift can cause mass diffs.
- `xfail:ibm128-libgcc` entries can mask real regressions if baseline expectations are stale.
- Mixed `underflow` vs `underflow-ok` semantics suggest platform-sensitive behavior; easy to misinterpret in triage.
- Chunk ends mid-record, so this view is incomplete and unsuitable alone for regeneration/verification decisions.

### Study notes
- For investigation, prioritize case families:
  1. `real≈±1` with tiny imaginary perturbations
  2. signed-zero input variants
  3. `ibm128` `xfail` lines
- Compare by tuple `(rounding, format)` first; then inspect status tags before raw mantissa deltas.

### Chunk 17: `chunk-cd35f0521003-00017-of-00017`

### `sources/base-system/glibc/math/auto-libm-test-out-catanh` (chunk `00017/00017`)

- **Purpose**: This is an auto-generated expected-results dataset for `catanh` (complex inverse hyperbolic tangent) in glibc libm tests. This tail chunk is dominated by edge-case vectors and expected outputs/flags.
- **Important symbols/format**:
  - Case header lines like `catanh <real> <imag>` define one input.
  - Result lines start with `= catanh <rounding> <fp-format> ... : <out-real> <out-imag> : <status-flags>`.
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations include `inexact-ok`, `underflow(-ok)`, `errno-erange-ok`, and expected failures like `xfail:ibm128-libgcc`.
- **What this chunk emphasizes**:
  - Extremely small/subnormal arguments (`p-1076`, `p-16384`) and signed-zero behavior (`0x0p+0`, `-0x0p+0`).
  - Near-branch/singularity neighborhoods around values close to `±1` in real/imag components.
  - Imaginary outputs repeatedly near `0xc.90fdaa...p-4` (the π/2-scale constant), consistent with `catanh` branch behavior.
  - Cross-ABI precision differences are explicit (80-bit `intel96`/`m68k96`, `binary128`, `ibm128`).
- **Dependencies/integration role**:
  - Depends on glibc/libm test harness parsing this exact textual schema and evaluating per-rounding/per-type results plus floating-point exception/`errno` expectations.
  - Serves as a reference oracle for regression testing `catanh` implementations across architectures/toolchains.
- **Risks**:
  - High brittleness: tiny formatting/ULP changes can fail tests even when numerically acceptable under a different policy.
  - `ibm128` has known toolchain-specific expected failures (`xfail:ibm128-libgcc`), so portability interpretation must respect target/compiler combination.
  - Signed-zero and underflow/errno expectations are easy to regress in compiler/libm refactors.
- **Study notes**:
  - Treat this as data, not algorithmic source.
  - When debugging failures, first match on tuple: input, rounding mode, FP format, then inspect flag mismatches before numeric ULP mismatches.
  - For this file, understanding branch-cut constants and subnormal handling in complex transcendental math is key to interpreting deltas.
