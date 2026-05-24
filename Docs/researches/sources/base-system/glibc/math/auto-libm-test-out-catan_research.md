# Research: sources/base-system/glibc/math/auto-libm-test-out-catan

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-catan`
Chunk count: 17

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00001-of-00017_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00002-of-00017_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00003-of-00017_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00004-of-00017_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00005-of-00017_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00006-of-00017_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00007-of-00017_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00008-of-00017_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00009-of-00017_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00010-of-00017_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00011-of-00017_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00012-of-00017_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00013-of-00017_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00014-of-00017_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00015-of-00017_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00016-of-00017_research.md` |
| 17 | 4194304-4406620 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-catan/chunk-d423868250f5-00017-of-00017_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d423868250f5-00001-of-00017`

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-catan`

- **Purpose**
  - This is auto-generated libm test data for complex arctangent `catan`, listing expected outputs and status flags for many input pairs.
  - The chunk focuses on edge and asymptotic behavior: signed zeros, `±1`, very large magnitudes (`2^50`, `2^500`, `2^5000`, `2^8191`), and mixed finite/huge real-imag parts.

- **Important symbols / configuration encoded in lines**
  - Test case header format: `catan <real> <imag>`.
  - Result line format: `= catan <rounding> <fp-format> <in_re> <in_im> : <out_re> <out_im> : <flags>`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations: `inexact-ok`, `underflow`, `underflow-ok`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.

- **Dependencies inferred**
  - Glibc/libm complex function behavior (`catan`) and IEEE-754 rounding semantics.
  - Platform-specific long double / quad formats (x86 extended, m68k extended, IEEE quad, IBM128).
  - Test harness that compares computed outputs and exception/errno behavior against this oracle-like data.

- **Integration role**
  - Acts as reference output for regression/conformance checks in glibc math tests.
  - Validates both numeric results and floating-point exception/errno behavior across rounding modes and architectures.

- **Behavior patterns visible in this chunk**
  - Correct sign propagation for `±0` in real/imag parts.
  - For very large real input with small imag, real output approaches `±π/2`; imaginary output tends toward tiny values with mode-dependent last-bit differences.
  - Multiple underflow-sensitive cases explicitly track subnormal tails and errno expectations.
  - `ibm128` has known expected-failure annotations in specific underflow edge cases.

- **Risks / caveats**
  - Architecture/toolchain fragility: `xfail:ibm128-libgcc` indicates known non-portable behavior.
  - Extremely high precision literals and mode-specific ulp differences make manual edits error-prone.
  - This is a **partial chunk** (ends mid-line), so full-case completeness and trailing sections are not visible here.

- **Study notes**
  - To understand failures, first map by `(rounding mode, fp format)` then inspect flags (`underflow`/`errno`) before ulp-level numeric mismatches.
  - Treat this as generated test oracle data, not algorithm source; pair with generator/harness files for root-cause analysis.

### Chunk 2: `chunk-d423868250f5-00002-of-00017`

## Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-catan` (chunk `00002/00017`)

### Purpose
This chunk is machine-generated expected-output data for glibc `libm` tests of complex arctangent (`catan`). It encodes numeric and FP-exception expectations across many floating formats and rounding modes.

### Important symbols/configuration observed
- Test target: `catan` with complex inputs `(real, imag)`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Float ABIs/formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags: `inexact-ok`, `underflow`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
- Canonical limiting value appears repeatedly as `0x1.921fb...p+0` (pi/2), matching expected `atan` saturation for huge real parts.

### Dependencies and integration role
- This file is data consumed by glibc’s libm test harness (not implementation code).
- It serves as a cross-platform conformance oracle for:
  - return values per format/rounding mode,
  - signed-zero propagation (`0.0` vs `-0.0`),
  - exception/errno behavior.

### Key behaviors covered in this chunk
- Very large magnitudes (`0x1p+900`, `0x1p+10000`, `0x1.fp+1023`, `0x1.fp+16383`) with combinations of signed zero and opposite signs.
- Real-part saturation to approximately ±pi/2 for large `|Re(z)|`.
- Tiny imaginary outputs near zero with rounding-sensitive LSB differences.
- Frequent underflow/`ERANGE` expectations for tiny imaginary components in some formats.
- Platform/toolchain-specific expected failures for some `ibm128` cases (`xfail:ibm128-libgcc`).

### Risks / review focus
- Fragility from bit-exact expectations across architectures and compiler/libgcc variants.
- `xfail` entries can mask regressions if not periodically reevaluated.
- Signed-zero and underflow behavior is subtle; small harness/runtime changes may flip expected hex ulps or errno paths.
- Chunk starts/ends mid-stream, so conclusions should be merged with adjacent chunks before global judgments.

### Study notes
- Row structure is effectively:
  - `= catan <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Good anchor patterns for future parsing:
  - `xfail:ibm128-libgcc`
  - `underflow errno-erange-ok`
  - `0x1.921fb...p+0` (pi/2 limit behavior)
- For implementation debugging, correlate these cases with asymptotic formulas for large complex arguments and with per-format subnormal/underflow thresholds.

### Chunk 3: `chunk-d423868250f5-00003-of-00017`

## Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-catan` (chunk `d423868250f5-00003-of-00017`)

### Purpose
This chunk is generated expected-output data for `catan` (complex arctangent) libm tests. It encodes high-precision reference results and floating-point exception expectations across many formats, rounding modes, and edge-case inputs.

### Important Symbols / Configuration Seen
- Test subject token: `catan`.
- Per-case header lines like: `catan <real-in> <imag-in>` define an input pair.
- Result lines start with `= catan ...` and include:
  - Rounding mode: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP format/backend: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Output pair (likely real/imag components) in hex-float.
  - Expected status flags: `inexact-ok`, `underflow`, `errno-erange-ok`.
  - Known expected failures: `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc`.
- Inputs heavily stress extremes:
  - Signed zeros (`0x0p+0`, `-0x0p+0`).
  - Very large magnitudes (`0xf.ffffffffffff8p+1020`, `0xf.8p+16380`).
  - Tiny perturbations around ±1 (`0x1p-13`, `0x1p-27`, `0x1p-54`, `0x1p-57`).

### Dependencies
- Depends on glibc/libm test harness semantics for:
  - Rounding-mode control.
  - Multi-format evaluation (including long-double variants and quad formats).
  - Exception/`errno` validation.
- Depends on backend-specific behavior (`ibm128-libgcc` is explicitly called out by xfail markers).

### Integration Role
This file is an oracle dataset for regression testing. The harness compares runtime `catan` outputs against these entries per mode/format and validates exception behavior, enabling cross-architecture math correctness checks.

### Risks / Observations
- Very large generated table; easy to miss real regressions if xfail scope grows.
- `ibm128-libgcc` has extensive xfails here, especially around rounding/underflow boundaries.
- Edge values around underflow and signed zero are highly sensitive; small backend/toolchain changes can shift least-significant bits and flags.
- Some lines include repeated xfail tokens (e.g., duplicated `xfail:ibm128-libgcc`), which may complicate naive parsers.

### Study Notes
- Read each row as: **function + rounding + format + input pair -> output pair + flags**.
- Focus first on clusters:
  - Saturation region (real part near ±π/2 with tiny imaginary part).
  - Near-1 branch behavior (small imaginary perturbations).
  - Underflow/errno coupling.
- For debugging, compare `tonearest` vs directed modes first; differences are usually 1-ulp directionality and reveal rounding-boundary handling.

### Chunk 4: `chunk-d423868250f5-00004-of-00017`

## `sources/base-system/glibc/math/auto-libm-test-out-catan` (chunk `chunk-d423868250f5-00004-of-00017`)

- **Purpose**
  - This chunk is machine-generated expected-output data for `catan` (complex arctangent) libm tests.
  - It records reference results for many input pairs under multiple floating-point formats and rounding modes.

- **Important symbols / configuration in this chunk**
  - Operation key: `catan`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP format targets: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations: mostly `inexact-ok` (inexact exception expected/accepted).
  - Test style: lines like `catan <re> <im>` followed by per-mode/per-format expected outputs (two result components, consistent with complex return value encoding).

- **Dependencies and coupling**
  - Coupled to glibc’s libm complex-`atan` implementation behavior and IEEE-754 rounding semantics.
  - Coupled to architecture/ABI-specific long-double formats (`intel96`, `m68k96`, `ibm128`).
  - Coupled to the auto-libm test parser/runner that consumes this textual format.

- **Integration role**
  - Serves as a golden-results corpus for regression testing.
  - Verifies cross-format consistency and correct last-bit behavior around sensitive inputs (values near ±1, near representational boundaries, tiny imaginary parts such as `0x1p-27`, `0x1p-33`, etc.).

- **Risks / fragility**
  - High ULP sensitivity: tiny implementation/toolchain changes can flip last digits and cause failures.
  - Platform variance risk is explicit due to multiple long-double encodings.
  - Large generated files are hard to review manually; accidental edits are difficult to spot.
  - Chunk ends mid-line (`inex...`), so this partial view cannot confirm local record completeness.

- **Study notes**
  - Focus on boundary-pattern blocks: sign permutations (`±re`, `±im`) and near-1 perturbations (`0x1.0000000000001p0`, `0x0.fffffffffffff8p0`).
  - Treat this as generated reference data, not hand-maintained logic.
  - When investigating failures, compare by `(function, mode, format)` first, then inspect whether deviation is only final-bit rounding or larger numerical drift.

### Chunk 5: `chunk-d423868250f5-00005-of-00017`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-catan` (bytes `1048576-1310720`)

### Purpose
This chunk is auto-generated expected-output data for `catan` (complex arctangent) libm tests. It records reference results for many inputs, rounding modes, and floating-point formats.

### Important symbols / configuration in this chunk
- Record format:
  - `= catan <round-mode> <fp-format> <real-in> <imag-in> : <real-out> <imag-out> : inexact-ok`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers seen: `act-ok`, and per-case `inexact-ok`.
- Case separators like `catan <real> <imag>` indicate input anchors for the following result matrix.
- Inputs heavily target edge/near-edge hex values: tiny magnitudes (`0x4p-56`, `0x8p-60`, `0x1p-54`, `0x1p-57`) and values near `±1` (`0x1p+0`, `0x1.000...p+0`, `0xf.ffff...p-4`).

### Dependencies
- Depends on glibc’s libm test generation pipeline and parser conventions.
- Depends on IEEE-754 environment behavior (rounding mode control + inexact flag expectations).
- Depends on architecture-specific long-double encodings (`intel96`, `m68k96`, `ibm128`) and quad formats.

### Integration role
This file acts as a golden-output oracle consumed by libm regression tests. Runtime `catan` results are compared against these per-format/per-rounding expectations to catch numeric regressions and rounding/exception mismatches.

### Risks / maintenance concerns
- Very high-volume numeric data; manual diff review is error-prone.
- Tiny last-bit differences across formats/rounding modes are expected; accidental normalization or formatting changes can create false failures.
- Architecture-specific formats increase portability complexity.
- Regeneration must be consistent with toolchain/FENV setup, or expected values may drift.

### Study notes
- This chunk focuses on sign-symmetry and near-boundary behavior (especially around `±1` with very small perturbations).
- Repeated matrices across sign/rounding/format combinations suggest systematic coverage of conjugation/parity-related identities and rounding-direction sensitivity.
- Nearly all shown cases are `inexact-ok`, so this segment emphasizes correctly rounded inexact results rather than exact/exceptional outputs.

### Chunk 6: `chunk-d423868250f5-00006-of-00017`

### `sources/base-system/glibc/math/auto-libm-test-out-catan` (chunk `d423868250f5-00006-of-00017`)

- **Purpose**
  - Auto-generated expected-results data for `catan` (complex arctangent) libm tests.
  - This chunk is pure oracle/output data, not implementation code.

- **Important symbols / configuration visible in chunk**
  - Operation tag: `catan`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations: `inexact-ok`, plus some `underflow errno-erange-ok`.
  - Record shape is consistent:  
    `= catan <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`.

- **Dependencies**
  - Consumed by glibc libm test harness/generator pipeline (golden-output comparison).
  - Assumes IEEE-754 behavior and per-ABI long-double variants (`intel96`, `m68k96`, `ibm128`, `binary128`).

- **Integration role**
  - Acts as a cross-architecture truth table for `catan` around numerically sensitive points.
  - Verifies rounding-mode correctness, tiny-argument handling, underflow/errno behavior, and sign/branch behavior consistency.

- **What this chunk focuses on**
  - Dense boundary vectors near `±1`, `±0.ffffffp0`, `±1.000002p0`.
  - Very small companion components (`2^-60`, `2^-64`, `2^-73`, `2^-124`, `2^-126`, etc.).
  - Symmetry sweeps across sign combinations of real/imag parts.

- **Risks / maintenance concerns**
  - Very large, repetitive generated data: manual edits are error-prone.
  - Tiny last-bit differences across formats/modes are intentional; accidental normalization would break tests.
  - `underflow errno-erange-ok` expectations can be sensitive to platform/libm configuration.
  - This is a partial chunk; conclusions about full coverage should be limited to shown region.

- **Study notes**
  - Treat as machine-generated golden data; if behavior changes, regenerate rather than hand-edit.
  - For debugging failures, map by tuple: `(input pair, rounding mode, format)` and compare exact hex outputs + flags.
  - The two output numbers are the complex result components (real/imag) serialized in hex-float form.

### Chunk 7: `chunk-d423868250f5-00007-of-00017`

## `sources/base-system/glibc/math/auto-libm-test-out-catan` — chunk `00007/00017`

**Purpose**  
This chunk is a generated numeric oracle for `catan` (complex arctangent) in glibc’s libm test corpus. It records expected outputs and FP-status expectations for many edge inputs, not implementation code.

**Important symbols/configuration in this chunk**  
`= catan <rounding> <fp-format> <in-re> <in-im> : <out-re> <out-im> : <flags>` is the dominant record format.  
Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.  
Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.  
Frequent flags: `inexact-ok`, `underflow`, `errno-erange-ok`.  
Key constants visible in expected outputs: `0xc.90fdaa...p-4` (pi/4-scale), `0x1.921fb544...p+0` (pi/2-scale), plus many tiny/subnormal magnitudes (`2^-152`, `2^-512`, `2^-1020`, `2^-1024`-range).

**Dependencies (observed/inferred from format)**  
Depends on the libm auto-test harness format, per-rounding execution, and target floating-point format backends (including non-IEEE variants like `ibm128`). Also depends on FP exception/errno policy checks.

**Integration role**  
Acts as cross-platform regression truth data for `catan`, especially around signed zero handling, near-branch points (`±1`, `±1.000...001`), and subnormal imaginary/real parts. It ensures consistent behavior across rounding modes and type families.

**Risks / fragility**  
Large generated data is hard to review manually and easy to break with formatting drift.  
Architecture-specific expectations differ (notably more `errno-erange-ok` with `ibm128` subnormal cases), so naive normalization can introduce false failures.  
Signed-zero and directed-rounding cases are highly sensitive; tiny textual value changes can represent real semantic regressions.

**Study notes**  
The chunk is concentrated on neighborhoods around `(re,im) = (±1, tiny)` and `(tiny, ±1/±1.000002)`, where branch behavior and cancellation are delicate.  
Comparing rows across rounding modes is useful to understand ULP-direction effects.  
Comparing `binary128` vs `ibm128` rows highlights format/policy-specific underflow+errno behavior.

### Chunk 8: `chunk-d423868250f5-00008-of-00017`

## `sources/base-system/glibc/math/auto-libm-test-out-catan` (CHUNK `d423868250f5-00008-of-00017`)

- **Purpose (from this chunk):** Generated oracle data for `catan` (complex arctangent) tests in glibc `libm`; this chunk is a dense matrix of expected outputs and exception expectations for edge-domain inputs.
- **Record format observed:**  
  `= catan <rounding> <fp-format> <real-in> <imag-in> : <real-out> <imag-out> : <flags>`  
  plus occasional case headers like `catan <real-in> <imag-in>`.
- **Important symbols/configuration in this chunk:**
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers: `inexact-ok`, `underflow-ok`, `underflow`, `errno-erange-ok`.
  - Inputs emphasize tiny/subnormal values (`0x8p-152`, `0x4p-1024`, `0x1p-1022`), signed zeros (`±0x0p+0`), and near-singular/transition values around `±1`, `±0xffff...p-4`.
- **Dependencies and assumptions:** Depends on IEEE-754 behavior, active rounding mode control, target long-double format family, and errno/FP-exception conventions expected by glibc math tests.
- **Integration role:** Acts as baseline expected-output data consumed by libm test harnesses; validates both numerical results (hex-float exactness/ULP-sensitive) and exception/errno behavior across architectures.
- **Risks surfaced by this chunk:**
  - Highly architecture-format-specific expectations (`intel96` vs `m68k96` vs `ibm128`) can break with toolchain/runtime FP-env drift.
  - Underflow/errno expectations are fragile if FTZ/DAZ, nonstandard math flags, or altered exception handling are present.
  - Tiny last-digit differences across rounding modes indicate high sensitivity; “fast-math”-style builds would likely invalidate these baselines.
- **Study notes:**
  - This chunk mostly covers symmetry/sign behavior and branch-boundary behavior around real part near `±1` with very small imaginary parts.
  - Verify adjacent chunks for complementary domains (NaN/Inf, large magnitudes, pure imaginary extremes) before drawing full-function conclusions.

### Chunk 9: `chunk-d423868250f5-00009-of-00017`

## `sources/base-system/glibc/math/auto-libm-test-out-catan` (chunk `d423868250f5-00009-of-00017`)

- **Purpose**: Generated oracle output for glibc `catan` (complex arctangent) conformance tests. This chunk is dominated by edge-case vectors around `Re(z)≈±1` and tiny/signed `Im(z)` values, plus near-threshold cases like `0x1.000002p+0` and `0xf.fffffp-4`.
- **Important symbols/config**:
  - Test record shape:  
    `= catan <rounding-mode> <fp-format> <real-in> <imag-in> : <real-out> <imag-out> : <status-flags>`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations: `inexact-ok`, frequent `underflow errno-erange-ok` for tiny imaginary components.
  - Scenario headers like `catan <re> <im>` group batches of mode/format checks.
- **Dependencies**:
  - Consumed by glibc libm test harness (auto-generated expectation files).
  - Relies on architecture-specific floating formats (`intel96`, `m68k96`, `ibm128`) and fenv/errno behavior.
  - Implicit dependency on generation pipeline that computes correctly rounded references.
- **Integration role**:
  - Acts as golden data to verify `catan` result values, rounding-mode sensitivity, signed-zero behavior, exception flags, and errno side effects across multiple ABIs/precision models.
- **Risks/fragility**:
  - Very sensitive to last-bit rounding differences; minor backend changes can cause mass diffs.
  - Underflow+`ERANGE` expectations are platform-policy-sensitive and may differ if errno/fenv handling changes.
  - Large repetitive datasets are hard to review manually; regressions can hide in dense output.
  - Chunk is partial (ends mid-record), so full-case boundaries are not visible here.
- **Study notes**:
  - Clear symmetry patterns for sign flips of inputs (expected conjugate/odd-like behavior in outputs).
  - Heavy focus on boundary behavior near branch/conditioning-sensitive regions (`Re(z)` near ±1, tiny `Im(z)`, signed zero).
  - Cross-format comparisons are useful for spotting precision-model divergences (notably `ibm128` underflow/errno markings vs others).

### Chunk 10: `chunk-d423868250f5-00010-of-00017`

## CHUNK `chunk-d423868250f5-00010-of-00017` — `sources/base-system/glibc/math/auto-libm-test-out-catan`

### Purpose
This chunk is a generated expected-results dataset for `catan` (complex arctangent) in glibc libm tests. It encodes per-input, per-rounding-mode, per-float-format oracle outputs and expected FP/errno behavior.

### Important symbols / configuration in this chunk
- Record shape:  
  `= catan <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Behavior flags seen: `inexact-ok`, `underflow`, `underflow-ok`, `errno-erange-ok`.
- Scenario headers like `catan <re> <im>` group many expectation rows for one logical input pair.

### What this specific chunk emphasizes
- Heavy concentration on edge/corner inputs:
  - real part near `0`, `±1`, and slightly offset from `±1`.
  - tiny/subnormal imaginary parts (`±0x8p-152`, `±0x4p-1024`) and signed zero (`±0x0p+0`).
  - symmetric sign combinations (`(+,+)`, `(+,-)`, `(-,+)`, `(-,-)`).
- Precision-dependent last-bit differences across formats and rounding modes.
- Architecture-specific underflow/errno expectations, especially frequent `errno-erange-ok` on `ibm128`.

### Dependencies
- Depends on runtime FP environment semantics (`fenv` rounding direction).
- Depends on target floating-point ABI/format behavior (`intel96`, `m68k96`, `ibm128`, etc.).
- Consumed by glibc math test harness logic that compares numeric outputs plus exception/errno expectations.

### Integration role
This file acts as an oracle input to automated libm regression tests. It validates not only value correctness for `catan`, but also conformance of exception and errno signaling under multiple formats and rounding modes.

### Risks / maintenance concerns
- Extremely sensitive to 1-ULP differences; small algorithm/toolchain changes can cause large diff noise.
- Signed-zero and subnormal behavior is easy to regress and hard to review manually.
- Cross-architecture expectations (notably `ibm128`) can be misread as failures if format-specific rules are not understood.
- Large autogenerated content is not human-friendly; manual edits are high risk.

### Study notes
- Read this as a declarative matrix, not hand-written tests.
- Verify failures by matching all four axes: input tuple, rounding mode, format, and flags.
- For this chunk, prioritize branch-sensitive regions around `Re(z)≈±1` and tiny `Im(z)` where underflow/sign-of-zero handling dominates.

### Chunk 11: `chunk-d423868250f5-00011-of-00017`

### `sources/base-system/glibc/math/auto-libm-test-out-catan` (chunk `d423868250f5-00011-of-00017`)

- **Purpose:** Auto-generated expected-results corpus for glibc `catan` (complex arctangent) tests across FP formats and rounding modes, including exception/errno expectations.
- **Important symbols/configuration:**  
  `catan`, rounding modes (`downward`, `tonearest`, `towardzero`, `upward`), formats (`binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`), status tags (`inexact-ok`, `underflow-ok`, `underflow`, `errno-erange-ok`).
- **Observed coverage in this chunk:** Heavy focus on boundary-sensitive inputs: tiny real/imag parts (`0x8p-152`, `0x4p-1024`, signed zero), values near `±1` and just-off-1 (`0x1.000002p+0`, `0x1.0000000000001p+0`, `0xf.fffffp-4`, etc.), and sign variants for both components.
- **Dependencies:** Consumed by glibc libm test harness and FP environment handling (rounding mode + exceptions + errno). Also depends on target long-double ABI (`intel96`/`m68k96`/`ibm128`) for architecture-specific baselines.
- **Integration role:** Golden-output oracle for regression checks; validates both numeric results and floating-point behavior contract (rounding, underflow, inexact, errno) per type/ABI.
- **Risks / fragility points:**  
  Signed-zero handling (`-0x0p+0`) and branch-cut-adjacent cases can fail with tiny implementation changes; long-double format differences can cause false mismatches if wrong baseline is selected; underflow/`ERANGE` behavior is platform-policy sensitive.
- **Study notes:**  
  Line schema is: `= catan <round> <format> <re_in> <im_in> : <re_out> <im_out> : <flags...>`.  
  This chunk appears to be a partial slice (starts/ends mid-stream), so interpretation should avoid assuming complete case groups or file-level totals.

### Chunk 12: `chunk-d423868250f5-00012-of-00017`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-catan` (bytes 2883584–3145728)

### Purpose
This chunk is generated **expected-output data** for `catan` complex arctangent conformance tests, not implementation code.  
It records per-case expected results across FP formats and rounding modes, including expected floating-point exception behavior.

### Important symbols / configuration patterns
- Line schema appears as:  
  `= catan <rounding> <fp-format> <real-in> <imag-in> : <real-out> <imag-out> : <status-flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP ABI variants covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/expectation tags seen:
  - `inexact-ok`
  - `underflow` / `underflow-ok`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure for specific IBM128+libgcc paths)
- Case headers like `catan 1.0 0x1p-8192` introduce grouped input scenarios.

### Dependencies
- Depends on glibc/libm auto-test harness parsing this textual format.
- Depends on IEEE-754 rounding-mode control and exception semantics (`fenv` behavior).
- Depends on target long-double/quad formats (80-bit, m68k96, IBM128, binary128) and toolchain/libgcc behavior.

### Integration role
- Serves as a regression oracle for `catan` correctness under:
  - sign-sensitive near-zero inputs (`+0/-0`),
  - subnormal/tiny magnitudes (`p-1076`, `p-8192`, `p-8248`),
  - mixed-sign real/imag combinations,
  - architecture-specific precision formats.
- Helps ensure glibc math behavior is stable across platforms/rounding modes, including errno/underflow conventions.

### Risks / maintenance concerns
- Extremely brittle to representation-level changes (last-bit rounding differences across toolchains/CPUs).
- `xfail:ibm128-libgcc` entries can go stale if libgcc or IBM128 handling changes.
- Large generated fixtures are hard to review manually; accidental churn may mask real regressions.
- Behavior here is highly ABI-dependent; failures may be environment-specific rather than algorithmic regressions.

### Study notes
- This chunk strongly emphasizes **boundary behavior** near zero and tiny imaginary parts around ±1 real inputs.
- Signed-zero propagation is explicitly tested (`0x0p+0` vs `-0x0p+0` in outputs).
- Underflow + errno expectations are part of compatibility surface, not just numeric value checks.
- For tooling, a parser should treat this as structured data, not free text, and preserve exact hex-float tokens and flags.

### Chunk 13: `chunk-d423868250f5-00013-of-00017`

## CHUNK `chunk-d423868250f5-00013-of-00017` — `sources/base-system/glibc/math/auto-libm-test-out-catan`

- **Purpose**: This chunk is generated expected-output data for glibc `libm` tests of complex arctangent `catan`, focused on numerically sensitive regions (near `±1`, subnormals, signed zero, and tiny imaginary/real perturbations).
- **Important symbols/config**:
  - Record shape appears as:  
    `= catan <rounding-mode> <fp-format> <in1> <in2> : <out1> <out2> : <status>`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers: `inexact-ok`, `underflow`, `underflow-ok`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
- **Observed numeric themes**:
  - Many outputs cluster around `π/4` (`0xc.90fdaa...p-4`) and `π/2` (`0x1.921fb544...p+0`), matching expected `catan` behavior near branch-sensitive inputs.
  - Large second-component outputs (e.g., around `0x8.5159...p+0`) appear near inputs with imaginary part close to `±1`, consistent with logarithmic growth near `catan` branch points.
  - Strong sign/symmetry coverage: `+0/-0`, `±tiny`, `±1`, and near-neighbor values like `0x1.0000000000000002p0`.
- **Dependencies**:
  - Depends on libm test harness semantics for IEEE-754 rounding/exceptions and errno checks.
  - Depends on target long-double ABI/runtime behavior (`intel96`, `m68k96`, `ibm128`, `binary128`), including known libgcc quirks (`xfail:ibm128-libgcc`).
- **Integration role**:
  - Serves as a platform-aware oracle file used by automated test comparison; validates both returned complex components and FP exception/errno behavior, not just value closeness.
- **Risks / fragility**:
  - Extremely ULP-sensitive; tiny toolchain/FPU differences can flip expected last bits or exception outcomes.
  - Cross-architecture long-double handling is a known instability point (explicit xfails document this).
  - Signed-zero and subnormal handling are easy regression points during refactors.
- **Study notes**:
  - Treat this as **conformance data**, not algorithm source.
  - For debugging failures, first isolate: rounding mode + format + sign-of-zero/subnormal path.
  - Use these cases to verify branch-cut correctness and exception policy around near-singular inputs.

### Chunk 14: `chunk-d423868250f5-00014-of-00017`

## `sources/base-system/glibc/math/auto-libm-test-out-catan` (chunk `d423868250f5-00014-of-00017`)

### Purpose
This chunk is generated expected-output data for glibc `libm` complex arctangent tests (`catan`). It enumerates reference results and status flags across many floating-point formats and rounding modes, mainly for edge/corner regions near:
- tiny/subnormal real or imaginary parts (`0x4p-1076`, `0x4p-16384`, `0x8p-152`)
- values around branch-sensitive points (`±1`, `±0`, values just below `1`, e.g. `0xf.ffffffffffff8p-4`)

### Important symbols / configuration visible in chunk
- Test target: `catan`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Result metadata/status tokens:
- `inexact-ok`
- `underflow`, `underflow-ok`
- `errno-erange-ok`
- `xfail:ibm128-libgcc` (known expected failure path on that ABI/toolchain combo)

### Dependencies
- glibc math test harness/parser that consumes this exact line format.
- Platform-specific floating-point ABIs (`intel96`, `m68k96`, `ibm128`, etc.).
- Runtime/compiler behavior for IEEE-754 rounding mode and exception/errno handling.

### Integration role
This file acts as a canonical oracle for regression testing `catan` behavior in glibc across architectures/ABIs. During test runs, computed outputs are compared to these per-mode/per-format expected values, with `xfail` markers preventing known platform issues from failing CI.

### Risks / maintenance concerns
- Extremely brittle to formatting or manual edits; intended to be generated, not hand-maintained.
- `xfail:ibm128-libgcc` entries can become stale if upstream toolchain behavior changes.
- High sensitivity to rounding/underflow/errno semantics means changes in compiler flags, FENV handling, or backend codegen can produce noisy diffs.
- Large repetitive matrix makes review difficult; real regressions can hide in bulk updates.

### Study notes
- Interpret each record as: function + rounding mode + FP format + `(real, imag)` input -> `(real, imag)` expected output + condition flags.
- Chunk focus is branch/near-singularity behavior and signed-zero symmetry checks (many `±0` mirrored cases).
- Presence of both `-0x0p+0` and `0x0p+0` cases confirms deliberate validation of sign-preserving complex semantics.

### Chunk 15: `chunk-d423868250f5-00015-of-00017`

### CHUNK: `chunk-d423868250f5-00015-of-00017` (`sources/base-system/glibc/math/auto-libm-test-out-catan`)

**Purpose**
- This chunk is machine-generated expected-output data for glibc `libm` testing of complex arctangent (`catan`), not implementation code.
- It encodes reference results across rounding modes and floating formats for regression checking.

**Important symbols / configuration seen**
- Test line schema (observed):  
  `= catan <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : <status flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/expectation tags: `inexact-ok`, `underflow-ok`, `underflow`, `errno-erange-ok`, and expected-failure tags like `xfail:ibm128-libgcc`.
- Non-`=` header-style case markers appear (e.g., `catan 0x1p-16382 ...`) to group related vectors.

**Dependencies (implied by content)**
- glibc/libm test harness that can parse this format.
- Floating-point environment control (`fenv`) for rounding-mode switching.
- Platform/type-specific long-double backends (`intel96`, `m68k96`, `ibm128`, `binary128`) and errno/exception behavior.

**Integration role**
- Serves as oracle data for automated math conformance/regression tests.
- Validates numerics at hard boundaries: tiny/subnormal magnitudes (`0x4p-1076`, `0x4p-16384`), signed zero (`±0x0p+0`), and near-branch points around `±1`.

**Risks / fragility**
- Very platform-sensitive: tiny ULP differences and exception semantics differ by format/toolchain.
- `xfail:ibm128-libgcc` entries can mask real regressions if never revisited.
- Signed-zero and underflow expectations are subtle; changes in compiler/libgcc/fenv behavior may cause widespread diffs without algorithmic bugs.
- As this is a partial chunk, case continuity is cut at both ends (starts/ends mid-stream), so local interpretation must avoid assuming full-case completeness.

**Study notes**
- Strong symmetry patterns across sign flips (`x`, `y`, `±0`) suggest explicit coverage of odd/even/sign-zero behavior.
- Many near-identical vectors differ only by rounding mode and last bits of output, highlighting directed rounding verification.
- Frequent `underflow errno-erange-ok` around tiny imaginary components indicates explicit checks for both value and error signaling.
- The chunk ends mid-record, confirming it is one slice of a much larger generated expectation file.

### Chunk 16: `chunk-d423868250f5-00016-of-00017`

### File: [sources/base-system/glibc/math/auto-libm-test-out-catan](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/math/auto-libm-test-out-catan) (chunk `d423868250f5-00016-of-00017`)

- **Purpose**
  - Auto-generated expected-results dataset for `glibc` `libm` testing of `catan` (complex arctangent), covering many edge/near-edge floating-point cases.

- **Important symbols / configuration seen**
  - Function token: `catan`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations: `inexact-ok`, `underflow`, `underflow-ok`, `errno-erange-ok`, and expected-failure tags like `xfail:ibm128-libgcc`.
  - Record shape is consistent with: `= catan <rounding> <format> <in-re> <in-im> : <out-re> <out-im> : <flags>`.

- **Dependencies**
  - Consumed by glibc’s libm test harness (parser/comparator for expected outputs and FP exception/errno behavior).
  - Depends on runtime support for multiple FP types and rounding modes, and platform/toolchain-specific long-double representations.

- **Integration role**
  - Acts as oracle data for cross-architecture regression checks of `catan`, especially correctness under rounding-mode changes and ABI-specific floating-point behavior.

- **What this chunk focuses on**
  - Dense coverage near branch-sensitive points (`Re≈±1`, tiny `Im` including signed zero and subnormals like `0x4p-1076`, `0x4p-16384`, `0x8p-152`).
  - Symmetry/sign handling cases (`±0`, mirrored positive/negative inputs) and exact rounding-direction deltas in last bits.
  - Underflow/errno expectations for tiny imaginary outputs.

- **Risks / fragility**
  - Highly architecture/toolchain-sensitive expectations; known `ibm128` xfails indicate non-uniform behavior.
  - Easy to introduce false regressions if FP environment, long-double ABI, or exception semantics change.
  - File is large and repetitive; manual edits are error-prone (likely generated, not hand-maintained).

- **Study notes**
  - Treat this as generated conformance data; debug failures by matching: `(rounding mode, format, input pair, flags)` first.
  - For `catan` issues, prioritize cases with `Re` near `±1` and tiny `Im`, since this chunk shows strongest sensitivity there.
  - Chunk is partial (starts/ends mid-stream), so global completeness/order should be validated against adjacent chunks before drawing full-file conclusions.

### Chunk 17: `chunk-d423868250f5-00017-of-00017`

## `sources/base-system/glibc/math/auto-libm-test-out-catan` (chunk `...00017-of-00017`)

- **Purpose**
  - This chunk is generated expected-output data for `catan` (complex arctangent) in glibc/libm tests.
  - It encodes reference results across rounding modes and floating formats, including expected FP exception/errno behavior.

- **Important symbols/configuration in this chunk**
  - Record pattern is effectively:  
    `= catan <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status...>`
  - Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tags include: `inexact-ok`, `underflow`, `underflow-ok`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.

- **Dependencies implied by data**
  - Depends on a test runner/parser that understands this exact line schema and status-tag semantics.
  - Depends on target floating ABI variants (notably 80-bit extended and two 128-bit encodings), since expected hex outputs differ by format.
  - `xfail:ibm128-libgcc` lines indicate known toolchain/runtime-specific behavior dependencies.

- **Integration role**
  - Acts as golden reference input for automated libm regression tests; runner compares runtime `catan` outputs/flags against these lines.
  - This final chunk heavily covers sign/quadrant symmetry, signed-zero behavior, and tiny/subnormal imaginary/real parts (`2^-1076`, `2^-16384` scale), plus representative finite cases like `catan 0.75 1.25` and `catan -2 -3`.

- **Risks / maintenance concerns**
  - Extremely high sensitivity to 1-ULP and mode-specific rounding; small implementation/toolchain changes can trigger many diffs.
  - Architecture-format divergence increases portability complexity; false positives likely if format detection or parser mapping is wrong.
  - `xfail` entries can become stale (either masking fixed bugs or missing new regressions).
  - File is large and repetitive; manual review is error-prone.

- **Study notes**
  - Treat this as machine-generated oracle data, not hand-edited source.
  - When investigating failures, first match by `<rounding, format, input>` tuple, then inspect status tags (especially underflow/errno expectations) before numeric delta analysis.
  - Pay special attention to signed zero and near-underflow cases in this tail chunk; they dominate cross-platform mismatch patterns.
