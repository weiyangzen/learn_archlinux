# Research: sources/base-system/glibc/math/libm-test-compat_fromfpx.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/libm-test-compat_fromfpx.inc`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_fromfpx.inc/chunk-7ef1bd2a5983-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_fromfpx.inc/chunk-7ef1bd2a5983-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_fromfpx.inc/chunk-7ef1bd2a5983-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_fromfpx.inc/chunk-7ef1bd2a5983-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_fromfpx.inc/chunk-7ef1bd2a5983-00005-of-00006_research.md` |
| 6 | 1310720-1406673 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_fromfpx.inc/chunk-7ef1bd2a5983-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7ef1bd2a5983-00001-of-00006`

## Chunk Notes: `sources/base-system/glibc/math/libm-test-compat_fromfpx.inc` (partial view)

### Purpose
This chunk defines compatibility tests for `fromfpx` (pre-C23 behavior) in glibc `libm`, focused on validating legacy symbol behavior and edge-case conversion semantics.

### Important symbols and configuration
- `COMPAT_VER` is derived from `FIRST_VERSION_libm_` + `FUNC_TEST(fromfpx)`.
- `#if TEST_COMPAT (libm, COMPAT_VER, GLIBC_2_43)` gates the whole block to compat-enabled builds.
- `compat_symbol_reference(...)` binds `FUNC_TEST(fromfpx)` calls to the compat symbol `FUNC_TEST(compat_fromfpx)`.
- Core dataset: `static const struct test_fiu_M_data compat_fromfpx_test_data[]`.
- Main test macro: `TEST_fiu_M(fromfpx, input, rounding_mode, width, expected, flags)`.
- Feature gating by precision:
  - `#if MANT_DIG >= 53`
  - `#if MANT_DIG >= 64`

### Dependencies
- `<shlib-compat.h>` and `<first-versions.h>` for symbol-version compatibility machinery.
- `"libm-test-driver.c"` for the test harness/macros.
- Generated content note in file: tests below a point come from `gen-fromfp-tests.py`.

### Integration role
This file acts as a compat-specific test vector source feeding the libm test driver. It ensures older-version `fromfpx` ABI/behavior remains stable, including errno and FP exception signaling.

### Behavioral coverage visible in this chunk
- Very broad table-driven matrix over:
  - Inputs: infinities, qNaN/sNaN, signed zeros, large magnitudes, many exact integer literals and boundary hex constants.
  - Rounding modes: `FP_INT_UPWARD`, `DOWNWARD`, `TOWARDZERO`, `TONEARESTFROMZERO`, `TONEAREST`.
  - Widths: `0`, small widths, `64`, `UINT_MAX`.
- Frequent expected flag patterns:
  - Invalid-domain cases: `INVALID_EXCEPTION | ERRNO_EDOM` (often with `NO_INEXACT_EXCEPTION`).
  - Successful exact conversions: `NO_INEXACT_EXCEPTION | ERRNO_UNCHANGED`.
- Observed policy pattern: many inputs are rejected when width is too small (or zero), accepted once width reaches threshold.

### Risks / review concerns
- Extremely large static table is hard to audit manually; correctness depends heavily on generator consistency.
- Compat guard can hide test coverage if symbol/version conditions do not match build config.
- This chunk is partial; execution wiring (how this array is consumed/asserted) is not visible here.

### Study notes
- Start by understanding `TEST_fiu_M` parameter semantics in `libm-test-driver.c`.
- Verify compat mapping path (`compat_symbol_reference`) before inspecting value-level cases.
- For maintenance, treat generated region as source-of-truth from `gen-fromfp-tests.py`; prefer regenerating over hand-editing.

### Chunk 2: `chunk-7ef1bd2a5983-00002-of-00006`

## CHUNK Notes: [libm-test-compat_fromfpx.inc](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/math/libm-test-compat_fromfpx.inc) (chunk-7ef1bd2a5983-00002-of-00006)

### Purpose
This chunk is a large table-driven test matrix for `fromfpx`, focusing on conversion-to-integer behavior across:
- rounding-direction selectors,
- precision/width-like integer parameter values (`0`, `1`, `2`, `...`, `64`, `UINT_MAX`),
- boundary numeric inputs (near powers of two, signed/unsigned 64-bit edges, subnormals, and many fractional tie/near-tie values).

It asserts both numeric result and side effects (`errno` and FP exceptions).

### Important Symbols / Configuration
- Core macro: `TEST_fiu_M (fromfpx, input, mode, n, expected, flags)`.
- Rounding mode constants used heavily:
  - `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`,
  - `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Expected-status flags:
  - `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`,
  - `INVALID_EXCEPTION`,
  - `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Compile-time gating by floating format precision:
  - `#if MANT_DIG >= 53`, `>= 64`, `>= 106`, `>= 113`.
- Test values include:
  - integer boundaries (`0x7fffffffffffffffLL`, `0x8000000000000000ULL`, `-INT64_MAX-1`, etc.),
  - fractional thresholds around `0.5`, `1.0`, and `.25/.75`,
  - `min_subnorm_value`, `min_value`.

### Dependencies
- Depends on the libm test harness macros/types providing:
  - `TEST_fiu_M`, `IGNORE`,
  - FP-mode constants and exception/errno expectation flags,
  - constants like `min_subnorm_value`, `min_value`, `MANT_DIG`.
- Implicitly depends on C library `fromfpx` behavior and floating-point environment handling (exceptions + `errno` contract).

### Integration Role
This chunk is part of compatibility/regression coverage for `fromfpx` in glibc math tests. It validates that implementation behavior is stable across architectures/FP formats and matches expected legacy semantics, especially at representability and rounding boundaries.

### Risks / Gaps Visible in This Chunk
- Extremely repetitive matrix: high maintenance cost and risk of copy/paste inconsistency.
- Behavior is strongly parameterized by `MANT_DIG`; unsupported precisions rely on skipped branches, so portability confidence is conditional.
- This chunk is partial (starts/ends mid-sequence), so full scenario completeness and setup/teardown context are not visible here.

### Study Notes
- Pattern: small `n` often triggers `INVALID_EXCEPTION|ERRNO_EDOM` for values not representable under that constraint; larger `n` allows conversion.
- Fractional cases clearly differentiate tie policies:
  - `FP_INT_TONEAREST` vs `FP_INT_TONEARESTFROMZERO` diverge at `±0.5`, `±1.5`, `±2.5`, etc.
- Sign-sensitive rounding is explicit:
  - upward/downward expectations flip between positive and negative inputs.
- Exception signaling is part of correctness, not just output value: many accepted conversions still require `INEXACT_EXCEPTION`.

### Chunk 3: `chunk-7ef1bd2a5983-00003-of-00006`

## CHUNK Notes: `sources/base-system/glibc/math/libm-test-compat_fromfpx.inc` (chunk-7ef1bd2a5983-00003-of-00006)

### Purpose
This chunk is a dense test vector table for `fromfpx` behavior in glibc libm compatibility tests. It validates rounding outcomes plus floating-point exception / `errno` side effects across many input values and mode combinations.

### Important symbols and configuration
- `TEST_fiu_M(...)`: primary test macro used repeatedly in this chunk.
- `fromfpx`: function under test.
- Rounding-mode-like selectors:
  - `FP_INT_UPWARD`
  - `FP_INT_DOWNWARD`
  - `FP_INT_TOWARDZERO`
  - `FP_INT_TONEARESTFROMZERO`
  - `FP_INT_TONEAREST`
- Expected status flags:
  - `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`
  - `INVALID_EXCEPTION`
  - `ERRNO_EDOM`, `ERRNO_UNCHANGED`
- Sentinel/parameters:
  - `IGNORE` used where result is not expected/invalid-domain path.
  - `UINT_MAX` used as an extreme value for one integer argument (likely a width/precision control input to `fromfpx`).
- Precision guards:
  - `#if MANT_DIG >= 53` and `#if MANT_DIG >= 64` enable extra edge tests for higher-precision FP formats.

### What this chunk specifically covers
- Extensive decimal half/quarter cases (`±3.5`, `±3.75`, `±4.25`, `±4.5`, …).
- Large sets of hexadecimal FP literals around boundaries (e.g., `0x1.000002p0`, `0x2.fffffcp-1`, etc.).
- Explicit “`±1ulp` around key values” testing (comment in chunk confirms this intent).
- Symmetry checks for positive and negative inputs under each mode.
- Repeated checks that invalid parameter combos map to `INVALID_EXCEPTION|ERRNO_EDOM`, while valid conversions typically keep `ERRNO_UNCHANGED` and may set `INEXACT_EXCEPTION`.

### Dependencies and integration role
- Depends on glibc math test harness macro layer (definitions for `TEST_fiu_M`, flag constants, and assertion machinery are outside this chunk).
- Depends on FP environment/errno semantics from libc + fenv behavior.
- Acts as data-driven input for repository-wide libm conformance/compat regression runs.

### Risks and maintenance concerns
- Highly repetitive manual vectors: easy to introduce copy/paste inconsistency.
- Behavior is tightly tied to standards interpretation for exceptions/errno; implementation or standard updates may require bulk expectation updates.
- Only a partial chunk is visible (starts/ends mid-sequence), so local completeness cannot be assumed from this excerpt alone.

### Study notes
- Next useful step is to inspect `TEST_fiu_M` definition to decode argument positions exactly (especially the integer parameter before expected value).
- Cross-check how `fromfpx` defines domain-invalid conditions versus rounding-width constraints, since many cases intentionally expect `EDOM+INVALID`.
- Consider script-based generation/verification of these tables to reduce human error for future edits.

### Chunk 4: `chunk-7ef1bd2a5983-00004-of-00006`

## Chunk Notes: `sources/base-system/glibc/math/libm-test-compat_fromfpx.inc` (`chunk-7ef1bd2a5983-00004-of-00006`)

- **Purpose**: This chunk is a large test-vector matrix for `fromfpx`, validating float-to-integer conversion behavior across rounding modes, width constraints, signs, and precision regimes.
- **What is being tested**: Each `TEST_fiu_M(fromfpx, x, round_mode, width, expected, flags)` row checks returned integer value plus side effects (`errno` and FP exceptions).
- **Key symbols/macros in this chunk**:
  - `TEST_fiu_M`: test harness macro for `fromfpx` cases returning signed integer results.
  - Rounding controls: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
  - Result/behavior markers: `IGNORE`, `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
  - Config gates: `#if MANT_DIG >= 106`, `#if MANT_DIG >= 113`, and later `#if MANT_DIG >= 53`.
  - Width sentinel: `UINT_MAX` (tests “very wide” width case).
- **Observed behavioral pattern**:
  - Small `width` values frequently produce `INVALID_EXCEPTION | ERRNO_EDOM` with `IGNORE` result.
  - Once width is sufficient, conversion returns rounded integer and usually `INEXACT_EXCEPTION` for non-integral inputs.
  - Positive/negative symmetry is explicitly checked, with sign-sensitive differences for upward/downward rounding.
  - Tie/near-tie neighborhoods are heavily exercised via hex literals just above/below half and integer boundaries.
- **Precision coverage in this chunk**:
  - Extended literals under `MANT_DIG >= 106` and `>= 113` indicate explicit testing for higher-precision formats (e.g., long double / quad-like mantissas).
  - Later block (`/* 31, 32, 33 fractional bits. */`) stress-tests bit-boundary behavior using values like `0x200000.7ffffffep0`, `0x200000.8p0`, `0x200000.80000002p0`.
- **Dependencies / integration role**:
  - Depends on glibc libm test framework macros/types and FP/errno flag definitions from surrounding test infrastructure.
  - Serves as compatibility regression data: protects `fromfpx` semantics across architectures/ABIs with different mantissa widths.
- **Risks / maintenance concerns**:
  - Very high-volume table is error-prone to edit manually; one typo can silently skew expected semantics.
  - Behavior depends on `MANT_DIG` gating, so missing/incorrect guards can cause false failures on targets with different FP formats.
  - Chunk is partial (starts/ends mid-sequence), so full intent for some case groups is outside this view.
- **Study notes**:
  - Read rows as a 5D matrix: input value × sign × rounding mode × width × expected flags.
  - Focus review on transition widths (where invalid flips to valid) and boundary literals near integer/half-integer cutoffs.
  - Compare `FP_INT_TONEAREST` vs `FP_INT_TONEARESTFROMZERO` specifically on midpoint-adjacent inputs; this is a core semantic differentiator repeatedly covered here.

### Chunk 5: `chunk-7ef1bd2a5983-00005-of-00006`

## Chunk Notes: `sources/base-system/glibc/math/libm-test-compat_fromfpx.inc` (chunk-7ef1bd2a5983-00005-of-00006)

- **Purpose**
  - This chunk is a large table of `fromfpx` compatibility test vectors (`TEST_fiu_M`) focused on conversion boundaries and rounding behavior.
  - It validates result value, floating-point exceptions, and `errno` handling for many magnitudes/signs and rounding modes.

- **Important symbols/configuration**
  - `TEST_fiu_M(fromfpx, x, round_mode, width, expected, flags)`
  - Rounding mode constants: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
  - Expected/flag constants: `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`, `IGNORE`.
  - Precision gating via preprocessor: transition into `#if MANT_DIG >= 64` in this chunk.
  - Width stress value: `UINT_MAX` (acts like “no practical width limit” cases).
  - Large expected integers use `LL` suffix in 64-bit-mantissa section.

- **Dependencies**
  - Depends on the libm test macro framework (`TEST_fiu_M`, flag encoding, check harness behavior).
  - Depends on FP environment + errno semantics (exception flags and `EDOM` checks).
  - Depends on target floating precision (`MANT_DIG`) to select relevant vector sets.

- **Integration role**
  - This is data-driven coverage, not algorithmic code: it feeds the libm test harness for `fromfpx` ABI/behavior compatibility.
  - It enforces consistent behavior across architectures/precisions for edge rounding and representability-width rules.

- **Observed behavior patterns in this chunk**
  - For too-small `width`, expected result is `IGNORE` with `INVALID_EXCEPTION|ERRNO_EDOM`.
  - At/above threshold width, conversion succeeds and typically raises `INEXACT_EXCEPTION` for non-integer inputs.
  - Positive/negative symmetry is explicit, with `UPWARD`/`DOWNWARD` expectations mirrored by sign.
  - Boundary inputs cluster around `...7ffff...`, `...8p0`, and `...800000...` to hit below/at/above tie-adjacent points.
  - `UINT_MAX` results match sufficiently large fixed widths, confirming stable behavior once width is non-limiting.

- **Risks / review concerns**
  - Extremely dense generated vectors are hard to audit manually; a single constant/flag typo is easy to miss.
  - Cross-platform FP/errno differences (toolchain/arch quirks) can cause noisy failures if harness assumptions drift.
  - Since this is a partial chunk, full guard/section intent and coverage balance must be confirmed against adjacent chunks.

- **Study notes**
  - Read this as a threshold matrix: for each `x`, find the smallest valid `width` and how each rounding mode shifts the integer.
  - Track three-way boundary triads (`just below`, `exact boundary-ish`, `just above`) to understand why expected values flip.
  - In the `MANT_DIG >= 64` block, note the shift to 33/34/35-bit width thresholds and `LL` expectations, which mirrors earlier 21/22/23 and 31/32/33 patterns at larger scales.

### Chunk 6: `chunk-7ef1bd2a5983-00006-of-00006`

### `sources/base-system/glibc/math/libm-test-compat_fromfpx.inc` (chunk `...00006-of-00006`)

- **Purpose**
  - This chunk is the tail of compatibility test vectors for `fromfpx` in libm, focused on boundary/overflow behavior under different integer-rounding modes.
  - It validates old-ABI behavior (`compat`) rather than implementation code.

- **Important symbols / configuration**
  - `TEST_fiu_M(...)`: table entries with `(func, input, fp_int_round_mode, width/precision arg, expected_result, expected_flags)`.
  - Rounding mode args: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
  - Expected status flags: combinations of `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
  - Compile-time gating:
    - `#if MANT_DIG >= 64` and `#if MANT_DIG >= 72` enable precision-specific long-double edge cases.
    - `#if TEST_COMPAT (libm, COMPAT_VER, GLIBC_2_43)` controls whether this compat suite runs.
  - Runner glue:
    - `compat_fromfpx_test()` -> `ALL_RM_TEST(... RUN_TEST_LOOP_fiu_M ...)`
    - `do_test()` conditionally invokes `compat_fromfpx_test()`.

- **Dependencies**
  - Depends on glibc libm test harness macros (`ALL_RM_TEST`, `RUN_TEST_LOOP_fiu_M`, `TEST_fiu_M`).
  - Depends on floating-point exception/errno machinery and integer-limit constants (`INT64_MAX`, `UINT_MAX`).
  - Implicitly tied to platform FP format via `MANT_DIG`.

- **Integration role**
  - Acts as regression/spec lock for `fromfpx` conversion semantics at compatibility boundaries (notably near `0x7fffffff...`, `0x7fffffffffffffff...`, `0xffffffffffffffff...`, and negative extremes).
  - Ensures rounding-mode-sensitive overflow decisions remain stable across ABI compatibility version checks.

- **Risks / maintenance concerns**
  - Very large manually enumerated matrix: high risk of copy/paste or expectation drift.
  - Precision guards (`MANT_DIG`) can hide test coverage differences across targets.
  - Semantics are subtle: `IGNORE + INVALID_EXCEPTION + ERRNO_EDOM` vs numeric result + `INEXACT_EXCEPTION + ERRNO_UNCHANGED`; easy to misinterpret in future edits.

- **Study notes**
  - Pattern: if rounded result would exceed representable range for given width argument, tests expect invalid/`EDOM`; otherwise expect rounded integer with inexact.
  - Positive/negative cases are mirrored to validate sign-sensitive differences between upward/downward and nearest modes.
  - This final chunk also contains test entry points (`compat_fromfpx_test`, `do_test`), confirming this file is data-driven and harness-invoked.
