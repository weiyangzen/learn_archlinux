# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-skeleton-ldouble.c

Source group: `group-002754-cf1ecec24bb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/t_sincosl.c`
- **Purpose:** Static lookup table for extended-precision `sinl/cosl` range-reduction support on `ldbl-96`.
- **Key symbols/config:** `const long double __sincosl_table[]`; each `n` entry is 4 values: `cos_hi`, `cos_lo`, `sin_hi`, `sin_lo` for `x = 0.1484375 + n/128`, `n=0..82` (up to just above `pi/4`).
- **Dependencies/integration:** Consumed by ldbl-96 trig code paths (not shown here); generation recipe is embedded MPFR C snippet.
- **Risks/study notes:** Table is hand-embedded numeric data, so regeneration/audit discipline matters; format assumptions (ordering/stride=4) must stay consistent with consumers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/test-canonical-ldbl-96.c`
- **Purpose:** Validates `iscanonical` and `canonicalizel` behavior for 96-bit long double bit patterns.
- **Key symbols/config:** `struct test`, `tests[]`, `M68K_VARIANT (LDBL_MIN_EXP == -16382)`, `SET_LDOUBLE_WORDS`.
- **Dependencies/integration:** Uses `math_ldbl.h` bit constructors and `test-skeleton.c` harness; checks value semantics including NaN canonicalization (`!issignaling`).
- **Risks/study notes:** Behavior differs by variant (m68k-like vs others); this is bit-exact ABI-sensitive coverage for pseudo-denorm/unnormal encodings.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/test-sinl-pseudo.c`
- **Purpose:** Regression test for bug 25487: `sinl` must not stack-overflow on pseudo-zero/unnormal ldbl-96 inputs.
- **Key symbols/config:** Loop over 64 significand patterns; builds abnormal encodings with `SET_LDOUBLE_WORDS (exp=0x4141, sig=...)`.
- **Dependencies/integration:** Uses `support/test-driver.c`; only asserts “no crash/overflow” (not numerical correctness).
- **Risks/study notes:** Minimal oracle by design; catches catastrophic control-flow failures, not subtle wrong-result cases.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/test-totalorderl-ldbl-96.c`
- **Purpose:** Tests `totalorderl`/`totalordermagl` handling for ldbl-96 NaN/Inf encodings.
- **Key symbols/config:** `tests[]` mantissa patterns; active only when `LDBL_MIN_EXP == -16382`.
- **Dependencies/integration:** Uses `SET_LDOUBLE_WORDS` to toggle explicit integer-bit (`high` mantissa bit) while keeping exponent at `0x7fff`/`0xffff`.
- **Risks/study notes:** Verifies equivalence when that bit should be ignored for Inf/NaN (M68K variant); ABI-format-specific invariant.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-a.input`
- **Purpose:** Data-driven scanf tests for `%La` (hex float, lowercase format char).
- **Key symbols/config:** Colon-delimited cases covering normal, overflow/underflow, signed zero, infinities, NaNs with payload, width limits (`%1La`, `%2La`, … `%37La`), assignment suppression (`%*`), and leading whitespace.
- **Dependencies/integration:** Consumed by scanf format skeleton tests; expected outputs normalized to canonical hex (`0x...p...`) strings.
- **Risks/study notes:** Very sensitive to parser edge behavior (chars consumed, assignment count, prefix handling).

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-aa.input`
- **Purpose:** Uppercase counterpart for `%LA` paths.
- **Key symbols/config:** Same scenario matrix as `-a.input`, but uppercase tokens (`0X`, `P`, `NAN`, `INFINITY`).
- **Dependencies/integration:** Ensures case-insensitive scanning correctness while preserving canonical output expectations.
- **Risks/study notes:** Guards regressions in token-case handling distinct from numeric conversion core.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-e.input`
- **Purpose:** Data vectors for `%Le` decimal-exponent scanning.
- **Key symbols/config:** Stresses huge/small exponents near ldbl-96 limits, optional sign/exponent forms, width truncation behavior, NaN/Inf, signed zero.
- **Dependencies/integration:** Same skeleton harness; verifies conversion to exact expected hex floating outputs.
- **Risks/study notes:** Decimal-to-binary rounding at boundaries is fragile; also validates tokenization length semantics.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ee.input`
- **Purpose:** Uppercase `%LE` variant of decimal-exponent scanf tests.
- **Key symbols/config:** Mirrors `-e.input` with uppercase `E`, `NAN`, `INFINITY`; includes whitespace and width-limited parses.
- **Dependencies/integration:** Confirms scanner accepts uppercase forms without changing numeric results/consumption rules.
- **Risks/study notes:** Prevents case-path divergence bugs in lexer/parser stages.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-g.input`
- **Purpose:** `%Lg` general-format scanf vectors (lowercase).
- **Key symbols/config:** Mixed decimal/hex-like forms, special values, width controls, suppression, sign/whitespace variants.
- **Dependencies/integration:** Reuses shared scanf skeleton to validate both parse acceptance and normalized value output.
- **Risks/study notes:** `%g` path combines multiple grammar branches, so it is a high-regression surface.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-gg.input`
- **Purpose:** Uppercase `%LG` general-format counterpart.
- **Key symbols/config:** Same matrix as `-g.input` with uppercase lexical forms.
- **Dependencies/integration:** Ensures parity between lowercase/uppercase scanner entry points.
- **Risks/study notes:** Important for format-char dispatch and case-normalization correctness.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-skeleton-ldouble.c`
- **Purpose:** ldbl-96 specialization layer for generic scanf real-format tests.
- **Key symbols/config:** `typedef long double type_t;` and `compare_real` using `ieee_long_double_shape_type` bitwise field equality (`lsw/msw/sign_exponent`).
- **Dependencies/integration:** Includes `tst-scanf-format-real.h` plus generic `tst-scanf-format-skeleton.c`; this binds shared logic to exact ldbl-96 representation checks.
- **Risks/study notes:** Bitwise compare intentionally avoids semantic compare pitfalls (NaN/sign-zero), but is format-layout dependent.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/x2y2m1.c`
- **Purpose:** Double-precision entry point for stable computation of `x^2 + y^2 - 1`.
- **Key symbols/config:** `__x2y2m1`; conditional on `FLT_EVAL_METHOD`.
- **Dependencies/integration:** If `FLT_EVAL_METHOD==0`, reuses dbl-64 implementation directly; otherwise delegates to `__x2y2m1l` then casts to `double`.
- **Risks/study notes:** Precision/behavior differs by evaluation method path; cast-down path relies on long-double routine correctness and rounding.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/x2y2m1l.c`
- **Purpose:** Numerically robust ldbl-96 implementation of `x^2 + y^2 - 1` avoiding catastrophic cancellation.
- **Key symbols/config:** `add_split` (Dekker exact sum split), `compare` (abs-value sort for `qsort`), `__x2y2m1l`, `mul_splitl`, `SET_RESTORE_ROUNDL(FE_TONEAREST)`.
- **Dependencies/integration:** Uses `math_private.h`, `fenv_private.h`, `mul_splitl.h`, and `qsort`; likely used by transcendental/geometry helpers needing stable near-1 residuals.
- **Risks/study notes:** Algorithm assumes constrained input range documented in comments; repeated `qsort` adds overhead but improves error control; rounding-mode control is critical to proof assumptions.

