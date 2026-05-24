# Research: sources/base-system/glibc/math/auto-libm-test-out-yn

Source group: `group-002455-bc466bd8f4d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/math/auto-libm-test-out-yn`
- **Purpose:** Auto-generated expected-results dataset for `yn` (Bessel Yₙ) libm tests across many inputs, orders, formats, and rounding modes.
- **Important symbols/configuration:** Record format is `= yn <rounding> <fp-format> <n> <x> : <expected> : <status>`. Rounding modes include `downward`, `tonearest`, `towardzero`, `upward`; formats include `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- **Dependencies:** Consumed by glibc’s math test harness/generators; assumes platform FP semantics, exception behavior, and errno behavior.
- **Integration role:** Serves as a golden baseline for regression detection in `yn` implementation and platform-specific long-double backends.
- **Risks:** High sensitivity to toolchain/ABI/libgcc differences; contains explicit expected failures (`xfail:ibm128-libgcc`). Regeneration drift can hide true regressions if not reviewed carefully.
- **Study notes:** Includes edge domains (tiny/subnormal/min values, huge magnitudes, overflow to infinities, sign-dependent behavior, errno/exception expectations). Useful for understanding cross-format rounding deltas and where behavior is “allowed” via `inexact-ok`/`errno-erange-ok`.

## `sources/base-system/glibc/math/basic-test.c`
- **Purpose:** Core sanity test for classification/comparison behavior (`isinf`, `isnan`, `issignaling`), NaN handling, epsilon sanity, and `HUGE_VAL*` behavior across float types.
- **Important symbols/configuration:** `TEST_FUNC` and `TEST_CONVERT` macro-generators; `SNAN_TESTS(FLOAT)` and `SNAN_TESTS_TYPE_CAST`; `errors` accumulator; `do_test()` entry with `test-skeleton.c`.
- **Dependencies:** `<math.h>`, `<float.h>`, `<math-tests.h>`, and glibc test skeleton infrastructure.
- **Integration role:** Broad baseline conformance check for IEEE-754-facing APIs and type-conversion semantics used by many libm components.
- **Risks:** Relies on compiler builtins for qNaN/sNaN and subtle signaling behavior; some architectures may differ in sNaN materialization or exception side effects.
- **Study notes:** Uses `volatile` and static storage for sNaN to avoid optimizer and representability issues; conversion tests intentionally validate that sNaN may quiet on cast.

## `sources/base-system/glibc/math/bug-nextafter.c`
- **Purpose:** Regression test for `nextafterf`, `nextafter`, `nextafterl` around overflow/underflow boundaries and sign-zero transitions.
- **Important symbols/configuration:** Checks `FE_OVERFLOW`/`FE_UNDERFLOW` via `fetestexcept`; gating with `EXCEPTION_TESTS(type)`; test values `FLT_MAX/MIN`, `DBL_MAX/MIN`, `LDBL_MAX/MIN`, ±`INFINITY`, signed zero.
- **Dependencies:** `<fenv.h>`, `<math.h>`, `<float.h>`, `<math-tests.h>`.
- **Integration role:** Verifies libm stepping-to-neighbor behavior and floating exception signaling contracts.
- **Risks:** Exception behavior can vary by platform/fenv implementation; fallback macro when exception macros are absent intentionally weakens checks.
- **Study notes:** Includes both magnitude edge transitions and direction-sensitive zero/subnormal checks; validates both value result and raised exception.

## `sources/base-system/glibc/math/bug-nexttoward.c`
- **Purpose:** Regression test mirroring `nextafter` coverage but for `nexttoward*` (direction argument is `long double`).
- **Important symbols/configuration:** Uses oversized `long double` direction targets (`tl`) to force cross-type overflow paths; same exception checks (`FE_OVERFLOW`, `FE_UNDERFLOW`, `EXCEPTION_TESTS`).
- **Dependencies:** Same core headers as `bug-nextafter.c`, plus type-crossing behavior of `nexttoward*`.
- **Integration role:** Guards precision- and type-conversion-specific edge logic in `nexttowardf`, `nexttoward`, `nexttowardl`.
- **Risks:** More sensitive than `nextafter` to long-double ABI/precision model differences; potential false failures on unusual long-double formats.
- **Study notes:** Good reference for validating direction-type semantics separately from destination-type stepping semantics.

## `sources/base-system/glibc/math/bug-tgmath1.c`
- **Purpose:** Compile/runtime check that `<tgmath.h>` macro dispatch picks functions returning the correct type size for real/complex arguments.
- **Important symbols/configuration:** `TEST(expr, res)` macro checks `sizeof(expr)` for `creal`, `cimag`, `fabs`, `carg` over `float/double/long double` and complex variants.
- **Dependencies:** `<tgmath.h>` macro overloading rules and complex literal support.
- **Integration role:** Ensures type-generic math selection remains standard-conformant across compiler/libc combinations.
- **Risks:** Primarily catches dispatch/type regressions, not numeric correctness; relies on compiler support for complex constants.
- **Study notes:** Minimal but high-signal test for tgmath signature mapping regressions.

## `sources/base-system/glibc/math/cabs_template.c`
- **Purpose:** Template implementation of complex absolute value (`cabs*`) for generated float variants.
- **Important symbols/configuration:** `M_DECL_FUNC(__cabs)`, `CFLOAT`, `FLOAT`, `M_SUF(__hypot)`, `declare_mgen_alias(__cabs, cabs)`.
- **Dependencies:** Template macro framework for multi-precision generation and underlying `hypot` implementation.
- **Integration role:** Shared source used to produce `cabsf`, `cabs`, `cabsl` (and possibly extended `_FloatN` variants depending on generation setup).
- **Risks:** Numerical corner-case behavior inherits from `hypot` backend; aliasing/mangling correctness depends on template macros.
- **Study notes:** Very thin wrapper by design; complexity is in generated macro environment and target `hypot`.

## `sources/base-system/glibc/math/carg_template.c`
- **Purpose:** Template implementation of complex argument (`carg*`) using `atan2(imag, real)`.
- **Important symbols/configuration:** `M_DECL_FUNC(__carg)`, `M_SUF(__atan2)`, `declare_mgen_alias(__carg, carg)`.
- **Dependencies:** Complex compiler extensions (`__real__`, `__imag__`) and `atan2` precision-specific backend.
- **Integration role:** Generator source for the precision-specific `carg` family.
- **Risks:** Branch-cut/sign-zero behavior depends on `atan2` semantics and platform FP quirks.
- **Study notes:** Correct argument order (`imag`, `real`) is the key semantic point.

## `sources/base-system/glibc/math/cimag_template.c`
- **Purpose:** Template implementation returning imaginary component of complex value.
- **Important symbols/configuration:** `M_DECL_FUNC(__cimag)`, direct `return __imag__ z;`, alias declaration to public `cimag`.
- **Dependencies:** Compiler support for `__imag__` and macro-based multi-type generation.
- **Integration role:** Canonical low-level implementation behind `cimag*` APIs.
- **Risks:** Low algorithmic risk; main risk is compiler/language-extension compatibility and ABI symbol wiring.
- **Study notes:** No math backend involvement; pure component extraction.

## `sources/base-system/glibc/math/compat_fromfp.h`
- **Purpose:** Shared helper logic for pre-C23 `fromfp`-style float-to-integer rounding/conversion with configurable signedness and inexact behavior.
- **Important symbols/configuration:** Include-time contract macros `UNSIGNED`, `INEXACT`, `RET_TYPE`; helper functions `fromfp_max_exponent`, `fromfp_round`, `fromfp_overflowed`, `fromfp_domain_error`, `fromfp_round_and_return`.
- **Dependencies:** `<fenv.h>`, `<errno.h>`, `<math.h>`, `<math-barriers.h>`, integer width macros (`INTMAX_WIDTH`).
- **Integration role:** Centralizes range/rounding/error-policy mechanics used by multiple concrete conversion entry points.
- **Risks:** Heavy macro-parameterization can cause subtle misconfiguration bugs; width-edge cases (`INTMAX_WIDTH`, shifting) must stay consistent with includer assumptions.
- **Study notes:** Explicitly defines behavior for unknown rounding mode as truncation, and saturates on domain error while raising `FE_INVALID` + `EDOM`.

## `sources/base-system/glibc/math/complex.h`
- **Purpose:** Public glibc `<complex.h>` header implementing C99/C11/C23 complex APIs, macros, and declarations across standard and IEC 60559 extended float types.
- **Important symbols/configuration:** `complex`, `I`, `_Complex_I`, `CMPLX/CMPLXF/CMPLXL` and `CMPLXF*` variants, internal declaration macros `__MATHCALL/__MATHDECL`, long-double redirect logic (`__LDBL_COMPAT`, `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI`).
- **Dependencies:** `bits/mathdef.h`, `bits/floatn.h`, `bits/cmathcalls.h`, compiler feature checks (`__GNUC_PREREQ`, clang prereq), glibc feature macros (`__GLIBC_USE`).
- **Integration role:** API surface and declaration generator for complex math functions (`float`, `double`, `long double`, and optional `_FloatN/_FloatNx` families).
- **Risks:** Macro complexity and ABI redirection paths are error-prone; behavior differs by architecture/toolchain feature macros, so portability regressions can be subtle.
- **Study notes:** Header is largely declaration/meta-programming infrastructure; real implementations live elsewhere, but this file controls symbol names, overload families, and ABI routing.

