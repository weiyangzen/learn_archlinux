### `sources/base-system/glibc/math/libm-test-compat_ufromfp.inc` (chunk `00003-of-00004`)

**Purpose (from this chunk)**
- This chunk is a large compatibility test matrix for `ufromfp`, focused on rounding and representability boundaries.
- It validates unsigned conversion results across rounding modes and bit-width limits, especially at tie/near-tie fractional values.

**Important symbols / configuration**
- `TEST_fiu_U(ufromfp, x, rounding_mode, width, expected, flags)` appears to encode each test case.
- Rounding mode constants used heavily: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Compile-time gating by precision: `#if MANT_DIG >= 53`, `>= 64`, `>= 113` to specialize for binary64/binary80+ precision cases.
- Result/behavior flags: `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- `IGNORE` marks cases where numeric result is not asserted (typically invalid/overflow cases).
- Uses `UINT_MAX` as an extreme width parameter.

**Dependencies**
- Depends on libm test harness macros and exception/errno checking framework.
- Depends on floating-point mode constants and platform precision macro `MANT_DIG`.
- Depends on C integer constants/types (`UINT_MAX`, `...LL` literals).

**Integration role**
- Acts as a generated/shared include fragment feeding the glibc math test runner for `ufromfp`.
- Ensures behavior consistency across architectures and long-double formats by conditioning tests on mantissa size.
- Covers compatibility semantics (errno + floating exceptions) in addition to numeric rounding.

**Observed risk areas**
- Very high-volume table: easy to introduce copy/paste or off-by-one expectation mistakes.
- Precision-conditional branches (`MANT_DIG`) can hide architecture-specific regressions if not tested on all targets.
- Tight dependence on exact exception/errno semantics can fail under non-default FP environment/toolchain quirks.
- Boundary-heavy values (`...7fffff...`, `...8p0`, `...800000...`) are fragile and should remain synchronized with spec/implementation changes.

**Study notes**
- The dataset systematically probes:
  - around half-way boundaries (`.7fff...`, `.8`, `.8000...`) to distinguish nearest/tie behavior;
  - small integer transitions (1/2/3/4) and larger thresholds (e.g., `0x100000`, `0x80000000`, `0x100000000`);
  - width cutoffs where overflow validity flips by rounding mode.
- A practical reading model for each row: “for value `x`, with rounding mode `r`, and target width `w`, assert either expected integer or invalid+`EDOM`.”
- This chunk ends mid-section (“overflow depends on rounding mode”), so final overflow cases continue in the next chunk.
