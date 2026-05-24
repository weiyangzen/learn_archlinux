# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/tst-scanf-format-ldouble-ff.input

Source group: `group-002747-b37b32bbdc34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/tst-scanf-format-ldouble-f.input`
- **Purpose:** Data-driven test vectors for `scanf` `%Lf` parsing on IBM `long double` (double-double), focused on decimal-style float text.
- **Important symbols/configuration:** Uses patterns like `%Lf` and `%*Lf`; width variants (`%1Lf`, `%2Lf`, `%3Lf`, `%295Lf`, `%340Lf`); inputs cover `infinity`, `nan(...)`, signed zero, subnormal-scale values, and near-max finite values.
- **Format structure (inferred):** `format:input:expected_assign_count:expected_chars:expected_canonical_value:` (canonical value omitted for suppressed assignment or failed conversion cases).
- **Dependencies:** Consumed by glibc’s scanf-format test harness for IBM128 long double.
- **Integration role:** Defines correctness/compatibility envelope for tokenization, width handling, sign handling, whitespace skipping, and conversion result normalization.
- **Risks:** Very brittle to parser behavior changes (especially width+whitespace counting); huge literals are hard to maintain manually; implicit schema knowledge lives outside this file.
- **Study notes:** The `295` vs `340` width sets are key for truncation/rounding boundary behavior on very long numeric tokens.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/tst-scanf-format-ldouble-ff.input`
- **Purpose:** Same class of tests as above, but for `%LF` and uppercase textual forms.
- **Important symbols/configuration:** `%LF`, `%*LF`, width variants (`1/2/3/295/340`), uppercase `INFINITY`/`NAN(...)` and mixed-sign forms.
- **Dependencies:** Same scanf-format harness and IBM128 conversion path.
- **Integration role:** Verifies case-insensitive keyword handling and `%F` behavior compatibility alongside the `%f` family.
- **Risks:** Duplicated corpus versus `...-f.input` can drift; subtle expected-char differences can be mis-edited.
- **Study notes:** Canonical expected outputs remain lowercase-style hex/`inf`/`nan`, so this file checks normalization, not output-style mirroring.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/tst-scanf-format-ldouble-g.input`
- **Purpose:** Test vectors for `%Lg` parsing, including hex-float input and precision-width truncation effects.
- **Important symbols/configuration:** `%Lg`, `%*Lg`, width sweeps (`1,2,3,4,5,6,33,50`), hex forms (`0x...p...`), exponent forms with and without `+`, NaN payloads, infinities, and leading-whitespace variants.
- **Dependencies:** Same scanf-format harness; relies on `strtold`-style grammar support for float input.
- **Integration role:** Exercises where field width cuts tokens mid-number and changes parsed value, plus rounding behavior under truncated mantissa/exponent text.
- **Risks:** High cognitive load: many expectations depend on exact cutoff position; easy to introduce off-by-one in expected char count.
- **Study notes:** `%33Lg` cases are especially informative for exponent truncation behavior and partial-token acceptance.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/tst-scanf-format-ldouble-gg.input`
- **Purpose:** Uppercase counterpart to `...-g.input` for `%LG` and uppercase hex/keyword spellings.
- **Important symbols/configuration:** `%LG`, `%*LG`, uppercase literals (`0X...P...`, `INFINITY`, `NAN`), same width sweeps and whitespace-prefixed scenarios.
- **Dependencies:** Same harness and IBM128 parser path.
- **Integration role:** Confirms `%G`-family acceptance of uppercase numeric syntax and consistent canonical numeric result mapping.
- **Risks:** Large duplicated matrix with case-only differences is maintenance-heavy.
- **Study notes:** Useful for spotting regressions where lexer/parser mistakenly treats case variants differently in hex exponent or NaN/infinity tokens.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/tst-strtold-ldbl-128ibm.c`
- **Purpose:** Regression test for bug 14551: IBM128 `strtold` overflow should produce infinities with correct FP exceptions and `errno`.
- **Important symbols/configuration:** `test_strtold_value`, `do_test`, `FE_OVERFLOW | FE_INEXACT`, `ERANGE`, and `TEST_FUNCTION` + `test-skeleton.c`.
- **Dependencies:** `strtold`, `fenv` (`feclearexcept`, `fetestexcept`), `errno`, and IBM128 layout assumptions via `union { long double ld; double d[2]; }`.
- **Integration role:** Validates both numeric result and side effects (exception flags + `errno`), not just conversion value.
- **Risks:** Exact comparison on split-double representation is ABI/layout-specific; relies on deterministic exception semantics from libc+platform.
- **Study notes:** Test vectors are just beyond max finite (`0x1.fffffffffffff8p+1023`, etc.), intentionally targeting overflow boundary behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/x2y2m1l.c`
- **Purpose:** Compute `x^2 + y^2 - 1` with reduced cancellation error for IBM128 long double.
- **Important symbols/configuration:** `__x2y2m1l`, `add_split` (Dekker-style exact sum split), `mul_split`, magnitude `qsort`, `SET_RESTORE_ROUND (FE_TONEAREST)`, `union ibm_extended_long_double`.
- **Dependencies:** `math_private.h`/`fenv_private.h`/`mul_split.h`, `qsort`, and IEEE behavior under round-to-nearest.
- **Integration role:** Numerical kernel utility for long-double math paths needing stable evaluation near cancellation (`x^2 + y^2 ≈ 1`).
- **Risks:** Preconditions are documented but not enforced at runtime; behavior can degrade if caller violates domain assumptions or if rounding-mode handling changes.
- **Study notes:** Algorithm builds 13 double terms (split products + `-1`), repeatedly reorders by magnitude, then accumulates to long double; this is a structured error-control strategy rather than naive polynomial evaluation.

