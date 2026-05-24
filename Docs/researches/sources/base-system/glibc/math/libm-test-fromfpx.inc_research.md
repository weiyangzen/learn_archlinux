# Research: sources/base-system/glibc/math/libm-test-fromfpx.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/libm-test-fromfpx.inc`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-fromfpx.inc/chunk-1d56e2d0ec45-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-fromfpx.inc/chunk-1d56e2d0ec45-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-fromfpx.inc/chunk-1d56e2d0ec45-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-fromfpx.inc/chunk-1d56e2d0ec45-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-fromfpx.inc/chunk-1d56e2d0ec45-00005-of-00006_research.md` |
| 6 | 1310720-1543508 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-fromfpx.inc/chunk-1d56e2d0ec45-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1d56e2d0ec45-00001-of-00006`

## CHUNK `chunk-1d56e2d0ec45-00001-of-00006` — `sources/base-system/glibc/math/libm-test-fromfpx.inc` (partial)

### Purpose
This chunk defines the front portion of a large static test-vector table (`fromfpx_test_data`) for glibc `fromfpx` math API behavior. It verifies result values plus floating-point/`errno` side effects across many inputs, rounding modes, and bit-width parameters.

### Important symbols and configuration seen
- `#include "libm-test-driver.c"`: pulls in the libm test harness/macros.
- `static const struct test_fiu_f_data fromfpx_test_data[]`: core dataset.
- `TEST_fiu_f(...)`: macro entries encoding:
  - function under test (`fromfpx`)
  - input value
  - rounding mode (`FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`)
  - width argument (e.g., `0`, small ints, `64`, `UINT_MAX`, `MAX_EXP`)
  - expected value
  - expected exception/errno flags (`INVALID_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`)
- Feature gates:
  - `#if MANT_DIG >= 53`
  - `#if MANT_DIG >= 64`
  These make cases precision-dependent.
- Special constants/values used heavily:
  - `plus_infty`, `minus_infty`, `qnan_value`, `snan_value`, `plus_zero`, `minus_zero`, `max_value`, `MAX_EXP`, `UINT_MAX`.

### Dependencies
- Depends on libm test-driver infrastructure (`libm-test-driver.c`) for:
  - data struct definition
  - macro expansion/execution
  - exception and `errno` checking
  - symbolic constants for special FP values.
- Depends on compile-time FP format macros (`MANT_DIG`, likely others defined elsewhere).

### Integration role
This `.inc` file is a generated/curated data source feeding the generic libm test runner. It is part of repository-wide conformance validation for glibc math functions, especially C23-style integer-rounding conversion semantics and error signaling for `fromfpx`.

### Behavioral patterns evidenced in this chunk
- Width `0` is consistently invalid (`qnan_value` + `INVALID_EXCEPTION|ERRNO_EDOM`), even for zero.
- Non-finite inputs (±inf, qNaN, sNaN) are consistently invalid/domain.
- Sign of zero is preserved when valid (`minus_zero` expected in outputs).
- For integer-like finite inputs, validity tracks width thresholds; too-small widths produce invalid/domain.
- Very large widths (`UINT_MAX`) generally accept in-range finite values with `NO_INEXACT_EXCEPTION`.

### Risks / caveats
- This is only chunk 1/6; no closing table or dispatch/use site is visible yet.
- Extremely repetitive generated data can hide copy/paste/generation bugs and is hard to review manually.
- Architecture/precision-conditional sections (`MANT_DIG`) can create coverage gaps between targets.
- Correctness strongly depends on macro/test-driver interpretation; without driver context, only data intent is observable.

### Study notes
- Treat this file as declarative spec-by-example for `fromfpx`.
- To fully understand semantics, next read targets are:
  - remainder chunks of this file (to see full coverage and table termination),
  - `libm-test-driver.c` (macro decoding and assertion logic),
  - generator script referenced in comments (`gen-fromfp-tests.py`) for rule derivation.

### Chunk 2: `chunk-1d56e2d0ec45-00002-of-00006`

## CHUNK Notes: `sources/base-system/glibc/math/libm-test-fromfpx.inc` (bytes 262144–524288)

### Purpose
This chunk is a large **test-vector matrix** for `fromfpx` in glibc’s `libm` test suite.  
It validates conversion behavior across:
- rounding modes (`FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`)
- many magnitude/sign classes (large integers, boundary values, subnormals, fractions around 0.5, and non-integers > 1)
- expected FP exceptions + errno side effects.

### Important symbols / configuration seen
- `TEST_fiu_f(fromfpx, input, mode, <int-param>, expected, flags)`
- Expected-result sentinels: `qnan_value`, `minus_zero`, literal integers.
- Status flags: `INVALID_EXCEPTION`, `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Precision gating:
  - `#if MANT_DIG >= 53`
  - `#if MANT_DIG >= 64`
  - `#if MANT_DIG >= 106`
  - `#if MANT_DIG >= 113`
  These gates enable extra edge cases only for wider floating formats.

### Dependencies and harness coupling
- Depends on libm-test macro infrastructure (`TEST_fiu_f`, flag constants, canonical values like `qnan_value`/`minus_zero`).
- Depends on floating environment + errno checking in the test runner.
- Uses constants such as `min_subnorm_value`, `min_value`, `INT64_MAX`, `UINT_MAX` from surrounding test context/headers.

### Integration role
This is a **conformance/regression oracle** for `fromfpx` behavior.  
It encodes expected outcomes for both normal conversion and error/exception signaling, including architecture/type-specific cases via `MANT_DIG` guards.

### Key behavioral patterns visible in this chunk
- **Range/parameter invalidity** is expected to yield `qnan_value` + `INVALID_EXCEPTION|ERRNO_EDOM`.
- Exact representable integer cases expect no inexact + unchanged errno.
- For `|x| < 1`, outputs vary by rounding mode and sign, including explicit `minus_zero` checks.
- Tie-sensitive region around `±0.5` distinguishes `FP_INT_TONEAREST` vs `FP_INT_TONEARESTFROMZERO`.
- Large boundary constants around 64-bit limits and near power-of-two transitions are heavily covered.

### Risks / maintenance concerns
- Very high duplication and combinatorial density; easy to introduce copy/paste mistakes.
- Semantics of the 4th argument in `TEST_fiu_f` are critical but not self-explanatory in this chunk alone.
- Behavior depends on fenv/errno implementation details; platform differences can cause fragile failures.
- `MANT_DIG`-gated coverage means some bugs only appear on specific float formats.

### Study notes
- Next step: read macro definitions/usages of `TEST_fiu_f` and `fromfpx` wrapper setup to pin exact meaning of the 4th parameter.
- Cross-check with C23 `fromfpx` spec language for tie-handling and domain error rules.
- If modifying tests, prefer generator-style approach or grouped helper macros to reduce manual matrix risk.

### Chunk 3: `chunk-1d56e2d0ec45-00003-of-00006`

## CHUNK Notes — `sources/base-system/glibc/math/libm-test-fromfpx.inc` (chunk-1d56e2d0ec45-00003-of-00006)

### Purpose
This chunk is a large table-driven test block for `fromfpx`, focused on rounding semantics, range/width validity, and exception/`errno` behavior for many positive/negative fractional inputs near integer boundaries.

### Important symbols and configuration
- `TEST_fiu_f(fromfpx, x, round_mode, width, expected, flags)` is the core test macro pattern.
- Rounding-mode constants used heavily:
  - `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Expected status flags are part of the assertion contract:
  - `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Invalid-result sentinel is `qnan_value`.
- Width stress values repeat across cases: `0, 1, 2, 3, 4, 5, 64, UINT_MAX`.
- Precision-gated coverage appears via:
  - `#if MANT_DIG >= 53`
  - `#if MANT_DIG >= 64`
  This extends tests to higher-precision boundary literals.

### Observed test design in this chunk
- Dense sweeps over decimal values like `±2.25 ... ±5.75` and many hex literals around ULP/tie boundaries.
- Includes explicit “±1 ulp” style neighborhoods (commented in the file) to catch off-by-one rounding behavior.
- Systematically checks when results should be rejected (`qnan + INVALID + EDOM`) versus accepted with rounded integer-like outputs and `INEXACT`.

### Dependencies and integration role
- Depends on the libm test harness macros and floating-exception checking framework used by glibc math tests.
- Integrates as conformance/regression coverage for `fromfpx` semantics across architectures and floating formats.
- The `MANT_DIG` guards tie expected data to type precision, preventing false failures on lower-precision targets.

### Risks
- High copy/paste volume makes the dataset error-prone (wrong expected value/flag/order can hide or create false regressions).
- Behavior is tightly coupled to harness macro semantics; misunderstanding flag macros can misdiagnose failures.
- This chunk is partial (starts/ends mid-sequence), so local interpretation can miss setup/context and continuation invariants.

### Study notes
- Treat each row as a 5D matrix point: `(input, sign, rounding mode, width, precision tier)`.
- Validate inferred width/range rules against earlier/later chunks before drawing spec conclusions.
- If auditing failures, first classify by rounding-mode family, then by width threshold, then by literal class (decimal vs hex near-ULP).

### Chunk 4: `chunk-1d56e2d0ec45-00004-of-00006`

### CHUNK Notes: `sources/base-system/glibc/math/libm-test-fromfpx.inc` (chunk `00004/00006`)

**Purpose**
- This chunk is a dense, table-driven conformance test matrix for `fromfpx`, focused on rounding behavior and error signaling near integer boundaries.
- It validates both numeric result and side effects (`fenv` exceptions + `errno`) for many edge-case inputs.

**Important symbols / configuration seen**
- `TEST_fiu_f(fromfpx, <x>, <round_mode>, <arg>, <expected>, <flags>)`: core test macro (function + input + mode + control arg + expected output + expected status).
- Rounding mode constants: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Status/behavior flags: `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Special expected value: `qnan_value` for invalid-domain outcomes.
- Compile-time precision gating:
  - `#if MANT_DIG >= 106`
  - `#if MANT_DIG >= 113`
  These add higher-precision literals and expected outcomes for wider mantissa formats.

**Dependencies**
- Relies on surrounding libm test harness definitions for:
  - `TEST_fiu_f`
  - exception/errno flag macros
  - `qnan_value`
  - `MANT_DIG` and `UINT_MAX`
- Depends on libc/fenv/errno behavior being observable and comparable by the harness.

**Integration role**
- This `.inc` chunk is part of glibc’s math regression suite, likely included into type-specific test drivers.
- It provides exhaustive boundary coverage for `fromfpx` across rounding policies and precision tiers, helping prevent subtle regressions in conversion semantics.

**Risks / fragility**
- Very high-volume enumerated cases are hard to audit manually; accidental duplication or omission is easy.
- Behavior is sensitive to architecture/ABI floating-point environment details; exception/errno expectations can be fragile across targets.
- Precision-guarded branches (`MANT_DIG`) increase cross-platform divergence risk if one branch is less frequently executed in CI.
- Chunk is truncated mid-entry, so local completeness cannot be verified from this slice alone.

**Study notes**
- Patterns are highly systematic: for each literal, tests sweep all rounding modes and multiple control-arg values (`0/1/2/3/4/64/UINT_MAX` patterns).
- Key thing to study is threshold transitions where expected result switches between `qnan_value` (invalid) and integer output.
- Sign symmetry is explicitly checked (`x` and `-x`) with mode-specific asymmetry (especially upward/downward and nearest-from-zero behaviors).
- Higher `MANT_DIG` sections repeat the same logic with finer-grained hex literals to validate precision-dependent boundary behavior.

### Chunk 5: `chunk-1d56e2d0ec45-00005-of-00006`

## Chunk: `sources/base-system/glibc/math/libm-test-fromfpx.inc` (bytes 1048576–1310720)

### Purpose
This chunk is a dense conformance table for `fromfpx`, exercising conversion of floating inputs to integral results across rounding-direction modes, sign, tie-adjacent values, and representability limits.  
It focuses on boundary-heavy cases (e.g. `...7ffffffe`, `...8`, `...80000002`) where rounding and exception behavior is easiest to get wrong.

### Important symbols / configuration
- `TEST_fiu_f(...)`: primary test macro used for each case.
- Rounding mode constants: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Expected special/error markers: `qnan_value`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Exception expectations: `INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `NO_INEXACT_EXCEPTION`.
- Compile-time gating:
  - `#if MANT_DIG >= 53` block covers many 32-bit-scale boundaries.
  - `#if MANT_DIG >= 64` starts larger 64-bit-scale boundaries (`...LL` expected outputs).
- Parameter sweeps include small integers plus `UINT_MAX`, indicating stress of the function’s range/precision control argument.

### Dependencies and integration role
- Depends on glibc libm test harness macros and shared constants (NaN sentinel, errno/exception flags).
- Likely included into a larger generated/templated test driver for `fromfpx` variants.
- Acts as regression coverage for architecture/compiler-sensitive behavior in floating-to-integer rounding and floating exception signaling.

### Risks
- Extremely repetitive table: high maintenance cost and easy to introduce copy/paste mistakes.
- Behavior under different FP environments/architectures may diverge in subtle ways (especially tie handling and exception+errno pairing).
- Correctness is encoded as hardcoded expectations; spec changes or implementation-defined corners can cause broad churn.

### Study notes
- Pattern to verify: for each input, the “control” parameter has a threshold; below it results are `qnan_value` + `INVALID_EXCEPTION|ERRNO_EDOM`, at/above it normal rounded integer results with `INEXACT_EXCEPTION`.
- Positive/negative pairs mirror each other and reveal direction-sensitive asymmetry (`UPWARD` vs `DOWNWARD`).
- Tie-adjacent triplets (`...7ffffffe`, `...8`, `...80000002`) are used to separate exact half/tie-neighbor behavior for each rounding mode.

### Chunk 6: `chunk-1d56e2d0ec45-00006-of-00006`

### `sources/base-system/glibc/math/libm-test-fromfpx.inc` (chunk `...00006-of-00006`)

**Purpose**
- This tail chunk is a large conformance table for `fromfpx`, focused on boundary/overflow behavior, rounding-mode sensitivity, errno, and FP exception flags.
- It finalizes the test registration and execution (`fromfpx_test`, `do_test`).

**Important symbols / configuration**
- `TEST_fiu_f(fromfpx, <x>, <rounding>, <width>, <expected>, <flags>)` drives individual vector cases.
- Rounding modes exercised: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Expected status flags include combinations like:
  - `INEXACT_EXCEPTION`
  - `NO_INEXACT_EXCEPTION`
  - `INVALID_EXCEPTION`
  - `ERRNO_EDOM`
  - `ERRNO_UNCHANGED`
- Compile-time gating expands coverage by FP format:
  - `#if MANT_DIG >= 64/72/80`
  - `#if MAX_EXP >= 1024/16384`
- Harness hookup:
  - `ALL_RM_TEST(fromfpx, 1, fromfpx_test_data, RUN_TEST_LOOP_fiu_f, END);`
  - `do_test()` calls `fromfpx_test()`.

**Dependencies**
- Depends on glibc libm test framework macros (`TEST_fiu_f`, `ALL_RM_TEST`, `RUN_TEST_LOOP_fiu_f`).
- Depends on fenv/rounding and errno/exception semantics.
- Uses constants/macros defined elsewhere (`qnan_value`, `INT64_MAX`, `UINT_MAX`, `MANT_DIG`, `MAX_EXP`).

**Integration role**
- Acts as architecture-sensitive validation for `fromfpx` conversion semantics in glibc math tests.
- Ensures consistent behavior across precisions and exponent ranges, including C23-permitted cases vs compat-function out-of-range cases (explicitly called out in comments).

**Risks / pitfalls**
- Table-heavy coverage is hard to audit manually; accidental data drift is possible.
- Conditional compilation can hide gaps on platforms with smaller `MANT_DIG` / `MAX_EXP`.
- Semantics depend on subtle mode+range interactions (especially around signed boundaries and half-way values), so implementation regressions may only appear in specific configurations.

**Study notes**
- This chunk is mostly “edge matrix” data: values near signed/unsigned limits, exact/half-step fractions (`...7f`, `...8`, `...81`) to force distinct rounding outcomes.
- The `<width>` parameter appears to control target integer range/precision acceptance; `0/1/.../UINT_MAX` are used to test overflow thresholds.
- The final section confirms this file is data-driven: after the vectors, only harness wiring remains.
