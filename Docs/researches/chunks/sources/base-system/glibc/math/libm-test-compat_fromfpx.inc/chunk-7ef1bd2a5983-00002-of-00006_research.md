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
