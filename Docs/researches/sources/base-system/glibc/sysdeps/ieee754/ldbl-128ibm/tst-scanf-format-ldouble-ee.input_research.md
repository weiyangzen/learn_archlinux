# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/tst-scanf-format-ldouble-ee.input

Source group: `group-002746-c131c5d4811d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/t_expl.h`
- **Purpose:** Precomputed high-accuracy lookup table for `expl()` in `ldbl-128ibm`.
- **Important symbols/config:** `__expl_table`, index macros `T_EXPL_ARG1`, `T_EXPL_ARG2`, `T_EXPL_RES1`, `T_EXPL_RES2`; comment-defined segment params `B=89,S=256` and `B=65,S=32768`.
- **Numerical contract:** For bounded integer `i`, table entries are arranged so `expl(arg_hi + arg_lo + r) == res[i]` with very small residual bounds (`|s| <= 2^-54`, `|r| <= 2^-212`) and exact-style result entries (low mantissa bits cleared per comment).
- **Dependencies/integration:** Consumed by `expl` implementation for argument decomposition + reconstruction with controlled error in double-double long double.
- **Risks:** Macro offset coupling is fragile; any reordering/count change can silently break indexing. Constants are hand-generated/static, so regeneration drift is a key maintenance risk.
- **Study notes:** Treat as algorithm data, not editable logic; verify against generator tooling when auditing numeric regressions.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/t_sincosl.c`
- **Purpose:** Table data for quad-precision-style `sinl/cosl/sincosl` kernels on `ldbl-128ibm`.
- **Important symbols/config:** `const long double __sincosl_table[]`; for each grid point `x = 0.1484375 + n/128` (`n=0..82`), stores `cos_hi`, `cos_tail`, `sin_hi`, `sin_tail`.
- **Precision design:** Comments state first ~113 bits plus at least ~113 extra bits (tail) for each trig value; computed with GMP.
- **Dependencies/integration:** Used by range-reduced trig paths near/through the `pi/4` crossover region where table-driven reconstruction is numerically safer.
- **Risks:** Data corruption or truncation gives subtle ULP/sign issues; table format order (cos pair then sin pair) must match consumer expectations exactly.
- **Study notes:** Hex-float literals with explicit tail terms make this reproducible/auditable; compare with generator output for changes.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/test-canonical-ldbl-128ibm.c`
- **Purpose:** Validates `iscanonical` and `canonicalizel` behavior for IBM double-double long double encodings.
- **Important symbols/config:** `struct test { double hi, lo; bool canonical; }`, `tests[]`, `ldbl_pack`, `iscanonical`, `canonicalizel`.
- **Coverage:** NaNs (quiet/signaling), infinities, signed zero combinations, normal/subnormal boundaries, and hi/lo magnitude constraints expected for canonical encoding.
- **Dependencies/integration:** Uses `<math_ldbl.h>` (`ldbl_pack`) and glibc test harness (`../test-skeleton.c`); directly exercises math ABI invariants for `ldbl-128ibm`.
- **Risks:** Assumes exact `canonicalizel` contract (return semantics and destination unchanged on non-canonical input); NaN handling portability is implementation-specific.
- **Study notes:** Good reference for canonical boundary rules in this format; useful when changing pack/unpack or classification paths.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/test-fmodl-ldbl-128ibm.c`
- **Purpose:** Targeted regression wrapper for `fmodl` equal-value behavior (bug 19602).
- **Important symbols/config:** `#define FUNC fmodl`, `#define SETUP`, then includes shared test body.
- **Dependencies/integration:** Delegates all logic to `test-fmodrem-ldbl-128ibm.c`; keeps per-function test entry tiny and consistent.
- **Risks:** Macro-driven include pattern is concise but easy to misuse if `FUNC/SETUP` contract changes.
- **Study notes:** Pattern repeated for related functions (`remainderl`, `remquol`) to avoid duplication.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/test-fmodrem-ldbl-128ibm.c`
- **Purpose:** Shared harness for `%`-style remainder-family tests on equal values and signed-zero results.
- **Important symbols/config:** `FUNC` macro contract; `SETUP` hook; `union u { long double ld; double d[2]; }`; volatile fixtures `p1/p2/m1/m2`.
- **Behavior checked:** `FUNC(x,y)` equals expected numeric value and expected zero sign (`copysignl` check), across sign and lo-word sign variants.
- **Dependencies/integration:** Used by multiple wrappers; includes `test-skeleton.c` and optionally uses `fenv` via wrapper-defined `SETUP`.
- **Risks:** Relies on `ldbl-128ibm` in-memory layout via `double[2]` packing and ordering; brittle outside this ABI.
- **Study notes:** Central place for bug-class regressions where equal magnitudes historically produced wrong signed-zero outcomes.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/test-remainderl-ldbl-128ibm.c`
- **Purpose:** Regression test wrapper for `remainderl` equal-value handling (bug 19677).
- **Important symbols/config:** `FUNC remainderl`, `SETUP fesetround(FE_DOWNWARD)`.
- **Dependencies/integration:** Reuses shared harness `test-fmodrem-ldbl-128ibm.c`; rounding mode setup ensures deterministic path for this function family.
- **Risks:** Depends on environment rounding mode control and correct restoration behavior in harness/test framework.
- **Study notes:** Shows bug-sensitive dependence on rounding mode for remainder-family semantics.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/test-remquol-ldbl-128ibm.c`
- **Purpose:** Regression wrapper for `remquol` equal-value behavior (bug 19677).
- **Important symbols/config:** `wrap_remquol` discards quotient via local `int quo`; `FUNC wrap_remquol`; `SETUP fesetround(FE_DOWNWARD)`.
- **Dependencies/integration:** Same shared harness as above; wrapper normalizes `remquol` signature to single-return form.
- **Risks:** Quotient bits are intentionally untested here; only remainder correctness/sign is covered.
- **Study notes:** Minimal adaptor pattern useful when reusing scalar-result test logic with multi-output libc APIs.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/test-totalorderl-ldbl-128ibm.c`
- **Purpose:** Tests `totalorderl` and `totalordermagl` with alternate low-part encodings for same high-part value.
- **Important symbols/config:** `struct test { hi, lo1, lo2; }`, `ldbl_pack`, bidirectional checks (`x<=y` and `y<=x` expected true).
- **Coverage:** NaN/sNaN sign variants, infinities with `±0` low, and finite numbers with low-part sign differences.
- **Dependencies/integration:** Uses `<math_ldbl.h>` packing helper and glibc test skeleton.
- **Risks:** Small vector set; focuses equivalence/symmetry rather than full total ordering lattice.
- **Study notes:** Useful for verifying that non-canonical low-part differences do not break total ordering predicates.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/tst-scanf-format-ldouble-a.input`
- **Purpose:** Data-driven scanf tests for `%La` (hex float, lowercase format char/input family).
- **Important symbols/config:** Colon-delimited cases encoding format string, input text, expected conversion count, expected consumed length, and expected normalized output (inferred from pattern).
- **Coverage:** Widths (`%1La`, `%2La`, ... `%50La`), assignment suppression (`%*La`), signs, `infinity`, `nan(payload)`, hex exponent forms, overflow/underflow edges, whitespace-prefixed inputs.
- **Dependencies/integration:** Consumed by generic scanf-format test driver (not shown) that interprets these records.
- **Risks:** Extremely dense golden file; tiny formatting mistakes can invalidate many cases. Hard to review manually.
- **Study notes:** Serves as exhaustive parser/rounding oracle for `ldbl-128ibm` hex-input behavior.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/tst-scanf-format-ldouble-aa.input`
- **Purpose:** Uppercase counterpart of `%La` dataset using `%LA` and uppercase lexical forms.
- **Important symbols/config:** Same record schema as `...-a.input`; tokens are uppercase (`INFINITY`, `NAN`, `0X...P...`).
- **Coverage:** Mirrors lowercase suite to verify case-insensitive/variant parsing rules and identical numeric normalization.
- **Dependencies/integration:** Same scanf-format harness pipeline; paired with lowercase file for cross-case parity.
- **Risks:** Duplication can drift; mismatched expected outputs between `a`/`aa` files would indicate parser inconsistency.
- **Study notes:** Good diff target when changing scanf tokenization/case-folding logic.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/tst-scanf-format-ldouble-e.input`
- **Purpose:** Data-driven scanf tests for `%Le` (decimal scientific notation, lowercase `e`).
- **Important symbols/config:** Same case-record schema; includes decimal extremes mapped to exact hex long-double outputs.
- **Coverage:** Decimal overflow/near-max, underflow/subnormal-ish boundaries, signed zero forms (`-0e+0`, `-.0e0`), NaN/inf spellings, width-limited parsing (`%1Le`..`%48Le`), whitespace variants.
- **Dependencies/integration:** Parsed by same generic scanner test framework.
- **Risks:** Decimal-to-binary golden results are sensitive to rounding and parser algorithm; regressions can be subtle.
- **Study notes:** High-value file for validating strto* / scanf conversion correctness under IBM double-double target format.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/tst-scanf-format-ldouble-ee.input`
- **Purpose:** Uppercase scientific-notation companion for `%LE`.
- **Important symbols/config:** Same schema; uppercase exponent/token lexemes (`E`, `INFINITY`, `NAN`).
- **Coverage:** Mirrors `...-e.input` with uppercase forms, preserving expected numeric outcomes and edge behavior.
- **Dependencies/integration:** Same data-driven scanf test harness.
- **Risks:** Large mirrored dataset can conceal copy/paste drift; parity with lowercase file is critical.
- **Study notes:** Useful for validating lexical case handling independently of numeric conversion core.

