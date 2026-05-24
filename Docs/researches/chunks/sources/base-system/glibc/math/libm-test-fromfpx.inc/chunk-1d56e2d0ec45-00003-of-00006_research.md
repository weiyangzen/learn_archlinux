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
