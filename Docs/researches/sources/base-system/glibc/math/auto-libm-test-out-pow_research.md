# Research: sources/base-system/glibc/math/auto-libm-test-out-pow

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-pow`
Chunk count: 17

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00001-of-00017_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00002-of-00017_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00003-of-00017_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00004-of-00017_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00005-of-00017_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00006-of-00017_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00007-of-00017_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00008-of-00017_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00009-of-00017_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00010-of-00017_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00011-of-00017_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00012-of-00017_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00013-of-00017_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00014-of-00017_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00015-of-00017_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00016-of-00017_research.md` |
| 17 | 4194304-4433384 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pow/chunk-c7d9c49f87ec-00017-of-00017_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c7d9c49f87ec-00001-of-00017`

### `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `00001/00017`)

**Purpose**
- This is a generated expected-results dataset for `libm` `pow` conformance testing, not implementation code.
- It records canonical outcomes for many `(base, exponent)` pairs across floating-point formats and rounding modes.

**Important symbols/configuration in this chunk**
- Test case header pattern: `pow <x> <y>`.
- Result line pattern: `= pow <rounding> <format> <x> <y> : <expected> : <status flags>`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/expectation tags seen: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`, `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc`.

**Dependencies**
- Depends on glibc math test harness conventions and IEEE-754 behavior models.
- Architecture/toolchain-sensitive behavior is encoded, especially for `ibm128` and `libgcc` (`xfail` markers).
- Implicitly tied to `pow` exception/errno handling (`ERANGE`) and rounding-mode control.

**Integration role**
- Serves as an oracle file for regression and cross-architecture validation of `pow`.
- Encodes special-case policy (signed zero behavior, overflow/underflow boundaries, huge exponents, subnormals, fractional exponents).
- Helps distinguish acceptable platform deviations from true regressions via explicit `xfail` annotations.

**Risks / maintenance concerns**
- Very large generated text: hard to review manually; easy to miss semantic changes in diffs.
- `xfail` entries can mask real regressions if toolchain or platform behavior changes.
- Precision-boundary cases (e.g., around `2^52`, `2^64`, `max`, `min_subnorm`) are brittle and highly format-dependent.
- This chunk is truncated mid-record, so final-case completeness cannot be assessed from this slice alone.

**Study notes**
- Treat as data grammar first, not prose; parse by `(case header + matrix rows)`.
- Focus on edge-rule clusters present here:
  - `pow(±0, ±0)` and identity cases (`x^0`, `1^y`).
  - Signed-zero output parity with large integer exponents.
  - Overflow-to-`+inf` vs finite max under directed rounding.
  - Underflow-to-zero vs minimal subnormal under `upward`.
- Cross-check `xfail-rounding:ibm128-libgcc` blocks separately from generic correctness; they represent known platform exceptions, not universal behavior.

### Chunk 2: `chunk-c7d9c49f87ec-00002-of-00017`

### `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `00002-of-00017`)

**Purpose**
- This chunk is golden/output data for `pow` conformance tests in glibc’s libm test pipeline.
- It records expected results across rounding modes, floating formats, and edge-case inputs (especially huge-magnitude exponents).

**Important symbols / configuration tokens**
- Operation and mode tags: `pow`, `downward`, `tonearest`, `towardzero`, `upward`.
- FP format tags: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Verdict/exception tags: `inexact-ok`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`.
- Known expected failures: `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc`.

**What this chunk is testing**
- Sign/parity behavior for negative bases, especially `pow(-1.0, huge_exponent)` and `pow(-2.0, huge_exponent)`.
- Boundary behavior near representability limits (values around `2^52`, `2^64`, `2^104`, `2^112`, `max`).
- Directed-rounding effects at underflow/overflow boundaries, including smallest subnormal outputs in upward/downward modes.

**Dependencies / coupling**
- Coupled to libm `pow` implementation behavior, IEEE-754 rounding semantics, errno/exception policy, and target-specific long-double formats/toolchains.
- Explicitly coupled to `ibm128` + `libgcc` quirks via `xfail` annotations.

**Integration role**
- Acts as a baseline artifact consumed by automated test comparison; regressions are detected as diffs against these expected lines.
- Encodes cross-architecture expectations in a single normalized text format.

**Risks**
- `xfail` entries can hide newly introduced regressions if not periodically revalidated.
- Extremely dense numeric fixtures are hard to review manually; maintenance errors are easy.
- Architecture/toolchain drift (especially extended precision and `ibm128`) can create noisy failures or stale expectations.

**Study notes**
- The chunk is mostly structured triplets: input case header, then per-format/per-rounding expected lines.
- Repeated patterns show deterministic parity/sign rules for negative bases and integer-like exponents.
- This is a partial view (chunk ends mid-record), so full scenario grouping/context requires adjacent chunks.

### Chunk 3: `chunk-c7d9c49f87ec-00003-of-00017`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-pow` (bytes 524288–786432)

**Purpose**
- This chunk is expected-output data for glibc `pow` libm tests, not implementation code.
- It records reference outcomes for `pow` under many floating-point formats, rounding modes, and boundary-value inputs (especially overflow/underflow edges).

**Important symbols / configuration visible in the chunk**
- Line pattern: `= pow <rounding> <format> <base> <exp> : <result> : <flags>`.
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags include: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`.
- Known expected failures are annotated with `xfail:ibm128-libgcc`.

**Observed test focus in this chunk**
- Large-magnitude exponentiation with negative base (for example `pow -2.0 ...`) near representable maxima.
- Sign-sensitive behavior for odd/even or non-integer exponents of negative bases (negative infinity vs positive infinity, negative zero vs zero).
- Directed-rounding boundary behavior at overflow/underflow cutoffs.
- `pow -max ...` cases stressing reciprocal-like decay (`negative exponents`) and growth (`positive exponents`), with explicit signed-zero/subnormal expectations.

**Dependencies / coupling inferred from content**
- Coupled to glibc libm test harness and platform FP environment (rounding mode control, exception/errno reporting).
- Depends on target long-double ABI variants (`intel96`, `m68k96`, `ibm128`) and compiler/runtime behavior (`libgcc`) for IBM 128-bit paths.
- Assumes IEEE-style special values and signed zero handling in result comparison.

**Integration role**
- Acts as a golden-output oracle for regression testing `pow`.
- Enables architecture- and mode-specific validation, including tolerated divergences (`xfail`) where backend/runtime is known to differ.
- Guards correctness of edge semantics: overflow/underflow direction, errno behavior, and sign of infinities/zeros.

**Risks**
- High brittleness: tiny numeric or formatting differences can fail comparisons.
- `xfail:ibm128-libgcc` entries can mask real regressions if not periodically revalidated.
- Cross-platform portability risk: results tightly depend on FP mode, ABI, and runtime details.
- Large auto-generated files are hard to review manually; accidental churn is easy.

**Study notes**
- Read each case as: operation context + expected numeric result + exception/errno policy.
- Grouping is scenario-driven (`pow -2.0 ...`, `pow -max -2`, `pow -max 3`, etc.), useful for mapping to mathematical behavior classes.
- This is a partial chunk; final interpretation should be combined with adjacent chunks for full scenario continuity.

### Chunk 4: `chunk-c7d9c49f87ec-00004-of-00017`

## `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `00004/00017`)

### Purpose
This chunk is expected-output data for glibc `pow` libm conformance tests, focused on extreme-magnitude inputs where results underflow or overflow. It encodes per-rounding-mode, per-float-format expected values plus exception/`errno` behavior.

### Important symbols / configuration visible in this chunk
- Record shape:
  `= pow <rounding> <format> <base> <exp> : <expected> : <status-flags>`
- Rounding modes:
  `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs:
  `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers:
  `inexact-ok`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`.
- Platform expectation overrides:
  frequent `xfail:ibm128-libgcc`.
- Group headers organize boundary campaigns, e.g.:
  `pow -max -...`, `pow -max -max`, `pow -max 0xffffff`, `pow -max 0x1.fffffffffffffp+52`, `...+53`, `...+64`, `...+105`.

### Dependencies
- glibc/libm `pow` implementation behavior.
- IEEE-754 rounding-mode control (`fenv`) and exception semantics.
- C library `errno` policy (`ERANGE`) for underflow/overflow.
- Target long-double/quad variants and libgcc behavior (notably IBM128 paths).

### Integration role
This file acts as a golden baseline consumed by the auto-libm test harness. Test runners compare runtime `pow` outputs/flags against these lines across architectures and rounding modes to detect regressions in numeric edge handling.

### Risks / maintenance concerns
- High architecture sensitivity: many format-specific expected minima/maxima.
- Known technical debt: persistent `xfail:ibm128-libgcc` expectations can mask real regressions.
- Boundary fragility around large exponents and near-integer exponent cutovers (parity/sign behavior) may fail with subtle implementation changes.
- Large, repetitive generated output is hard to review manually; accidental edits are difficult to spot.

### Study notes
- Underflow pattern is consistent: directed rounding often yields `0x0p+0` except `upward`, which returns smallest positive subnormal for the format.
- Overflow pattern for negative bases reveals parity-sensitive sign (`plus_infty` vs `minus_infty`) and directed finite saturation for non-nearest modes.
- This chunk heavily exercises exponent-threshold regions around precision boundaries (`~2^52`, `2^53`, `2^64`, very large `+104/+105` style exponents), suggesting it targets integer-representability/parity corner cases in exponent handling.

### Chunk 5: `chunk-c7d9c49f87ec-00005-of-00017`

## `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `00005/00017`)

### Purpose
This chunk is generated **expected-output data** for glibc `pow` tests, focused on extreme-magnitude cases and overflow behavior across rounding modes and floating formats.

### Important symbols / configuration seen
- Record shape is consistent:
  - `= pow <rounding> <format> <base> <exp> : <expected> : <status flags>`
- Rounding modes exercised: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats exercised: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/exception expectations:
  - `inexact-ok`
  - `overflow`
  - `errno-erange` / `errno-erange-ok`
- Platform expectation overrides:
  - `xfail:ibm128-libgcc` appears repeatedly for IBM long-double/libgcc combinations.
- Scenario separators include lines like:
  - `pow -max ...`
  - concrete stress inputs such as `pow -0x1p65 2`, `pow -0x1p513 5`, `pow -0x1p-65 -3`.

### Dependencies and assumptions
- Depends on glibc/libm test harness parsing this exact textual format.
- Depends on IEEE-754 rounding-mode control (`fenv`) and errno/exception handling behavior.
- Depends on per-format max finite values and infinities being represented exactly in hex-float literals.

### Integration role
- Acts as an oracle/baseline for automated math regression tests.
- Encodes cross-ABI consistency expectations for `pow` edge cases (overflow saturation vs infinity, sign on odd exponents, rounding-direction effects).
- Captures known toolchain-specific deviations (`xfail`) to keep CI signal usable.

### Risks / fragility
- Very high-volume generated data is hard to review manually; small semantic regressions can hide in noise.
- `xfail:ibm128-libgcc` can mask new regressions if not periodically revalidated.
- Rounding-sensitive expected values (especially near overflow boundaries) are brittle to backend/compiler/libgcc changes.
- Mixed use of `overflow errno-erange` vs `overflow errno-erange-ok` suggests nuanced expectations that are easy to misinterpret when updating tests.

### Study notes
- This chunk is dominated by:
  - negative bases with large positive integer exponents (parity-driven sign),
  - very small negative bases with negative exponents (reciprocal blow-up),
  - threshold sweeps around exponent families (`...+104`, `...+112`, etc.).
- Pattern to remember:
  - `tonearest/upward` often expects `±infty` on overflow,
  - `downward/towardzero` often expect largest finite magnitude with `overflow` flagged.
- Useful follow-up for understanding generation logic: compare against the corresponding `auto-libm-test-in`/generator files and pow-specific template inputs in glibc math tests.

### Chunk 6: `chunk-c7d9c49f87ec-00006-of-00017`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk-c7d9c49f87ec-00006-of-00017)

### Purpose
This chunk is generated expected-output data for `pow` conformance testing in glibc `libm`, focused on extreme-magnitude cases (overflow/underflow boundaries, huge exponents, tiny/huge negative bases, and sign behavior).

### Important symbols / structure
- Case header form: `pow <base> <exp>`
- Result row form:  
  `= pow <rounding> <format> <base> <exp> : <result> : <status-flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Frequent status markers:
  - `inexact-ok`
  - `overflow` / `underflow`
  - `errno-erange` and `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failures)

### Dependencies
- Depends on platform FP format/ABI behavior (including extended formats).
- Depends on rounding-mode and exception semantics (`fenv`-visible behavior).
- Depends on `errno` behavior for range errors.
- IBM long-double path shows dependency/variance tied to `libgcc` (`xfail:ibm128-libgcc`).

### Integration role
- Acts as oracle data for automated math regression tests, not implementation code.
- Validates cross-format consistency and acceptable per-rounding deviations at representational limits.
- Encodes expected infinities, finite saturation, signed zero, and signed overflow outcomes.

### Risks / watchpoints
- High brittleness: tiny numeric/rounding changes can create large diffs.
- `xfail` blocks may mask real regressions if they expand without review.
- Easy to misread `errno-erange-ok` vs `errno-erange` as equivalent; they encode stricter vs tolerated outcomes.
- Repeated near-duplicate cases (different literal forms of same boundary) can hide meaningful outliers.

### Study notes
- Strong pattern: negative base with odd/even integer exponent preserves/flips sign as expected, including at overflow.
- Rounding-mode impact is most visible at overflow/underflow edges (finite max vs `plus_infty`/`minus_infty`).
- Underflow tests explicitly check signed zero directionality.
- Many cases target exponent-range cliff points (`~2^52`, `~2^64`, `~2^104`, `~2^112`, `max`) to verify boundary transitions.

### Chunk 7: `chunk-c7d9c49f87ec-00007-of-00017`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `c7d9c49f87ec-00007-of-00017`)

### Purpose
This chunk is generated reference output for `pow` conformance/stress testing in glibc libm. It encodes expected results for extreme-value cases, especially underflow/overflow boundaries with negative bases and large-magnitude exponents.

### Important symbols/configuration in this chunk
- Test record pattern:  
  `= pow <rounding> <format> <x> <y> : <expected> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/expectation tags:
  - `inexact-ok`
  - `underflow` / `overflow`
  - `errno-erange` and `errno-erange-ok`
  - `xfail:ibm128-libgcc` for known failing IBM long-double/libgcc paths.
- Value notation is hex-float and includes signed zeros/infinities (`-0x0p+0`, `plus_infty`, `minus_infty`) and smallest subnormals (e.g., `0x4p-1076`, `0x4p-16496`).

### Dependencies and integration role
- Depends on glibc’s libm test harness/parser conventions for this output format.
- Architecture/compiler dependency is explicit via format-specific expectations and `xfail` annotations (notably `ibm128-libgcc`).
- Acts as a golden-output oracle for regression checking of `pow` behavior across FP environments and rounding modes.

### Risks / maintenance concerns
- High brittleness: tiny FP environment changes (rounding, long-double ABI, libgcc behavior) can flip expected lines.
- `xfail` entries can hide real regressions if not periodically revalidated.
- Signed-zero and directed-rounding expectations are subtle; incorrect harness handling can produce false failures.
- This is a partial chunk (starts/ends mid-stream), so local interpretation must avoid assuming full-case completeness.

### Study notes
- Clear pattern: directed rounding controls whether extreme underflow/overflow returns finite boundary values vs infinities/zero.
- Negative base with integer-like exponent parity drives sign of overflow/underflow outputs (`plus_infty` vs `minus_infty`, `-0x0p+0` vs `0x0p+0`).
- Repeated boundary sweeps (`-min`, near max exponents, near representational limits) suggest this file is machine-generated to exhaust corner cases rather than hand-curated.

### Chunk 8: `chunk-c7d9c49f87ec-00008-of-00017`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk-c7d9c49f87ec-00008-of-00017)

- **Purpose**: This is expected-output data for glibc `pow` libm tests, not implementation code. The chunk focuses on extreme-range behavior (overflow/underflow, signed zero, infinities) across floating formats and rounding modes.
- **Observed structure/symbols**:
  - Repeated record form: `= pow <rounding> <format> <x> <y> : <result> : <flags>`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
  - Formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
  - Status tags: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`
  - Known expected failures: `xfail:ibm128-libgcc`
  - Scenario separators like `pow -min -max`, `pow -min 0xffffff`, etc., indicating grouped boundary cases.
- **Key behaviors encoded in this chunk**:
  - Overflow cases where result toggles between max-finite and `plus_infty`/`minus_infty` based on rounding mode and sign.
  - Underflow cases where result becomes signed zero or minimal subnormal depending on rounding direction.
  - Negative-base exponent sensitivity (sign of result flips in specific near-integer exponent boundaries).
- **Dependencies/integration role**:
  - Depends on glibc math test harness parsing this textual oracle.
  - Encodes architecture/compiler-specific expectations; `ibm128` behavior is partly delegated to libgcc and explicitly marked with `xfail`.
  - Used as a regression baseline to validate `pow` correctness and IEEE-754/`errno` behavior across targets.
- **Risks**:
  - Very high brittleness: small numeric or formatting changes can trigger widespread diffs.
  - `xfail` entries can mask real regressions if libgcc/glibc behavior changes.
  - Cross-arch rounding semantics are easy to misinterpret when triaging failures.
  - Chunk is partial and ends mid-record, so conclusions must not assume section completeness.
- **Study notes**:
  - Treat this file as a generated oracle; investigate generator/test inputs before manual edits.
  - When debugging failures, first compare by `(format, rounding mode, exception flags)` rather than raw mantissa text.
  - Prioritize mismatches in non-`xfail` lines; evaluate `errno-erange` vs `errno-erange-ok` carefully since rounding-path differences are expected.

### Chunk 9: `chunk-c7d9c49f87ec-00009-of-00017`

### CHUNK `chunk-c7d9c49f87ec-00009-of-00017` — `sources/base-system/glibc/math/auto-libm-test-out-pow`

**Purpose**
- This chunk is expected-output data for glibc `pow` tests, not implementation code.
- It captures edge-case behavior for extreme underflow scenarios, mainly tiny negative bases with very large exponents.

**Important symbols / configuration patterns**
- Per-line structure: `= pow <rounding> <format> <x> <y> : <result> : <flags>`.
- Rounding modes repeatedly covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Expected status tags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange` / `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failures on that platform/toolchain combo).
- Scenario headers like `pow -min ...` and `pow -min max` indicate boundary sweeps around exponent/magnitude limits.

**Dependencies and assumptions**
- Depends on architecture-specific FP behavior, rounding mode control, and `errno` semantics.
- Depends on toolchain/runtime details for `ibm128` (explicit `xfail` markers indicate known divergence).
- Implies integration with glibc libm test harness and auto-generated oracle files.

**Integration role**
- Acts as a regression oracle: test runner compares live `pow` results/flags against these exact expectations.
- Validates cross-format consistency and intentional differences (e.g., directed rounding producing smallest subnormal vs signed zero).

**Risks / fragility**
- Highly sensitive to any change in `pow` implementation, underflow handling, signed-zero behavior, or errno policy.
- Platform/compiler/libgcc differences can create noisy failures; `xfail` entries must stay aligned with real known issues.
- Because this is generated data, manual edits are error-prone and can desync from generator logic.

**Study notes**
- The dominant pattern here is underflow-to-zero with directed-rounding exceptions yielding minimal subnormal magnitudes.
- Negative base + huge exponent cases probe sign-of-zero/sign-of-subnormal correctness near underflow.
- Good follow-up is to inspect the generator/spec files that produce this output and how `xfail` conditions are declared, rather than treating this file as hand-maintained logic.

### Chunk 10: `chunk-c7d9c49f87ec-00010-of-00017`

## `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `c7d9c49f87ec-00010-of-00017`)

- **Purpose:** This chunk is generated expected-output data for glibc `pow` tests, not implementation code. It records per-case results across rounding modes and floating formats.
- **Observed structure/symbols:** Repeated records follow `= pow <rounding> <format> <x> <y> : <result> : <status>`. Case headers like `pow 0x0.ffffffp0 100` introduce input pairs. Status tags include `inexact-ok`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`, and `xfail:ibm128-libgcc`.
- **Configuration surface encoded here:**  
  `rounding`: `downward`, `tonearest`, `towardzero`, `upward`  
  `formats`: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`  
  This chunk heavily exercises huge-magnitude exponents (including hex exponents) and values near 1 and below 1 to trigger boundary behavior.
- **Dependencies implied:** Depends on libm `pow`, floating-point environment/rounding control, target-specific long-double/quad formats, and libgcc-backed IBM128 paths (explicitly marked by `xfail` cases).
- **Integration role:** Acts as a regression oracle in glibc math testing. CI/test harnesses compare runtime output against lines like these to validate numeric result, exception behavior, and errno semantics per architecture/format.
- **Risks/maintenance concerns:** Very high-volume, architecture-specific golden output is brittle; tiny numeric drift or backend changes can cause wide diffs. `xfail:ibm128-libgcc` indicates known unresolved platform issues that can hide regressions if over-broadened.
- **Study notes:** This segment emphasizes `pow` behavior near singular boundaries:  
  base `< 1` with huge positive exponent -> underflow/0 or tiny subnormals (rounding-dependent),  
  base `< 1` with huge negative exponent -> overflow/`plus_infty` or max finite,  
  base `== 1` (or effectively rounded to 1) -> stable `0x1p+0` with `inexact-ok`.  
  Chunk ends mid-record (`inexact-o`), confirming this is a partial slice.

### Chunk 11: `chunk-c7d9c49f87ec-00011-of-00017`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk-c7d9c49f87ec-00011-of-00017)

### Purpose
This chunk is generated test-output data for `pow`, capturing expected results across floating-point formats, rounding modes, and edge-case operands (near 1, huge positive/negative exponents).

### Important symbols/configuration seen
- Record pattern:  
  `= pow <rounding> <format> <base> <exp> : <expected> : <flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/exception tags:
  - `inexact-ok`
  - `underflow errno-erange` / `errno-erange-ok`
  - `overflow errno-erange` / `errno-erange-ok`
  - `plus_infty`
  - `xfail:ibm128-libgcc` (expected failures on IBM128/libgcc path)

### Dependencies and integration role
- Depends on libm `pow` behavior, IEEE-754 rounding/exception semantics, and architecture-specific long-double formats.
- Acts as an oracle/baseline for glibc math test harness comparisons; failures indicate behavioral drift in `pow`, exception signaling, or platform ABI/toolchain differences.

### Risks in this area
- High sensitivity to platform/toolchain differences (`ibm128` xfails are frequent here).
- `errno`/underflow/overflow expectations are subtle and rounding-mode dependent; easy source of regressions.
- Very dense generated output can hide meaningful deltas in review unless diff tooling is precise.

### Study notes
- This chunk heavily stresses:
  - `x` very close to `1` and `1±ulp`,
  - very large-magnitude exponents,
  - sign-flipped exponents (overflow vs underflow symmetry).
- Useful invariant checks:
  - `pow(1, y) -> 1` across all modes/formats.
  - For `x<1`: large positive `y` tends to underflow; large negative `y` tends to overflow.
  - Upward rounding often yields smallest subnormal (`0x4p-...`/`0x8p-...`) where other modes produce `0`.

### Chunk 12: `chunk-c7d9c49f87ec-00012-of-00017`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk-c7d9c49f87ec-00012-of-00017)

### Purpose
This chunk is auto-generated `pow` conformance output from glibc’s libm test pipeline. It records expected/observed results across floating-point formats, rounding modes, and exceptional conditions for extreme inputs (especially values near `-1`, `1`, and very large-magnitude exponents).

### Important symbols / configuration in this chunk
- Per-case header form: `pow <x> <y>`
- Per-result form:  
  `= pow <roundmode> <format> <x> <y> : <result> : <status-tags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- Formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status tags seen heavily:
  - `inexact-ok`
  - `underflow`, `overflow`
  - `errno-erange`, `errno-erange-ok`
  - `plus_infty`
  - `xfail:ibm128-libgcc` (known expected failures on that toolchain path)

### Dependencies and environment assumptions
- Depends on IEEE-754 behavior plus active rounding-mode control.
- Depends on arch-specific long double formats (`intel96`, `m68k96`, `ibm128`, `binary128`).
- Depends on libm + libgcc interactions (explicitly visible via `xfail:ibm128-libgcc`).
- Depends on errno/exception policy used by glibc test harness for range errors.

### Integration role
- Serves as a golden-output artifact for regression testing of `pow`.
- Encodes expected cross-platform differences rather than enforcing one uniform value.
- Used by test comparison tooling to detect behavioral drift while allowing tagged expected failures.

### Risks / fragility areas
- `xfail` entries can hide real regressions if not periodically revalidated.
- Boundary behavior (subnormal minima, overflow edge, sign/rounding transitions) is highly sensitive to tiny algorithm or toolchain changes.
- Cross-format discrepancies (especially `ibm128` vs `binary128`) increase maintenance complexity.
- Heavy reliance on `errno-erange` expectations may break under different math-error handling modes.

### Study notes
- Strong recurring pattern: underflow cases return `0` for most rounding modes but smallest subnormal for `upward`.
- Overflow pattern: `downward`/`towardzero` often clamp to max finite while `tonearest`/`upward` produce `plus_infty`.
- Cases around `-1` with huge exponents are used to stress integer-exponent detection and sign/parity logic.
- This chunk is data-only (no implementation), so algorithm intent must be inferred from repeated behavioral signatures.

### Chunk 13: `chunk-c7d9c49f87ec-00013-of-00017`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk-c7d9c49f87ec-00013-of-00017)

- **Purpose:** This chunk is autogenerated expected-result data for glibc `pow` libm tests, not implementation code. It records per-case outputs and status checks across FP formats and rounding modes.
- **Important symbols/tokens:** `pow`, rounding modes (`downward`, `tonearest`, `towardzero`, `upward`), formats (`binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`), result markers (`plus_infty`, finite hex floats), status markers (`inexact-ok`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`, `xfail:ibm128-libgcc`).
- **What this chunk focuses on:** Extreme exponent scenarios around negative bases near `-1` and slightly offset from `-1`, showing:
  - large-magnitude outputs/overflows for one exponent sign,
  - reciprocal tiny outputs/underflows for opposite exponent sign,
  - exact `1` behavior for `-1` with integer-like exponents,
  - rounding-mode-dependent last-bit differences.
- **Configuration/compatibility signals:** Repeated `xfail:ibm128-libgcc` indicates known platform/toolchain-specific expected failures (not regressions) for IBM long double paths.
- **Dependencies:** Tied to glibc libm test harness behavior, floating-point environment control (rounding mode), target ABI FP formats, and libgcc behavior for some `ibm128` cases.
- **Integration role:** Serves as a golden-output baseline consumed by automated libm validation; test runners compare actual runtime results/flags to these lines.
- **Risks:**  
  - Baseline brittleness across architectures/toolchains/FPU modes.  
  - `xfail` entries can mask real regressions if not periodically revalidated.  
  - Rounding/errno expectations are sensitive to subtle runtime or compiler changes.  
  - Large autogenerated files are hard to review manually; accidental churn is easy.
- **Study notes:**  
  - Read each record as: operation + rounding + format + inputs + expected result + expected exception/errno behavior.  
  - Pay attention to paired cases (same operands across rounding modes/formats) to spot 1-ULP and exception-handling differences quickly.  
  - This chunk is evidence data; root-cause analysis must go to pow implementation and test generator logic elsewhere.

### Chunk 14: `chunk-c7d9c49f87ec-00014-of-00017`

### `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `00014/00017`)

- **Purpose**: This chunk is expected-output data for `pow`, not implementation code. It records per-platform/per-rounding expected results and floating-point exception behavior.
- **Observed schema/symbols**:
  - Case headers like `pow <x> <y>` define an input pair.
  - Result lines follow `= pow <rounding> <format> <x> <y> : <expected> : <flags>`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`, `xfail:ibm128-libgcc`.
- **Key configuration/behavior captured in this chunk**:
  - Overflow/underflow boundary behavior is heavily stressed (results toggling between max finite and `plus_infty`, or `0` and min-subnormal, depending on rounding mode).
  - Many cross-format checks around bases near `-1`, `1+epsilon`, very large magnitudes (`10^493x`, `1e27^182`), and tiny/subnormal exponents (`min_subnorm`, `-min_subnorm`).
  - Rounding-sensitive one-ULP differences are explicitly encoded (especially `upward` vs others).
- **Dependencies and integration role**:
  - Depends on libm `pow` behavior, IEEE-754 rounding modes, type-specific limits/subnormals, and errno/exception conventions.
  - `xfail:ibm128-libgcc` tags integrate known expected failures for that ABI/toolchain path, preventing those from failing the full test run.
- **Risks / maintenance concerns**:
  - Very high sensitivity to toolchain/ABI/runtime FP behavior; small backend changes can create large expected-output diffs.
  - `xfail` entries can mask regressions if not periodically revalidated.
  - Large autogenerated text is hard to review manually; parser/tooling robustness matters.
- **Study notes**:
  - This chunk is primarily about **conformance surfaces**, not algorithm internals.
  - A practical reading strategy is to group by test family (`pow <x> <y>`), then compare rounding-mode deltas and errno/overflow/underflow expectations across formats.
  - Chunk ends mid-record, so conclusions should be treated as partial until adjacent chunks are read.

### Chunk 15: `chunk-c7d9c49f87ec-00015-of-00017`

## `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `00015/00017`)

- **Purpose**
  - Generated `pow` conformance output used as a golden-reference dataset for `libm` testing, focused on extreme precision/rounding/underflow behavior.

- **Important symbols/configuration visible in this chunk**
  - Operation signature pattern: `= pow <rounding-mode> <fp-format> <x> <y> : <expected> : <flags>`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers: `inexact-ok`, `underflow`, `errno-erange`, `errno-erange-ok`, `xfail:ibm128-libgcc`.

- **What this chunk is testing**
  - Near-1 sensitivity with tiny exponents (`min_subnorm`, `-min_subnorm`) for bases around `0.99` and `1.01`, showing one-ULP direction changes by rounding mode.
  - Massive-magnitude/near-limit cases (e.g., very large bases with tiny negative exponents) where results straddle exactly `1.0` vs predecessor.
  - Underflow boundary sweeps for `pow(2, negative fractional exponents)` around binary64 (`-1022.x`) and extended/quad (`-16382.x`) limits.
  - Symmetry checks with reciprocal base cases such as `pow(0.5, positive exponent)` mirroring `pow(2, negative exponent)`.

- **Dependencies and integration role**
  - Depends on glibc math test generation + runtime test harness that compares actual `pow` outputs/flags/`errno` to this file.
  - Depends on architecture/type-specific long double implementations (`intel96`, `m68k96`, `ibm128`) and rounding-mode control in floating-point environment.
  - `xfail:ibm128-libgcc` entries indicate known toolchain/runtime deviations integrated into expected-results policy.

- **Risks / maintenance concerns**
  - Highly platform-sensitive: rounding, underflow signaling, and `errno` behavior can differ across ABI/toolchain revisions.
  - `xfail` expectations can stale out (fixed upstream but still marked expected-fail, or regressions masked).
  - File is generated and huge; manual edits are error-prone and can desynchronize from generator logic.

- **Study notes**
  - Key reading strategy: treat this as a machine oracle, not algorithm source.
  - Most informative regions are transition zones: values just above/below 1, and exponent thresholds where zero/subnormal/normal boundaries flip.
  - Cross-format comparisons here are useful for diagnosing long-double backend differences and underflow-flag policy mismatches.

### Chunk 16: `chunk-c7d9c49f87ec-00016-of-00017`

### `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `chunk-c7d9c49f87ec-00016-of-00017`)

**Purpose**
- This chunk is generated reference output for `pow` libm tests, focused on extreme underflow/subnormal regions and rounding-sensitive cases.
- It records expected results and expected FP/errno behavior, not implementation code.

**Important symbols/configuration in the data**
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers: `inexact-ok`, `underflow`, `errno-erange`, `errno-erange-ok`, `xfail:ibm128-libgcc`.
- Test-case headers like `pow 0.5 1022.125`, `pow 0x1.00001p1 -16383`, etc., followed by per-format expected hex-float outputs.

**What this chunk is testing**
- Boundary behavior near exponent limits (`-972`, `-1024`, `-16384`) and transitions to zero/subnormal outputs.
- Directed-rounding differences (e.g., upward yielding minimal nonzero `0x8p-152` for float, `0x4p-1076` for double when others round to zero).
- Sign behavior for negative bases with large integer exponents (negative tiny outputs in odd-power scenarios).
- Cross-format precision deltas in least significant hex digits.

**Dependencies and integration role**
- Depends on glibc’s auto-libm-test generation pipeline and `pow` behavior under IEEE-754 + libc errno conventions.
- Consumed by test harnesses as golden expected output for architecture/format-aware regression checks.

**Risks / fragility**
- Highly platform/toolchain sensitive; tiny last-digit differences can cause false failures.
- `ibm128` lines with `xfail:ibm128-libgcc` show known expected mismatches that must stay synchronized with toolchain reality.
- Chunk is partial and starts/ends mid-stream, so no full-case completeness/pass summary can be inferred from this slice alone.

**Study notes**
- Read this as a conformance matrix: same mathematical input, multiple rounding modes and formats, with explicit exception/errno expectations.
- The repeated near-threshold cases are intentional to catch off-by-one ULP and underflow-flag handling bugs in `pow`.

### Chunk 17: `chunk-c7d9c49f87ec-00017-of-00017`

## `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `00017/00017`)

### Purpose
This chunk is a generated **expected-results oracle** for glibc `pow` tests, not implementation code.  
It records reference outcomes for many `pow(base, exp)` cases across FP formats and rounding modes, including expected exception/errno behavior.

### Important symbols / configuration surfaced here
- Operation marker: `pow <base> <exp>` followed by per-target result lines.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP targets: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Outcome annotations:
  - accuracy/flags: `inexact-ok`
  - range events: `underflow`, `overflow`
  - errno expectations: `errno-erange`, `errno-erange-ok`
  - known expected failure tags: e.g. `xfail:ibm128-libgcc`.
- Value encodings include finite hex-floats and infinities (`plus_infty`, `minus_infty`).

### Dependencies inferred from the data format
- glibc libm test harness that can:
  - drive `pow` under all rounding modes,
  - compare per-format expected hex-float outputs,
  - validate floating exceptions and `errno`.
- Platform/compiler FP behavior (notably `ibm128` + `libgcc`) is explicitly accounted for.

### Integration role
- Acts as a regression contract for libm `pow` correctness and conformance.
- Covers cross-architecture/ABI floating semantics, especially differences in extended/quad formats.
- This tail chunk emphasizes edge behavior near:
  - `1 ± ulp` bases with integer exponents,
  - huge magnitudes near overflow/underflow boundaries,
  - negative base with odd integer exponent sign handling.

### Risks / fragility
- High brittleness to tiny rounding changes: one-ulp shifts will fail many lines.
- Environment sensitivity: architecture-specific long-double/quad behavior and libgcc interactions can diverge (`xfail` evidence).
- Exception/errno policy mismatches are as important as numeric mismatches.
- Large generated files are hard to review manually; accidental regeneration diffs can be noisy.

### Study notes
- Read each result line as:  
  `= pow <rounding> <format> <base> <exp> : <expected> : <status flags>`
- Distinguish `errno-erange` vs `errno-erange-ok`: the latter permits implementation variation already encoded by test policy.
- Focus triage on grouped case families in this chunk:
  - near-1 exponentiation ladders (`... 1..7`, `... -1..-7`),
  - overflow/underflow stress vectors,
  - signed overflow for negative odd exponents.
