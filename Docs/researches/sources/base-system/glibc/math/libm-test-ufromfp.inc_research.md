# Research: sources/base-system/glibc/math/libm-test-ufromfp.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/libm-test-ufromfp.inc`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-ufromfp.inc/chunk-2c262b36ab14-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-ufromfp.inc/chunk-2c262b36ab14-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-ufromfp.inc/chunk-2c262b36ab14-00003-of-00004_research.md` |
| 4 | 786432-879025 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-ufromfp.inc/chunk-2c262b36ab14-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2c262b36ab14-00001-of-00004`

### `sources/base-system/glibc/math/libm-test-ufromfp.inc` (chunk `00001/00004`)

**Purpose**
- Defines table-driven tests for `ufromfp` behavior in glibc `libm`, focused on conversion validity, rounding-mode handling, width constraints, and errno/exception signaling.
- This chunk covers invalid-domain cases, boundary values, many exact integer-width thresholds, and part of sub-unit (`|x| < 1`) rounding behavior.

**Important symbols/configuration**
- `static const struct test_fiu_f_data ufromfp_test_data[]`: main dataset.
- `TEST_fiu_f(...)`: per-case macro encoding `(function, input, rounding mode, width, expected result, expected flags)`.
- Rounding mode constants: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Expected flag combinations: `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Special test values: `plus_infty`, `minus_infty`, `qnan_value`, `snan_value`, `plus_zero`, `minus_zero`, `min_subnorm_value`, `min_value`, `max_value`.
- Precision-gated blocks: `#if MANT_DIG >= 53` and `#if MANT_DIG >= 64`.
- Width behavior is explicit: `width == 0` is invalid; large widths (including `UINT_MAX`) are treated as return-type width.

**Dependencies**
- Includes `libm-test-driver.c` for harness macros/types/constants.
- Relies on floating-type configuration macros/constants (`MANT_DIG`, `MAX_EXP`) and predefined special-value fixtures from the libm test framework.
- Comment indicates generated portions come from `gen-fromfp-tests.py`.

**Integration role**
- Acts as a data include (`.inc`) consumed by the libm test driver machinery to execute a very large conformance matrix for `ufromfp`.
- Encodes expected libc-visible behavior (result + errno/FP exceptions), so regressions in conversion semantics are caught centrally.

**Risks / watch points**
- Extremely large generated matrix is hard to audit manually; correctness depends on generator + harness consistency.
- Precision-guarded sections can hide architecture-specific gaps if `MANT_DIG` differs.
- Subtle sign-of-zero expectations (`minus_zero` in some negative tiny-input paths) are easy to regress.
- This chunk ends mid-entry (`TEST_...`), so full coverage/setup/teardown cannot be confirmed from this partial view alone.

**Study notes**
- Fast way to read this file: follow test groups by comments (`Infinity/NaN/out-of-range`, `Zero`, `negative invalid`, `generated integer thresholds`, `|x|<1`).
- The core invariant pattern in this chunk is: invalid domain/width => `INVALID_EXCEPTION | ERRNO_EDOM`, valid exact representable conversions => no inexact + unchanged errno.

### Chunk 2: `chunk-2c262b36ab14-00002-of-00004`

### `sources/base-system/glibc/math/libm-test-ufromfp.inc` (chunk `2c262b36ab14-00002-of-00004`)

**Purpose**
- This chunk is a dense conformance matrix for `ufromfp` behavior on fractional and near-integer inputs.
- It validates unsigned conversion results under multiple rounding directives, precision configurations, and destination bit-width limits.

**Important symbols / configuration**
- `TEST_fiu_f(...)`: core test macro used throughout this chunk.
- Function under test: `ufromfp`.
- Rounding selectors: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Width parameter cases: `0`, `1`, `2`, `3`, `4`, `64`, `UINT_MAX` (acts like range/bit-width constraint for result representability).
- Expected special outputs: `qnan_value` (invalid conversion sentinel), `minus_zero`, and concrete integers.
- Expected status flags: `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Precision gates: `#if MANT_DIG >= 53`, `>= 64`, `>= 106`, `>= 113` to include type-dependent edge vectors (double/extended/quad-like precisions).

**Dependencies**
- Relies on libm test harness macros/constants (`TEST_fiu_f`, exception/errno expectation flags, symbolic values like `qnan_value`/`minus_zero`).
- Relies on platform/type configuration via `MANT_DIG`.
- Uses FP rounding-mode enum constants and libc errno/FP-exception observation machinery.

**Integration role**
- Acts as regression coverage for IEEE/TS-18661-style conversion edge semantics in glibc math tests.
- Specifically stress-tests:
  - sub-1 values (`0.5`, `0.501`, `0.75`, `0.9`) and negatives,
  - tie points (`x.5`) and tie-policy differences (`TONEAREST` vs `TONEARESTFROMZERO`),
  - ±1 ulp neighborhoods around integer/half-integer boundaries via hex literals,
  - representability failures when width is too small (expected invalid + `EDOM`).

**Risks / fragility**
- Highly repetitive manual tables are error-prone (copy/paste drift, inconsistent expected flags).
- Semantics around `minus_zero` for unsigned conversion are subtle and can be misread if harness conventions aren’t known.
- Behavior depends on target FP format (`MANT_DIG`) and exception/errno implementation details; cross-arch divergence risk is high.
- This is only chunk 2/4; local conclusions may miss setup/teardown rules or macro definitions in other chunks.

**Study notes**
- Pattern to internalize: `width=0` almost always forces invalid-domain expectations.
- Negative fractional inputs often split by rounding direction: some modes yield invalid, others clamp to `minus_zero`.
- Boundary hex cases (`...fffffc`, `...000004`, etc.) are deliberate ulp probes, not arbitrary constants.
- For maintenance, consider generating these matrices from a declarative source to reduce human-edit risk.

### Chunk 3: `chunk-2c262b36ab14-00003-of-00004`

## CHUNK Notes — `sources/base-system/glibc/math/libm-test-ufromfp.inc` (chunk-2c262b36ab14-00003-of-00004)

### Purpose
This chunk is a large, table-driven test corpus for `ufromfp` conversion behavior in glibc `libm`, focused on rounding and range-validity edges. It encodes expected return values plus expected floating-point/`errno` side effects.

### Important symbols / configuration seen
- `TEST_fiu_f(...)`: main test-entry macro used repeatedly.
- Function under test token: `ufromfp`.
- Rounding mode constants:
  - `FP_INT_UPWARD`
  - `FP_INT_DOWNWARD`
  - `FP_INT_TOWARDZERO`
  - `FP_INT_TONEARESTFROMZERO`
  - `FP_INT_TONEAREST`
- Expected-result/error markers:
  - `qnan_value` (used in invalid-domain cases)
  - `NO_INEXACT_EXCEPTION`
  - `INVALID_EXCEPTION`
  - `ERRNO_EDOM`
  - `ERRNO_UNCHANGED`
- Width / limit constants:
  - explicit bit-width-like arguments (`0`, `1`, `2`, ..., `64`, `UINT_MAX`)
  - large integer literals (`...LL`)
- Precision gating:
  - `#if MANT_DIG >= 106`
  - `#if MANT_DIG >= 113`
  - `#if MANT_DIG >= 53`
  - `#if MANT_DIG >= 64`

### Dependencies and harness coupling
- Depends on glibc libm test harness macros/types (`TEST_fiu_f`, exception/errno flag macros, `qnan_value` fixture).
- Depends on C FP environment semantics and TS-18661-style rounding mode constants.
- Uses compile-time floating-type precision (`MANT_DIG`) to include/exclude precision-sensitive vectors.

### Integration role
This is oracle data, not algorithm code. It validates that `ufromfp` implementation(s) and wrappers produce:
- correct integer result under each rounding direction,
- correct invalid handling for too-small bit widths/range,
- correct `errno`/exception behavior consistency across precisions and boundary literals.

### Risks / maintenance concerns
- Extremely repetitive tables are error-prone for manual edits (copy/paste drift).
- Conditional `MANT_DIG` blocks can hide gaps on some platforms (coverage depends on build FP type precision).
- Semantic intent of `qnan_value` is harness-specific; misuse could mask wrong return-path behavior if flags are not also checked.

### Study notes
- Test values concentrate on half/near-half boundaries (`...7fffffff...`, `...8...`, tiny epsilons around ties), showing tie-breaking differences between `TONEAREST` and `TONEARESTFROMZERO`.
- Width transitions (e.g., 20/21, 31/32/33, 33/34/35) track when value becomes representable for unsigned `n`-bit domains.
- Pattern: low widths produce `INVALID_EXCEPTION | ERRNO_EDOM`; representable widths switch to deterministic rounded integers with `ERRNO_UNCHANGED`.

### Chunk 4: `chunk-2c262b36ab14-00004-of-00004`

### `sources/base-system/glibc/math/libm-test-ufromfp.inc` (CHUNK `chunk-2c262b36ab14-00004-of-00004`)

**Purpose**
- This tail chunk is the end of the `ufromfp` conformance test table plus the test entrypoints.
- It stress-tests `ufromfp` around integer-width boundaries, rounding-mode-dependent overflow, and very large exponent ranges.

**Important symbols / configuration**
- `TEST_fiu_f(...)`: primary test-case macro used throughout this chunk.
  - Pattern in this chunk: `ufromfp, <fp literal>, <FP_INT_* rounding mode>, <width>, <expected result>, <expected flags>`.
- Rounding modes exercised: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Error/exception expectations: combinations of `INVALID_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Sentinel-like expected value on invalid cases: `qnan_value` (used where conversion is expected to fail).
- Compile-time gates for type/platform coverage:
  - `#if MANT_DIG >= 64`, `>= 72`, `>= 80`
  - `#if MAX_EXP >= 1024`, `>= 16384`
- Final harness hooks:
  - `ufromfp_test()` calls `ALL_RM_TEST(...)` with `RUN_TEST_LOOP_fiu_f`.
  - `do_test()` invokes `ufromfp_test()`.

**Dependencies**
- Depends on libm test framework macros and loop runners defined elsewhere (`TEST_fiu_f`, `ALL_RM_TEST`, `RUN_TEST_LOOP_fiu_f`, `END`).
- Depends on floating-point/environment constants and exception/errno machinery from surrounding glibc math test infrastructure.
- Uses feature/config macros (`MANT_DIG`, `MAX_EXP`) to include only representable-relevant test sets.

**Integration role**
- Acts as data-driven validation content consumed by the shared libm test harness.
- This chunk appears to finalize the file: after large tables, it defines the concrete test function and `do_test` entrypoint used by the test runner.

**Risks / fragility**
- Highly sensitive to rounding semantics at exact half-ULP boundaries (`...7f`, `...8`, `...81` forms).
- Cross-architecture variability risk if FP environment, errno, or exception behavior differs from expected IEEE/C23 behavior.
- Large repetitive matrix increases maintenance risk (easy to introduce inconsistent expectation rows).
- Compat vs C23 boundary behavior is explicitly tested; regressions can occur when toggling standards/ABI modes.

**Study notes**
- Core pattern: for small `width` values, out-of-range conversions expect `INVALID_EXCEPTION|ERRNO_EDOM`; once `width` crosses threshold, same input becomes valid.
- Many cases are crafted so overflow validity depends on rounding mode (e.g., values just below/above powers of two).
- Includes explicit “out of range for compat functions, OK for C23” coverage, indicating standard-version behavioral differences are intentional and tested.
- Ends with extreme exponent-scale cases (`0x1p1023`, `0x1p16383`, fractional variants) gated by `MAX_EXP`, confirming broad-format portability goals.
