# Research: sources/base-system/glibc/math/libm-test-compat_ufromfpx.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/libm-test-compat_ufromfpx.inc`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_ufromfpx.inc/chunk-3570060068ac-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_ufromfpx.inc/chunk-3570060068ac-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_ufromfpx.inc/chunk-3570060068ac-00003-of-00004_research.md` |
| 4 | 786432-804134 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_ufromfpx.inc/chunk-3570060068ac-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3570060068ac-00001-of-00004`

## `sources/base-system/glibc/math/libm-test-compat_ufromfpx.inc` (CHUNK 1/4)

### Purpose
- Defines compatibility tests for `ufromfpx` (pre-C23 behavior), specifically for older `libm` symbol versions.
- Builds a large table-driven test set (`compat_ufromfpx_test_data`) covering conversion result, `errno`, and FP exception behavior across rounding modes and width arguments.

### Important symbols and configuration
- `COMPAT_VER` is derived via:
  - `FUNC_TEST(ufromfpx)` + `FIRST_VERSION_libm_*` macros.
- Compatibility guard:
  - `#if TEST_COMPAT(libm, COMPAT_VER, GLIBC_2_43)`
  - Tests only compile when that compat window is relevant.
- Symbol binding:
  - `compat_symbol_reference(libm, FUNC_TEST(compat_ufromfpx), FUNC_TEST(ufromfpx), COMPAT_VER)`
- Core test data container:
  - `static const struct test_fiu_U_data compat_ufromfpx_test_data[]`
- Heavy use of `TEST_fiu_U(...)` with:
  - Rounding controls: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`
  - Width argument edge cases: `0`, small widths, `64`, `UINT_MAX`
  - Expected flags: `INVALID_EXCEPTION`, `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`
- Precision-conditional coverage:
  - `#if MANT_DIG >= 53`, `>= 64`, `>= 106` enable higher-precision boundary vectors.

### Dependencies
- Headers:
  - `<shlib-compat.h>`, `<first-versions.h>`
- Test harness include:
  - `"libm-test-driver.c"` (provides macros/types/constants used throughout).
- Relies on predefined FP constants/values in the harness:
  - `plus_infty`, `qnan_value`, `snan_value`, `min_subnorm_value`, `min_value`, etc.

### Integration role
- Acts as one compatibility-focused test include in glibc `libm` test infrastructure.
- Verifies that old-version `ufromfpx` symbol semantics remain stable for:
  - domain errors (`errno=EDOM` + invalid exception),
  - exact/inexact signaling,
  - width-limited unsigned conversion behavior.

### Risks / review notes
- Very data-dense manual-looking table; maintenance risk is high unless generated consistently.
- Comment indicates generated regions (“`gen-fromfp-tests.py`”), which reduces but does not eliminate mismatch risk.
- Width `0` is consistently treated as invalid in shown cases; this is a critical semantic axis that could regress.
- One visible anomaly in this chunk: a block uses `TEST_fiu_U(fromfpx, ...)` inside this `ufromfpx` file; could be intentional macro behavior or a copy/paste issue worth verifying in full file context.
- Chunk ends mid-entry, so full coverage structure (array termination, runner invocation) is not visible yet.

### Study notes
- Read this file as a matrix: `(input class) × (rounding mode) × (width) -> (result/flags)`.
- Key behavior classes covered in this chunk:
  - NaN/Inf and extreme out-of-range inputs -> invalid/`EDOM`
  - zero and signed-zero handling
  - negative inputs for unsigned conversion
  - bit-width boundary transitions for integers (`2^n - 1`, `2^n`, `2^n + 1`)
  - subnormal and fractional values around `(0,1)` and near `1`
- For deeper analysis, compare with later chunks for:
  - remaining generated cases,
  - test execution hooks,
  - any per-type specialization via `FUNC_TEST` expansion.

### Chunk 2: `chunk-3570060068ac-00002-of-00004`

## `sources/base-system/glibc/math/libm-test-compat_ufromfpx.inc` (chunk `00002/00004`)

### Purpose
This chunk is a dense test-vector matrix for `ufromfpx`, focused on **non-integer and boundary-adjacent positive/negative inputs** and how conversion behaves under different rounding directions, bit-width constraints, and floating precision builds.

### Important symbols and configuration
- `TEST_fiu_U(...)`: main test macro driving each case (input, rounding mode, width-like parameter, expected result, expected status flags).
- Rounding mode constants:
  - `FP_INT_UPWARD`
  - `FP_INT_DOWNWARD`
  - `FP_INT_TOWARDZERO`
  - `FP_INT_TONEARESTFROMZERO`
  - `FP_INT_TONEAREST`
- Status/behavior flags:
  - `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`
  - `INVALID_EXCEPTION`
  - `ERRNO_EDOM`, `ERRNO_UNCHANGED`
  - `IGNORE` (result ignored when invalid-domain behavior is expected)
- Compile-time precision gates:
  - `#if MANT_DIG >= 53`, `>= 64`, `>= 106`, `>= 113`
  - Adds extra 1-ULP-adjacent literals valid only for higher-precision formats.
- Width/extremes tested repeatedly: small widths (`0..4` etc), `64`, `UINT_MAX`.

### Dependencies
- Depends on libm/glibc test harness macros and expected-exception framework.
- Depends on FP/errno semantics from math/fenv runtime.
- Depends on preprocessor-provided `MANT_DIG` and integer limits (`UINT_MAX`).

### Integration role
- Acts as a generated/shared include supplying expected outcomes for compatibility math tests.
- Ensures `ufromfpx` behavior is validated consistently across target FP formats and rounding policies, including edge-case rounding and domain errors for unsigned conversion.

### Risks and fragility
- High maintenance/copy-paste risk due to very large Cartesian-product style tables.
- Easy to introduce silent inconsistency between rounding modes or width variants.
- Precision-gated branches can hide regressions on platforms with different `MANT_DIG`.
- Partial chunk ends mid-entry, so full-case continuity must be verified in adjacent chunks.

### Study notes
- Strong pattern: same input swept across all rounding modes and widths.
- Domain-invalid behavior appears frequently when rounded result cannot be represented under given width/unsigned constraints (`INVALID_EXCEPTION | ERRNO_EDOM`, `IGNORE` result).
- Values emphasize boundaries: around `0.5`, `1`, `1.5`, `2`, etc., plus hex literals at `±1ulp` to catch tie/near-tie and precision-specific behavior.
- Good approach for review: validate invariants per input row (mode-to-mode deltas) rather than line-by-line.

### Chunk 3: `chunk-3570060068ac-00003-of-00004`

### `sources/base-system/glibc/math/libm-test-compat_ufromfpx.inc` (chunk `00003/00004`)

**Purpose**
- This chunk is a large static test-vector table for `ufromfpx` compatibility behavior in glibc `libm` tests.
- It stresses unsigned float-to-integer conversion across rounding modes, representability limits, and exception/`errno` outcomes.

**Important symbols / configuration seen**
- `TEST_fiu_U(...)`: macro-driven test case entries (function, input literal, rounding mode, control parameter, expected result, expected flags).
- Rounding mode constants: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Expected-status flags: `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Compile-time gating by precision: `#if MANT_DIG >= 53`, `>= 64`, `>= 113`.
- Width/limit constants and result literals: `UINT_MAX`, `LL` / `ULL` suffixed expected integers.

**Dependencies**
- Depends on libm test harness macros/types defined elsewhere (this file is data-centric, not standalone logic).
- Relies on C floating-hex literals and exact IEEE-style boundary values.
- Requires environment where floating exceptions and `errno` checks are captured by the harness.

**Integration role**
- Acts as generated/curated compatibility corpus included by the `ufromfpx` test runner.
- Ensures behavior parity across floating formats (via `MANT_DIG` blocks) and across rounding/overflow boundaries.
- Validates both return value and side effects (`fenv` exceptions + `errno`), not just numeric rounding.

**Risks / fragility**
- Extremely repetitive and dense: high maintenance risk for manual edits (off-by-one expected values or wrong flags).
- Precision-conditional sections can silently skip coverage on targets with smaller `MANT_DIG`.
- Portability sensitivity: assumptions around literal width (`LL`/`ULL`) and boundary behavior may expose architecture/toolchain differences.
- This chunk is partial (starts/ends mid-sequence), so local interpretation of complete case families must be verified against adjacent chunks.

**Study notes**
- Pattern: for a fixed input, tests sweep all rounding modes and multiple control-parameter values to find threshold where conversion becomes valid/invalid.
- Many cases probe “just below/above half” and integer boundaries (`...7fffffff...`, `...8...`) to separate ties/round-up/round-down behavior.
- Mid-chunk comment marks targeted fractional-bit regimes: “31, 32, 33 fractional bits.”
- Later section explicitly targets rounding-mode-dependent overflow near 64-bit unsigned limits (e.g., around `0x7fffffffffffffff.8p0`).

### Chunk 4: `chunk-3570060068ac-00004-of-00004`

### CHUNK: `sources/base-system/glibc/math/libm-test-compat_ufromfpx.inc` (tail segment)

**Purpose**
- This chunk is the closing part of a compatibility test dataset and runner for `ufromfpx` in glibc `libm`.
- It focuses on edge-case conversion behavior near 64-bit unsigned limits, validating return values plus floating-point exception and `errno` behavior.

**Important symbols / configuration**
- `TEST_fiu_U(...)`: macro entries defining one test vector (input float literal, rounding mode selector, width/precision arg, expected integer, expected exception/errno flags).
- Rounding mode selectors exercised: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Expected status flags include combinations like `INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Conditional compilation: `#if MANT_DIG >= 72` gates higher-precision mantissa-specific vectors.
- Harness functions:
  - `compat_ufromfpx_test()` runs the vector table via `ALL_RM_TEST(... RUN_TEST_LOOP_fiu_U ...)`.
  - `do_test()` conditionally invokes this suite under `TEST_COMPAT(libm, COMPAT_VER, GLIBC_2_43)`.

**Dependencies**
- Relies on shared libm test framework macros (`ALL_RM_TEST`, `RUN_TEST_LOOP_fiu_U`, `TEST_COMPAT`, `TEST_fiu_U`) and symbolic constants for exceptions/errno expectations.
- Depends on compile-time numeric environment macros such as `MANT_DIG` and version-compat macros for `GLIBC_2_43`.

**Integration role**
- Acts as a compatibility regression layer for `ufromfpx` behavior tied to a specific ABI/version gate (`GLIBC_2_43`).
- Ensures consistent semantics across rounding modes when converting borderline values like:
  - around `0x7fffffffffffffff.xp0` (signed 63-bit boundary),
  - around `0xffffffffffffffff.xp0` (unsigned 64-bit max boundary),
  - with differing precision control args (`0`, `1`, `63`, `64`, `UINT_MAX`).

**Risks / fragility**
- High sensitivity to exact exception/`errno` semantics; platform/toolchain FP environment differences could cause test instability.
- Boundary literals with fractional hex parts (`.7f`, `.8`, `.81`) are intentionally subtle; misreading expected rounding direction can lead to false fixes.
- `MANT_DIG` gating means coverage differs by floating type/build target; behavior may appear inconsistent if this condition is overlooked.

**Study notes**
- Read this as a matrix: `(input value) × (rounding mode) × (precision arg)` with expected `(result, flags)`.
- The `IGNORE` expected value pairs with `INVALID_EXCEPTION|ERRNO_EDOM` cases, signaling conversion is invalid and numeric result is not asserted.
- This chunk appears to terminate the file: after data table and helper, `do_test()` is the entrypoint and contains only compat-gated invocation.
