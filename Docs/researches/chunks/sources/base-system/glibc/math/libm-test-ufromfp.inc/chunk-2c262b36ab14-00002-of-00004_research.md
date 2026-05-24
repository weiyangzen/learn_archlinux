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
