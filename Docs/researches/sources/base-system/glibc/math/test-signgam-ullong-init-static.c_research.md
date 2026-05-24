# Research: sources/base-system/glibc/math/test-signgam-ullong-init-static.c

Source group: `group-002463-642385c0449c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/math/test-narrowing-trap.c`
- **Purpose:** Verifies narrowing `fdiv(0.0, 0.0)` raises `SIGFPE` when `FE_INVALID` trap is enabled.
- **Key symbols/config:** `EXCEPTION_ENABLE_SUPPORTED`, `feenableexcept(FE_INVALID)`, `fdiv`, `xfork/xwaitpid`, `WTERMSIG==SIGFPE`.
- **Dependencies/integration:** Uses glibc test harness (`support/check.h`, `support/test-driver.c`) and C23 narrowing macro behavior from `<tgmath.h>`.
- **Risks/study notes:** Platform-dependent trap support; returns UNSUPPORTED when `FE_INVALID`/trap enable is unavailable.

### `sources/base-system/glibc/math/test-nearbyint-except-2.c`
- **Purpose:** Regression test (bug 19228): `nearbyint*` must not disable `FE_INEXACT` traps.
- **Key symbols/config:** `TEST_FUNC` macro for float/double/long double, `feenableexcept`, `fegetexcept`.
- **Dependencies/integration:** Uses raw stdio + `../test-skeleton.c`; relies on runtime trap control.
- **Risks/study notes:** If `feenableexcept(FE_INEXACT)` unsupported, exits with code `77` (skip).

### `sources/base-system/glibc/math/test-nearbyint-except.c`
- **Purpose:** Regression test (bug 15491): `nearbyint*` must not clear pre-raised exceptions and must preserve sNaN invalid signaling.
- **Key symbols/config:** `EXCEPTION_TESTS`, `SNAN_TESTS`, `feraiseexcept`, `fetestexcept`, `__builtin_nans`.
- **Dependencies/integration:** Uses `math-tests.h` feature probes and `test-skeleton`.
- **Risks/study notes:** Test adapts per type support; returns `77` if no exception testing supported.

### `sources/base-system/glibc/math/test-powl.c`
- **Purpose:** Targeted correctness check for `powl` on `LDBL_MANT_DIG==64`.
- **Key symbols/config:** Crafts `long double` bit pattern via `union ieee854_long_double`; checks `powl(1e-20,1.5)≈1e-30`.
- **Dependencies/integration:** `<ieee754.h>` layout-dependent.
- **Risks/study notes:** Highly ABI/format-specific; only active on one long-double format.

### `sources/base-system/glibc/math/test-signgam-main.c`
- **Purpose:** Confirms ISO C `lgamma*` calls do **not** modify global `signgam`.
- **Key symbols/config:** Parameterized by `TYPE` and `DO_INIT`; `RUN_TESTS(lgammaf/lgamma/lgammal)`.
- **Dependencies/integration:** Include-driven template used by multiple instantiation files.
- **Risks/study notes:** Sensitive to symbol resolution of `signgam` definition/initialization model.

### `sources/base-system/glibc/math/test-signgam-uchar-init-static.c`
- **Purpose:** Static-wrapper TU for unsigned-char initialized-signgam variant.
- **Key symbols/config:** Includes `test-signgam-uchar-init.c`.
- **Dependencies/integration:** Build-system granularity file for separate linkage mode.
- **Risks/study notes:** No logic; behavior inherited from included file.

### `sources/base-system/glibc/math/test-signgam-uchar-init.c`
- **Purpose:** Instantiates signgam test with `TYPE unsigned char`, initialized global.
- **Key symbols/config:** `#define TYPE unsigned char`, `#define DO_INIT 1`.
- **Dependencies/integration:** Includes `test-signgam-main.c`.
- **Risks/study notes:** Tiny `TYPE` stresses non-`int` signgam symbol semantics.

### `sources/base-system/glibc/math/test-signgam-uchar-static.c`
- **Purpose:** Static-wrapper TU for unsigned-char non-init variant.
- **Key symbols/config:** Includes `test-signgam-uchar.c`.
- **Dependencies/integration:** Build artifact splitter.
- **Risks/study notes:** No independent logic.

### `sources/base-system/glibc/math/test-signgam-uchar.c`
- **Purpose:** Instantiates signgam test with `TYPE unsigned char`, uninitialized global.
- **Key symbols/config:** `DO_INIT 0`.
- **Dependencies/integration:** Includes shared main template.
- **Risks/study notes:** Exercises tentative-definition style for `signgam`.

### `sources/base-system/glibc/math/test-signgam-uint-init-static.c`
- **Purpose:** Static wrapper for unsigned-int initialized variant.
- **Key symbols/config:** Includes `test-signgam-uint-init.c`.
- **Dependencies/integration:** Build/link separation helper.
- **Risks/study notes:** No standalone test logic.

### `sources/base-system/glibc/math/test-signgam-uint-init.c`
- **Purpose:** Instantiates signgam test with `TYPE unsigned int`, initialized.
- **Key symbols/config:** `TYPE unsigned int`, `DO_INIT 1`.
- **Dependencies/integration:** Includes common test body.
- **Risks/study notes:** Confirms ABI independence from expected `int signgam`.

### `sources/base-system/glibc/math/test-signgam-uint-static.c`
- **Purpose:** Static wrapper for unsigned-int uninitialized variant.
- **Key symbols/config:** Includes `test-signgam-uint.c`.
- **Dependencies/integration:** Build helper.
- **Risks/study notes:** No own logic.

### `sources/base-system/glibc/math/test-signgam-uint.c`
- **Purpose:** Instantiates signgam test with `TYPE unsigned int`, uninitialized.
- **Key symbols/config:** `DO_INIT 0`.
- **Dependencies/integration:** Includes `test-signgam-main.c`.
- **Risks/study notes:** Linkage/initialization behavior coverage.

### `sources/base-system/glibc/math/test-signgam-ullong-init-static.c`
- **Purpose:** Static wrapper for unsigned-long-long initialized variant.
- **Key symbols/config:** Includes `test-signgam-ullong-init.c`.
- **Dependencies/integration:** Build splitter file.
- **Risks/study notes:** No internal behavior.

### `sources/base-system/glibc/math/test-signgam-ullong-init.c`
- **Purpose:** Instantiates signgam test with `TYPE unsigned long long`, initialized.
- **Key symbols/config:** `DO_INIT 1`.
- **Dependencies/integration:** Includes common main template.
- **Risks/study notes:** Further type-compatibility stress for `signgam`.

### `sources/base-system/glibc/math/test-signgam-ullong-static.c`
- **Purpose:** Static wrapper for unsigned-long-long uninitialized variant.
- **Key symbols/config:** Includes `test-signgam-ullong.c`.
- **Dependencies/integration:** Build-only role.
- **Risks/study notes:** No standalone behavior.

### `sources/base-system/glibc/math/test-signgam-ullong.c`
- **Purpose:** Instantiates signgam test with `TYPE unsigned long long`, uninitialized.
- **Key symbols/config:** `DO_INIT 0`.
- **Dependencies/integration:** Includes `test-signgam-main.c`.
- **Risks/study notes:** Confirms functions don't touch external `signgam` regardless of type.

### `sources/base-system/glibc/math/test-snan.c`
- **Purpose:** Validates classification/predicate functions on sNaN/qNaN without unexpected traps.
- **Key symbols/config:** `CHECK` macro enables all exceptions, catches `SIGFPE` via `sigsetjmp`; `issignaling/isnan/isinf/isfinite/isnormal/fpclassify`.
- **Dependencies/integration:** Needs compiler support `__SUPPORT_SNAN__`; uses `math-tests.h` macros.
- **Risks/study notes:** Very sensitive to compiler optimizations and platform FP trap semantics; volatile/static choices are deliberate.

### `sources/base-system/glibc/math/test-tgmath-int.c`
- **Purpose:** Compile/runtime type-size sanity for tgmath with integer inputs.
- **Key symbols/config:** `CHECK_RET_CONST_*` on `sin/pow/fma` calls.
- **Dependencies/integration:** Tests `<tgmath.h>` dispatch to double-family with int args.
- **Risks/study notes:** Size-based checks assume ABI-consistent `sizeof(type)` mapping.

### `sources/base-system/glibc/math/test-tgmath-ret.c`
- **Purpose:** Verifies return types of tgmath macros for fixed-return functions (`ilogb/lrint/...`).
- **Key symbols/config:** Generated `check_return_*` via macros; clang diagnostic suppression.
- **Dependencies/integration:** Uses `<tgmath.h>` and `test-skeleton`.
- **Risks/study notes:** Primarily compile-time ABI/type routing test, not numeric correctness.

### `sources/base-system/glibc/math/test-tgmath.c`
- **Purpose:** Deep dispatch test ensuring tgmath chooses correct real/complex and precision-specific symbols.
- **Key symbols/config:** Massive include-recursion pattern with `HAVE_MAIN`; counters `count_*`/`count_c*`; expected call counts `NCALLS`, `NCCALLS`.
- **Dependencies/integration:** Relies on macro-generated stub implementations for `f`, default, `l` variants.
- **Risks/study notes:** Maintenance-heavy due to huge function surface; call-count mismatches catch subtle routing regressions.

### `sources/base-system/glibc/math/test-tgmath2.c`
- **Purpose:** Exhaustive matrix testing of tgmath argument-type combinations and selected function dispatch.
- **Key symbols/config:** `TEST/TEST2/TEST_TYPE_ONLY`, `counts[Tlast][C_last]`, combinator macros (`BINARY_TEST`, `BINARY_CTEST`).
- **Dependencies/integration:** Similar include-recursion with per-type stub functions.
- **Risks/study notes:** Complex macro metaprogramming; brittle to feature additions unless matrices are updated.

### `sources/base-system/glibc/math/test-trunc-except-2.c`
- **Purpose:** Ensures `trunc*` does not disable `FE_INEXACT` traps.
- **Key symbols/config:** Same pattern as nearbyint test with `feenableexcept`, `fegetexcept`.
- **Dependencies/integration:** Uses `support/test-driver.c`.
- **Risks/study notes:** Skip behavior when trap enabling unsupported.

### `sources/base-system/glibc/math/tgmath.h`
- **Purpose:** Core implementation of C type-generic math macros for glibc, including C23/IEC 60559 extensions.
- **Key symbols/config:** Major gates: `__HAVE_BUILTIN_TGMATH`, `__HAVE_BUILTIN_TGMATH_C23`, `__GLIBC_USE(...)`; dispatch helpers `__TGMATH_*`; function macro definitions (`cos`, `pow`, `fma`, narrowing macros like `fadd/f32add/...`).
- **Dependencies/integration:** Depends on `<math.h>`, `<complex.h>`, `<bits/floatn.h>`, compiler builtins, and glibc feature macros.
- **Risks/study notes:** High complexity from compiler-version and type-availability branching; subtle correctness risks around `_FloatN/_FloatNx` + integer argument C23 semantics.

### `sources/base-system/glibc/math/tst-CMPLX.c`
- **Purpose:** Verifies `CMPLXF/CMPLX/CMPLXL` produce correct complex result types for mixed real/imag literal types.
- **Key symbols/config:** `T` and `C` macros compare `sizeof`.
- **Dependencies/integration:** `<complex.h>` macro behavior test.
- **Risks/study notes:** Type-only check; doesn’t validate value/sign semantics.

### `sources/base-system/glibc/math/tst-CMPLX2.c`
- **Purpose:** Validates `CMPLX*` value semantics including signed zero, NaN, Inf propagation.
- **Key symbols/config:** `COMPARE_BODY`, `VERIFY`, `ALL_CHECKS`; compares runtime and static init paths.
- **Dependencies/integration:** Builtins `copysign`, `isnan`, `nan/inf`.
- **Risks/study notes:** Good edge-case coverage for sign/NaN behavior in constructors.

### `sources/base-system/glibc/math/tst-definitions.c`
- **Purpose:** Checks standard-mandated validity ranges for `FP_ILOGB0`/`FP_ILOGBNAN`.
- **Key symbols/config:** Compares against `INT_MIN`, `-INT_MAX`, `INT_MAX`.
- **Dependencies/integration:** Sanity test for macro definitions from `<math.h>`.
- **Risks/study notes:** One typo in output string (`FP_ILOBNAN`) is cosmetic only.

### `sources/base-system/glibc/math/w_acos_compat.c`
- **Purpose:** SVID-compat wrapper for `acos` with legacy error signaling.
- **Key symbols/config:** On `|x|>1` and non-IEEE mode: raises `FE_INVALID`, calls `__kernel_standard(...,1)`.
- **Dependencies/integration:** Uses `math-svid-compat.h`, `__ieee754_acos`, alias macro.
- **Risks/study notes:** Behavior depends on `_LIB_VERSION`; distinct from modern errno-only template wrappers.

### `sources/base-system/glibc/math/w_acos_template.c`
- **Purpose:** Generic modern wrapper setting `errno=EDOM` for `acos` domain error.
- **Key symbols/config:** `__USE_WRAPPER_TEMPLATE`, `M_DECL_FUNC`, `M_FABS`, `M_SUF(__ieee754_acos)`.
- **Dependencies/integration:** Instantiated per FP type via `math-type-macros-*.h`.
- **Risks/study notes:** No explicit fenv raise; leaves IEEE core to manage FP flags.

### `sources/base-system/glibc/math/w_acosf_compat.c`
- **Purpose:** Float SVID-compat `acosf` wrapper for old ABI versions.
- **Key symbols/config:** `SHLIB_COMPAT(...GLIBC_2_0, GLIBC_2_43)`, error code `101`.
- **Dependencies/integration:** `compat_symbol` / `libm_alias_float` gating.
- **Risks/study notes:** Dual-path symbol exposure (`NO_COMPAT_NEEDED`) can complicate version maps.

### `sources/base-system/glibc/math/w_acosh_compat.c`
- **Purpose:** SVID-compat `acosh` wrapper.
- **Key symbols/config:** If `x<1` (non-IEEE mode) -> `__kernel_standard(...,29)`.
- **Dependencies/integration:** links to `__ieee754_acosh`.
- **Risks/study notes:** No errno set directly; legacy handler decides behavior.

### `sources/base-system/glibc/math/w_acosh_template.c`
- **Purpose:** Modern template wrapper setting `EDOM` for `acosh(x<1)`.
- **Key symbols/config:** `isless(x,1)`, `M_SUF(__ieee754_acosh)`.
- **Dependencies/integration:** Per-type instantiation template.
- **Risks/study notes:** Expected consistent behavior across float families via macro config.

### `sources/base-system/glibc/math/w_acoshf_compat.c`
- **Purpose:** Float SVID-compat `acoshf` wrapper for older symbol versions.
- **Key symbols/config:** `__kernel_standard_f(...,129)`.
- **Dependencies/integration:** `compat_symbol` export at `GLIBC_2_0`.
- **Risks/study notes:** Compatibility-only path; modern users normally hit non-compat wrappers.

### `sources/base-system/glibc/math/w_acoshl_compat.c`
- **Purpose:** Long-double SVID-compat `acoshl` wrapper.
- **Key symbols/config:** calls `__kernel_standard_l(...,229)` for `x<1`.
- **Dependencies/integration:** `libm_alias_ldouble`.
- **Risks/study notes:** Alias line uses `__acosh` (not `__acoshl`) intentionally via macro scheme, but naming is easy to misread.

### `sources/base-system/glibc/math/w_acosl_compat.c`
- **Purpose:** Long-double SVID-compat `acosl` wrapper.
- **Key symbols/config:** checks `fabsl(x)>1`, raises `FE_INVALID`, code `201`.
- **Dependencies/integration:** `__ieee754_acosl`, compat infra.
- **Risks/study notes:** fenv raising uses `feraiseexcept` (not internal variant).

### `sources/base-system/glibc/math/w_asin_compat.c`
- **Purpose:** SVID-compat `asin` wrapper.
- **Key symbols/config:** domain check `|x|>1`, raises invalid, kernel code `2`.
- **Dependencies/integration:** legacy mode via `_LIB_VERSION`.
- **Risks/study notes:** Diverges from errno-template semantics by delegating error shaping to kernel helper.

### `sources/base-system/glibc/math/w_asin_template.c`
- **Purpose:** Modern errno-setting wrapper for `asin`.
- **Key symbols/config:** sets `EDOM` when `|x|>1`.
- **Dependencies/integration:** instantiated per type.
- **Risks/study notes:** no direct kernel error mapping.

### `sources/base-system/glibc/math/w_asinf.c`
- **Purpose:** Generates/version-exports modern `asinf` wrapper from template.
- **Key symbols/config:** forces `__USE_WRAPPER_TEMPLATE=1`, suppresses `declare_mgen_alias` in-template, then `versioned_symbol(...GLIBC_2_43)`.
- **Dependencies/integration:** glue between template and symbol versioning.
- **Risks/study notes:** Alias/export split is subtle and easy to break when refactoring templates.

### `sources/base-system/glibc/math/w_asinf_compat.c`
- **Purpose:** Legacy `asinf` compat wrapper for pre-2.43 symbols.
- **Key symbols/config:** kernel code `102`, `SHLIB_COMPAT(...2_0,2_43)`.
- **Dependencies/integration:** compat symbol routing.
- **Risks/study notes:** Coexists with new versioned `asinf`; version script correctness is critical.

### `sources/base-system/glibc/math/w_asinl_compat.c`
- **Purpose:** SVID-compat long-double `asinl`.
- **Key symbols/config:** invalid on `|x|>1`, kernel code `202`.
- **Dependencies/integration:** `libm_alias_ldouble`.
- **Risks/study notes:** Same legacy-mode branching pattern as other trig wrappers.

### `sources/base-system/glibc/math/w_atan2_compat.c`
- **Purpose:** SVID-compat `atan2` wrapper with special-case legacy behavior.
- **Key symbols/config:** `atan2(±0,±0)` -> kernel code `3` in SVID mode; sets `ERANGE` if underflow-like zero result.
- **Dependencies/integration:** `__ieee754_atan2`, `_LIB_VERSION`.
- **Risks/study notes:** Underflow heuristic (`z==0 && y!=0 && isfinite(x)`) may be architecture-sensitive.

### `sources/base-system/glibc/math/w_atan2_template.c`
- **Purpose:** Modern `atan2` wrapper that sets `ERANGE` on underflow-like zero result.
- **Key symbols/config:** computes `z`, checks `z==0 && y!=0 && isfinite(x)`.
- **Dependencies/integration:** template instantiation path.
- **Risks/study notes:** Encodes errno policy above IEEE core behavior.

### `sources/base-system/glibc/math/w_atan2f_compat.c`
- **Purpose:** Float compat `atan2f` wrapper.
- **Key symbols/config:** SVID zero/zero code `103`; `ERANGE` on tiny results.
- **Dependencies/integration:** compat symbol with optional strong alias path.
- **Risks/study notes:** `NO_COMPAT_NEEDED` path exposes extra internal aliases.

### `sources/base-system/glibc/math/w_atan2l_compat.c`
- **Purpose:** Long-double compat `atan2l`.
- **Key symbols/config:** kernel code `203` for zero/zero in SVID; ERANGE underflow heuristic.
- **Dependencies/integration:** alias through `libm_alias_ldouble`.
- **Risks/study notes:** Mirrors double/float logic with long-double precision behavior.

### `sources/base-system/glibc/math/w_atanh_compat.c`
- **Purpose:** SVID-compat `atanh` wrapper.
- **Key symbols/config:** for `|x|>=1`, kernel codes `30` (`>1`) or `31` (`==1`).
- **Dependencies/integration:** `_LIB_VERSION` branch to legacy error handling.
- **Risks/study notes:** Error class differs between pole/domain cases.

### `sources/base-system/glibc/math/w_atanh_template.c`
- **Purpose:** Modern errno wrapper for `atanh`.
- **Key symbols/config:** `|x|==1 -> ERANGE`, `|x|>1 -> EDOM`.
- **Dependencies/integration:** template per-type.
- **Risks/study notes:** Explicit pole/domain split should stay aligned with spec and tests.

### `sources/base-system/glibc/math/w_atanhf_compat.c`
- **Purpose:** Float compat `atanhf`.
- **Key symbols/config:** kernel codes `130/131`.
- **Dependencies/integration:** compat symbol export.
- **Risks/study notes:** version-gated dual symbol paths.

### `sources/base-system/glibc/math/w_atanhl_compat.c`
- **Purpose:** Long-double compat `atanhl`.
- **Key symbols/config:** kernel codes `230/231`.
- **Dependencies/integration:** standard ldouble alias macro.
- **Risks/study notes:** Same legacy semantics as other atanh wrappers.

### `sources/base-system/glibc/math/w_cosh_compat.c`
- **Purpose:** Compat wrapper for `cosh` overflow handling.
- **Key symbols/config:** if result non-finite from finite input and non-IEEE mode -> kernel code `5`.
- **Dependencies/integration:** symbol-version branching up to `GLIBC_2_44`.
- **Risks/study notes:** multiple alias branches (`NO_LONG_DOUBLE`, `LONG_DOUBLE_COMPAT`) increase maintenance risk.

### `sources/base-system/glibc/math/w_cosh_template.c`
- **Purpose:** Modern `cosh` errno wrapper (`ERANGE` on overflow).
- **Key symbols/config:** checks `!isfinite(z) && isfinite(x)`.
- **Dependencies/integration:** template instantiation.
- **Risks/study notes:** fenv flags remain from core implementation; wrapper only handles errno.

### `sources/base-system/glibc/math/w_coshf_compat.c`
- **Purpose:** Float compat `coshf` overflow wrapper.
- **Key symbols/config:** kernel code `105`.
- **Dependencies/integration:** `SHLIB_COMPAT(...2_0,2_43)`.
- **Risks/study notes:** backward ABI only.

### `sources/base-system/glibc/math/w_coshl_compat.c`
- **Purpose:** Long-double compat `coshl` overflow wrapper.
- **Key symbols/config:** kernel code `205`.
- **Dependencies/integration:** ldouble aliasing.
- **Risks/study notes:** inherits legacy behavior contracts.

### `sources/base-system/glibc/math/w_exp.c`
- **Purpose:** Binds template-generated `__exp` to symbol versions.
- **Key symbols/config:** includes `w_exp_template.c`; exports `exp@GLIBC_2_29`.
- **Dependencies/integration:** double-type macro config and libm alias macros.
- **Risks/study notes:** glue layer; mistakes here affect ABI, not math core.

### `sources/base-system/glibc/math/w_exp10_compat.c`
- **Purpose:** Compat wrapper for `exp10` / `pow10` families.
- **Key symbols/config:** overflow/underflow detect by `!isfinite(z)||z==0`, kernel codes `46/47`; many compat aliases.
- **Dependencies/integration:** complex SHLIB/LONG_DOUBLE compatibility matrix.
- **Risks/study notes:** high symbol-version complexity; easy place for regressions in legacy alias exposure.

### `sources/base-system/glibc/math/w_exp10_template.c`
- **Purpose:** Modern errno wrapper for `exp10`.
- **Key symbols/config:** `ERANGE` on overflow/underflow patterns.
- **Dependencies/integration:** template per type.
- **Risks/study notes:** zero-result heuristic can include true underflow only for finite input (as coded).

### `sources/base-system/glibc/math/w_exp10f.c`
- **Purpose:** Placeholder file (empty).
- **Key symbols/config:** none.
- **Dependencies/integration:** likely retained for build-system continuity.
- **Risks/study notes:** verify makefiles don’t assume generated content here.

### `sources/base-system/glibc/math/w_exp10f_compat.c`
- **Purpose:** Float compat `exp10f` wrapper plus legacy `pow10f` alias.
- **Key symbols/config:** kernel codes `146/147`.
- **Dependencies/integration:** compat symbols at `GLIBC_2_1` and optional older pow10 alias.
- **Risks/study notes:** depends on internal `__exp10f` availability and version map consistency.

### `sources/base-system/glibc/math/w_exp10l_compat.c`
- **Purpose:** Long-double compat `exp10l` wrapper.
- **Key symbols/config:** kernel codes `246/247`, plus `pow10l` compat alias.
- **Dependencies/integration:** ldouble alias infra.
- **Risks/study notes:** mirrors exp10 compat complexity for long double.

### `sources/base-system/glibc/math/w_exp2.c`
- **Purpose:** Exports modern `__exp2` wrapper from template (double).
- **Key symbols/config:** `versioned_symbol(...GLIBC_2_29)`.
- **Dependencies/integration:** template + alias plumbing.
- **Risks/study notes:** ABI-facing glue.

### `sources/base-system/glibc/math/w_exp2_compat.c`
- **Purpose:** Compat `exp2` wrapper with legacy overflow/underflow kernel handling.
- **Key symbols/config:** kernel codes `44/45`.
- **Dependencies/integration:** multiple long-double compatibility branches and gas workaround alias.
- **Risks/study notes:** symbol/version complexity similar to `exp`.

### `sources/base-system/glibc/math/w_exp2_template.c`
- **Purpose:** Modern errno wrapper for `exp2`.
- **Key symbols/config:** set `ERANGE` on finite input when result inf/zero.
- **Dependencies/integration:** template instantiation.
- **Risks/study notes:** same numeric edge caveats as `exp` template.

### `sources/base-system/glibc/math/w_exp2f.c`
- **Purpose:** Generates/exports modern `exp2f`.
- **Key symbols/config:** version `GLIBC_2_27`.
- **Dependencies/integration:** float type macros + template.
- **Risks/study notes:** alias macro call uses `__exp2` token form; macro expansion correctness is critical.

### `sources/base-system/glibc/math/w_exp2f_compat.c`
- **Purpose:** Float compat `exp2f`.
- **Key symbols/config:** kernel codes `144/145`.
- **Dependencies/integration:** `compat_symbol(...GLIBC_2_1)`.
- **Risks/study notes:** legacy ABI path only.

### `sources/base-system/glibc/math/w_exp2l_compat.c`
- **Purpose:** Long-double compat `exp2l`.
- **Key symbols/config:** kernel codes `244/245`.
- **Dependencies/integration:** ldouble alias mapping.
- **Risks/study notes:** same compat behavior class as float/double.

### `sources/base-system/glibc/math/w_exp_compat.c`
- **Purpose:** Compat `exp` wrapper.
- **Key symbols/config:** kernel codes `6/7` (overflow/underflow via `6 + signbit(x)`).
- **Dependencies/integration:** supports old symbol versions and long-double compat hooks.
- **Risks/study notes:** wide branching for ABI compatibility.

### `sources/base-system/glibc/math/w_exp_template.c`
- **Purpose:** Modern `exp` errno wrapper.
- **Key symbols/config:** sets `ERANGE` for finite input when output inf/zero; `libm_hidden_def`.
- **Dependencies/integration:** base for generated wrappers in multiple precisions.
- **Risks/study notes:** hidden-def and alias interplay affects internal/external symbol resolution.

### `sources/base-system/glibc/math/w_expf.c`
- **Purpose:** Generates/version-exports modern `expf`.
- **Key symbols/config:** version `GLIBC_2_27`.
- **Dependencies/integration:** template + float macro plumbing.
- **Risks/study notes:** ABI glue file.

### `sources/base-system/glibc/math/w_expf_compat.c`
- **Purpose:** Float compat `expf`.
- **Key symbols/config:** kernel codes `106/107`.
- **Dependencies/integration:** old-version symbol mapping.
- **Risks/study notes:** legacy behavior only.

### `sources/base-system/glibc/math/w_expl_compat.c`
- **Purpose:** Long-double compat `expl` with optional `_IEEE_LIBM` fast path.
- **Key symbols/config:** kernel codes `206/207`; `libm_hidden_def(__expl)`.
- **Dependencies/integration:** old NetBSD-style wrapper retained in glibc compat mode.
- **Risks/study notes:** conditional behavior on `_IEEE_LIBM` and `_LIB_VERSION` can diverge from newer template style.

### `sources/base-system/glibc/math/w_fmod_compat.c`
- **Purpose:** Compat `fmod` domain-error wrapper.
- **Key symbols/config:** checks `isinf(x)||y==0` (excluding NaNs), kernel code `27`.
- **Dependencies/integration:** compat symbol up to `GLIBC_2_38`.
- **Risks/study notes:** NaN exclusion is deliberate; keep aligned with spec.

### `sources/base-system/glibc/math/w_fmod_template.c`
- **Purpose:** Modern errno wrapper for `fmod`.
- **Key symbols/config:** sets `EDOM` for `fmod(Inf, y)` or `fmod(x,0)` when non-NaN.
- **Dependencies/integration:** template-based generation.
- **Risks/study notes:** wrapper only sets errno; IEEE result/value comes from core implementation.

### `sources/base-system/glibc/math/w_fmodf_compat.c`
- **Purpose:** Float compat `fmodf`.
- **Key symbols/config:** kernel code `127`.
- **Dependencies/integration:** `compat_symbol(...GLIBC_2_0)`.
- **Risks/study notes:** version-gated legacy semantics.

### `sources/base-system/glibc/math/w_fmodl_compat.c`
- **Purpose:** Long-double compat `fmodl`.
- **Key symbols/config:** kernel code `227`.
- **Dependencies/integration:** ldouble alias.
- **Risks/study notes:** same domain checks as other precisions.

### `sources/base-system/glibc/math/w_hypot.c`
- **Purpose:** Exports wrapper-generated `hypot` symbol.
- **Key symbols/config:** includes `math-type-macros-float.h` (notable) and `w_hypot_template.c`; version `GLIBC_2_35`.
- **Dependencies/integration:** alias plumbing.
- **Risks/study notes:** Include of float macro header in `w_hypot.c` is unusual and worth verifying against build conventions.

### `sources/base-system/glibc/math/w_hypot_compat.c`
- **Purpose:** Compat `hypot` overflow wrapper.
- **Key symbols/config:** non-finite result from finite inputs triggers kernel code `4`.
- **Dependencies/integration:** old symbol compatibility to `GLIBC_2_0`.
- **Risks/study notes:** overflow detection intentionally relies on final result finiteness.

### `sources/base-system/glibc/math/w_hypot_template.c`
- **Purpose:** Modern errno wrapper for `hypot`.
- **Key symbols/config:** sets `ERANGE` when result not finite and inputs finite.
- **Dependencies/integration:** template generation per type.
- **Risks/study notes:** straight wrapper; minimal policy logic.

### `sources/base-system/glibc/math/w_hypotf.c`
- **Purpose:** Generates/exports modern `hypotf`.
- **Key symbols/config:** version `GLIBC_2_35`.
- **Dependencies/integration:** float template instantiation.
- **Risks/study notes:** ABI glue only.

### `sources/base-system/glibc/math/w_hypotf_compat.c`
- **Purpose:** Float compat `hypotf` overflow wrapper.
- **Key symbols/config:** kernel code `104`.
- **Dependencies/integration:** compat symbol `GLIBC_2_0`.
- **Risks/study notes:** legacy path.

### `sources/base-system/glibc/math/w_hypotl_compat.c`
- **Purpose:** Long-double compat `hypotl`.
- **Key symbols/config:** kernel code `204`.
- **Dependencies/integration:** ldouble alias infrastructure.
- **Risks/study notes:** same overflow policy as other precisions.

### `sources/base-system/glibc/math/w_ilogb_template.c`
- **Purpose:** Wrapper adding errno/exception behavior for `ilogb`.
- **Key symbols/config:** checks `FP_ILOGB0`, `FP_ILOGBNAN`, `INT_MAX`; sets `EDOM` and raises `FE_INVALID`.
- **Dependencies/integration:** uses `__ieee754_ilogb` core and template macros.
- **Risks/study notes:** depends on correct special macro constants; tied to `tst-definitions`-style expectations.

### `sources/base-system/glibc/math/w_j0_compat.c`
- **Purpose:** Compat wrappers for Bessel `j0`/`y0`.
- **Key symbols/config:** `X_TLOSS` cutoff handling; `y0` uses invalid/divbyzero paths with kernel codes `9/8/35`.
- **Dependencies/integration:** legacy `_LIB_VERSION` and `__kernel_standard`.
- **Risks/study notes:** mix of POSIX/IEEE/SVID behavior; loss-of-significance threshold policy is legacy-specific.

### `sources/base-system/glibc/math/w_j0_template.c`
- **Purpose:** Modern wrappers for `j0`/`y0` with errno policy.
- **Key symbols/config:** `j0` direct call; `y0(x<0)->EDOM`, `y0(0)->ERANGE`.
- **Dependencies/integration:** template instantiation.
- **Risks/study notes:** no `X_TLOSS` logic here; differs intentionally from compat layer.

### `sources/base-system/glibc/math/w_j0f_compat.c`
- **Purpose:** Float compat `j0f`/`y0f`.
- **Key symbols/config:** `AS_FLOAT_CONSTANT(X_TLOSS)`; kernel codes `134`, `109/108/135`.
- **Dependencies/integration:** compat symbols for old ABI.
- **Risks/study notes:** carefully mirrors double logic with float constants.

### `sources/base-system/glibc/math/w_j0l_compat.c`
- **Purpose:** Long-double compat `j0l`/`y0l`.
- **Key symbols/config:** kernel codes `234`, `209/208/235`.
- **Dependencies/integration:** ldouble aliases.
- **Risks/study notes:** same legacy threshold/error-mode concerns as double.

### `sources/base-system/glibc/math/w_j1_compat.c`
- **Purpose:** Compat wrappers for `j1`/`y1`.
- **Key symbols/config:** `X_TLOSS` handling; y1 domain/pole codes `11/10/37`.
- **Dependencies/integration:** legacy mode via `_LIB_VERSION`.
- **Risks/study notes:** compatibility-only behavior divergence from template wrappers.

### `sources/base-system/glibc/math/w_j1_template.c`
- **Purpose:** Modern errno wrappers for `j1`/`y1`.
- **Key symbols/config:** `j1` direct call; `y1(x<0)->EDOM`, `y1(0)->ERANGE`.
- **Dependencies/integration:** template instantiation framework.
- **Risks/study notes:** avoids legacy X_TLOSS compatibility policy.

### `sources/base-system/glibc/math/w_j1f_compat.c`
- **Purpose:** Float compat `j1f`/`y1f`.
- **Key symbols/config:** kernel codes `136`, `111/110/137`.
- **Dependencies/integration:** compat symbols at `GLIBC_2_0`.
- **Risks/study notes:** same legacy branching as double.

### `sources/base-system/glibc/math/w_j1l_compat.c`
- **Purpose:** Long-double compat `j1l`/`y1l`.
- **Key symbols/config:** kernel codes `236`, `211/210/237`.
- **Dependencies/integration:** ldouble aliases.
- **Risks/study notes:** legacy behavior path.

### `sources/base-system/glibc/math/w_jn_compat.c`
- **Purpose:** Compat wrappers for integer-order Bessel `jn`/`yn`.
- **Key symbols/config:** `X_TLOSS` checks; `yn` negative/zero/domain codes `13/12/39`.
- **Dependencies/integration:** `_LIB_VERSION` gated legacy error model.
- **Risks/study notes:** mixed int/float arguments to kernel handler; ensure ABI-safe conversions.

### `sources/base-system/glibc/math/w_jn_template.c`
- **Purpose:** Modern errno wrappers for `jn`/`yn`.
- **Key symbols/config:** `jn` passthrough; `yn(x<0)->EDOM`, `yn(0)->ERANGE`.
- **Dependencies/integration:** template generation.
- **Risks/study notes:** excludes X_TLOSS compatibility semantics.

### `sources/base-system/glibc/math/w_jnf_compat.c`
- **Purpose:** Float compat `jnf`/`ynf`.
- **Key symbols/config:** kernel codes `138`, `113/112/139`.
- **Dependencies/integration:** compat symbol exports.
- **Risks/study notes:** mirrors double compat behavior with float constants.

### `sources/base-system/glibc/math/w_jnl_compat.c`
- **Purpose:** Long-double compat `jnl`/`ynl` using older style wrapper body.
- **Key symbols/config:** optional `_IEEE_LIBM` direct return; kernel codes `238/239` and `212/213`.
- **Dependencies/integration:** legacy NetBSD-derived code retained for SVID compatibility.
- **Risks/study notes:** more complex comments/logic than template path; potential divergence from modern wrappers.

### `sources/base-system/glibc/math/w_lgamma.c`
- **Purpose:** Builds template-based `lgamma` and installs `gamma` aliases.
- **Key symbols/config:** includes `w_lgamma_template.c`; strong/weak alias blocks under `__USE_WRAPPER_TEMPLATE`.
- **Dependencies/integration:** double-type macro instantiation.
- **Risks/study notes:** alias policy (`gamma`, `gammal`) is ABI-sensitive.

### `sources/base-system/glibc/math/w_lgamma_compat.c`
- **Purpose:** Compat build selector for lgamma main.
- **Key symbols/config:** `#define USE_AS_COMPAT 1`.
- **Dependencies/integration:** includes `w_lgamma_main.c`.
- **Risks/study notes:** behavior entirely in included main file.

### `sources/base-system/glibc/math/w_lgamma_compat2.c`
- **Purpose:** Non-compat selector include for `w_lgamma_main.c`.
- **Key symbols/config:** `USE_AS_COMPAT 0`.
- **Dependencies/integration:** toggles versioned-symbol branch in common source.
- **Risks/study notes:** one-line selector; easy to misconfigure in build scripts.

### `sources/base-system/glibc/math/w_lgamma_compatf.c`
- **Purpose:** Compat selector for float lgamma main.
- **Key symbols/config:** `USE_AS_COMPAT 1` then include `w_lgammaf_main.c`.
- **Dependencies/integration:** symbol policy via included file.
- **Risks/study notes:** no standalone logic.

### `sources/base-system/glibc/math/w_lgamma_compatl.c`
- **Purpose:** Compat selector for long-double lgamma main.
- **Key symbols/config:** `USE_AS_COMPAT 1`, include `w_lgammal_main.c`.
- **Dependencies/integration:** controls old/new symbol path.
- **Risks/study notes:** build-time macro contract critical.

### `sources/base-system/glibc/math/w_lgamma_main.c`
- **Purpose:** Core wrapper logic for double `lgamma` with compat/versioned variants.
- **Key symbols/config:** `LGFUNC`, `CALL_LGAMMA`, overflow/pole detection (`floor(x)==x && x<=0`), kernel codes `15/14`; `LGAMMA_OLD_VER`/`NEW_VER`.
- **Dependencies/integration:** `lgamma-compat.h` controls build, aliases and symbol version exports.
- **Risks/study notes:** heavy preprocessor indirection; easy to break symbol layout across versions.

### `sources/base-system/glibc/math/w_lgamma_r_compat.c`
- **Purpose:** SVID-compat wrapper for `lgamma_r`.
- **Key symbols/config:** uses `__ieee754_lgamma_r`, kernel codes `15/14`.
- **Dependencies/integration:** `libm_alias_double_r`.
- **Risks/study notes:** old-style path only; modern template exists separately.

### `sources/base-system/glibc/math/w_lgamma_r_template.c`
- **Purpose:** Modern template wrapper for `lgamma_r` with errno handling.
- **Key symbols/config:** macro glue to synthesize `_r` symbol names; sets `ERANGE` when finite input yields non-finite output.
- **Dependencies/integration:** per-type instantiation with `declare_mgen_alias_r`.
- **Risks/study notes:** preprocessor token-pasting complexity is easy to mis-edit.

### `sources/base-system/glibc/math/w_lgamma_template.c`
- **Purpose:** Modern template wrapper for `lgamma` using `__ieee754_lgamma*_r` and global `__signgam`.
- **Key symbols/config:** macro `M_CALL_FUNC` appends `_r`; sets `ERANGE` on pole/overflow pattern.
- **Dependencies/integration:** per-type wrappers (`w_lgamma.c/f/l`) include this.
- **Risks/study notes:** depends on correct `__signgam` linkage and `_r` backend symbol naming.

### `sources/base-system/glibc/math/w_lgammaf.c`
- **Purpose:** Builds float template `lgammaf` and `gammaf` aliases.
- **Key symbols/config:** `strong_alias(__lgammaf,__gammaf)`.
- **Dependencies/integration:** type macro + template path.
- **Risks/study notes:** alias ABI consistency.

### `sources/base-system/glibc/math/w_lgammaf_compat2.c`
- **Purpose:** Float selector include with `USE_AS_COMPAT 2`.
- **Key symbols/config:** include `w_lgammaf_main.c`.
- **Dependencies/integration:** special compat mode likely defined by `lgamma-compat.h`.
- **Risks/study notes:** unusual mode value (`2`) deserves careful reading in compat header.

### `sources/base-system/glibc/math/w_lgammaf_main.c`
- **Purpose:** Float core compat wrapper for `lgammaf`.
- **Key symbols/config:** finite/non-finite handling and kernel codes `115/114`; compat symbol export.
- **Dependencies/integration:** `LGFUNC`/`CALL_LGAMMA` macros from `lgamma-compat.h`.
- **Risks/study notes:** only compat symbol path shown here (no explicit new-version branch).

### `sources/base-system/glibc/math/w_lgammaf_r_compat.c`
- **Purpose:** Compat wrapper for `lgammaf_r`.
- **Key symbols/config:** same pole/overflow logic and kernel codes `115/114`.
- **Dependencies/integration:** `compat_symbol(...lgammaf_r,GLIBC_2_0)`.
- **Risks/study notes:** naming `__lgammaf_r_svidf` is historical; symbol mapping must remain stable.

### `sources/base-system/glibc/math/w_lgammal.c`
- **Purpose:** Builds long-double template `lgammal` and `gammal` alias.
- **Key symbols/config:** includes `w_lgamma_template.c`.
- **Dependencies/integration:** ldouble type macro path.
- **Risks/study notes:** alias policy should match double/float behavior.

### `sources/base-system/glibc/math/w_lgammal_compat2.c`
- **Purpose:** Non-compat selector include for `w_lgammal_main.c`.
- **Key symbols/config:** `USE_AS_COMPAT 0`.
- **Dependencies/integration:** drives versioned symbol branch.
- **Risks/study notes:** build-time macro-only file.

### `sources/base-system/glibc/math/w_lgammal_main.c`
- **Purpose:** Core long-double lgamma wrapper with compat/versioned paths.
- **Key symbols/config:** kernel codes `215/214`; alias/version macros.
- **Dependencies/integration:** `lgamma-compat.h` orchestrates build variants.
- **Risks/study notes:** same macro complexity as double main file.

### `sources/base-system/glibc/math/w_lgammal_r_compat.c`
- **Purpose:** Compat wrapper for `lgammal_r`.
- **Key symbols/config:** kernel codes `215/214`; uses `libm_alias_ldouble_r`.
- **Dependencies/integration:** old ABI behavior path.
- **Risks/study notes:** calls `__kernel_standard` (not `_l`) in snippet; verify intentional overload behavior.

### `sources/base-system/glibc/math/w_llogb_template.c`
- **Purpose:** Implements `llogb` using `__ieee754_ilogb` with extended special return mapping.
- **Key symbols/config:** remaps to `FP_LLOGB0/FP_LLOGBNAN/LONG_MAX` when needed; sets `EDOM` and raises `FE_INVALID`.
- **Dependencies/integration:** template alias export.
- **Risks/study notes:** depends on `LONG_MAX != INT_MAX` branch correctness across ABIs.

### `sources/base-system/glibc/math/w_log.c`
- **Purpose:** Exports template-based modern `log` symbol.
- **Key symbols/config:** `versioned_symbol(...GLIBC_2_29)`.
- **Dependencies/integration:** double macro template glue.
- **Risks/study notes:** ABI glue only.

### `sources/base-system/glibc/math/w_log10_compat.c`
- **Purpose:** SVID-compat `log10` wrapper with explicit fenv and kernel error mapping.
- **Key symbols/config:** `x==0` -> divbyzero + code `18`; `x<0` -> invalid + code `19`.
- **Dependencies/integration:** `_LIB_VERSION` legacy mode.
- **Risks/study notes:** divergent from modern errno-template-only path.

### `sources/base-system/glibc/math/w_log10_template.c`
- **Purpose:** Modern errno wrapper for `log10`.
- **Key symbols/config:** `x==0 -> ERANGE`, `x<0 -> EDOM`.
- **Dependencies/integration:** per-type instantiation template.
- **Risks/study notes:** no explicit exception raising in wrapper.

### `sources/base-system/glibc/math/w_log10f_compat.c`
- **Purpose:** Float compat `log10f`.
- **Key symbols/config:** kernel codes `118/119`, fenv raises.
- **Dependencies/integration:** compat symbol for old ABI.
- **Risks/study notes:** optional `NO_COMPAT_NEEDED` alias path.

### `sources/base-system/glibc/math/w_log10l_compat.c`
- **Purpose:** Long-double compat `log10l`.
- **Key symbols/config:** kernel codes `218/219` plus fenv.
- **Dependencies/integration:** ldouble alias.
- **Risks/study notes:** consistent legacy behavior with other precisions.

### `sources/base-system/glibc/math/w_log1p_template.c`
- **Purpose:** Wrapper `__w_log1p`/`logp1` alias with errno handling.
- **Key symbols/config:** checks `x<=-1`; `x==-1 -> ERANGE`, else `EDOM`; strong alias to `__w_logp1`.
- **Dependencies/integration:** wraps `M_SUF(__log1p)`.
- **Risks/study notes:** explicit alias to deprecated/alternate `logp1` naming.

### `sources/base-system/glibc/math/w_log2.c`
- **Purpose:** Exports modern template-based `log2`.
- **Key symbols/config:** version `GLIBC_2_29`.
- **Dependencies/integration:** double type macro and alias plumbing.
- **Risks/study notes:** ABI glue.

### `sources/base-system/glibc/math/w_log2_compat.c`
- **Purpose:** Compat `log2` wrapper.
- **Key symbols/config:** `x==0` code `48` + divbyzero; `x<0` code `49` + invalid.
- **Dependencies/integration:** old symbol versions and long-double compat branching.
- **Risks/study notes:** gas workaround alias included.

### `sources/base-system/glibc/math/w_log2_template.c`
- **Purpose:** Modern errno wrapper for `log2`.
- **Key symbols/config:** same policy as `log10_template` but for base-2.
- **Dependencies/integration:** template-based generation.
- **Risks/study notes:** aligns with C/POSIX errno behavior.

### `sources/base-system/glibc/math/w_log2f.c`
- **Purpose:** Exports template-generated `log2f`.
- **Key symbols/config:** version `GLIBC_2_27`.
- **Dependencies/integration:** float macro instantiation.
- **Risks/study notes:** ABI wiring.

### `sources/base-system/glibc/math/w_log2f_compat.c`
- **Purpose:** Float compat `log2f`.
- **Key symbols/config:** kernel codes `148/149` with fenv raises.
- **Dependencies/integration:** compat symbol export.
- **Risks/study notes:** legacy branch only.

### `sources/base-system/glibc/math/w_log2l_compat.c`
- **Purpose:** Long-double compat `log2l`.
- **Key symbols/config:** kernel codes `248/249`.
- **Dependencies/integration:** ldouble alias.
- **Risks/study notes:** mirrors double/float compat semantics.

### `sources/base-system/glibc/math/w_log_compat.c`
- **Purpose:** Compat `log` wrapper.
- **Key symbols/config:** kernel codes `16/17`; raises FE_DIVBYZERO/FE_INVALID.
- **Dependencies/integration:** symbol compat range and long-double compatibility hooks.
- **Risks/study notes:** legacy behavior split from modern wrapper.

### `sources/base-system/glibc/math/w_log_template.c`
- **Purpose:** Modern errno wrapper for `log`.
- **Key symbols/config:** `x==0 -> ERANGE`, `x<0 -> EDOM`.
- **Dependencies/integration:** template per FP type.
- **Risks/study notes:** no direct FE raise in wrapper.

### `sources/base-system/glibc/math/w_logf.c`
- **Purpose:** Exports template-generated `logf`.
- **Key symbols/config:** version `GLIBC_2_27`.
- **Dependencies/integration:** float wrapper glue.
- **Risks/study notes:** ABI-only concerns.

### `sources/base-system/glibc/math/w_logf_compat.c`
- **Purpose:** Float compat `logf`.
- **Key symbols/config:** kernel codes `116/117` with FE raises.
- **Dependencies/integration:** old symbol mapping.
- **Risks/study notes:** consistency with double/ldouble compat is important.

### `sources/base-system/glibc/math/w_logl_compat.c`
- **Purpose:** Long-double compat `logl`.
- **Key symbols/config:** kernel codes `216/217`.
- **Dependencies/integration:** alias through `libm_alias_ldouble`.
- **Risks/study notes:** legacy branch semantics.

### `sources/base-system/glibc/math/w_pow.c`
- **Purpose:** Exports template-based modern `pow`.
- **Key symbols/config:** version `GLIBC_2_29`.
- **Dependencies/integration:** double template glue.
- **Risks/study notes:** ABI symbol mapping only.

### `sources/base-system/glibc/math/w_pow_compat.c`
- **Purpose:** Compat `pow` wrapper with detailed legacy error mapping.
- **Key symbols/config:** handles NaN from negative-base/non-int exponent (`24`), zero-to-negative (`23/43`), overflow (`21`), underflow (`22`).
- **Dependencies/integration:** compat symbol and long-double compatibility branches.
- **Risks/study notes:** rich branch logic; easy regression point for edge-case behavior.

### `sources/base-system/glibc/math/w_pow_template.c`
- **Purpose:** Modern errno wrapper for `pow`.
- **Key symbols/config:** finite inputs + nonfinite result: `EDOM` for NaN else `ERANGE`; also `ERANGE` for underflow-to-zero.
- **Dependencies/integration:** template generation.
- **Risks/study notes:** correctly distinguishing domain vs pole/overflow is key.

### `sources/base-system/glibc/math/w_powf.c`
- **Purpose:** Exports template-generated `powf`.
- **Key symbols/config:** version `GLIBC_2_27`.
- **Dependencies/integration:** float macro path.
- **Risks/study notes:** ABI glue file.

### `sources/base-system/glibc/math/w_powf_compat.c`
- **Purpose:** Float compat `powf` with legacy detailed error codes.
- **Key symbols/config:** kernel codes `124`, `123/143`, `121`, `122`.
- **Dependencies/integration:** compat symbol `GLIBC_2_0`.
- **Risks/study notes:** behavior parity with double compat wrapper matters.

### `sources/base-system/glibc/math/w_powl_compat.c`
- **Purpose:** Long-double compat `powl`.
- **Key symbols/config:** kernel codes `224`, `223/243`, `221`, `222`.
- **Dependencies/integration:** ldouble aliasing.
- **Risks/study notes:** same rich edge-case mapping as other pow compat wrappers.

### `sources/base-system/glibc/math/w_remainder.c`
- **Purpose:** Builds template-based `remainder`, with deprecated `drem` aliases.
- **Key symbols/config:** weak aliases `drem`/`dreml`.
- **Dependencies/integration:** includes `w_remainder_template.c`.
- **Risks/study notes:** maintaining deprecated aliases is ABI-sensitive.

### `sources/base-system/glibc/math/w_remainder_compat.c`
- **Purpose:** Compat `remainder` wrapper for old ABI behavior.
- **Key symbols/config:** domain check (`y==0` or `isinf(x)` excluding NaNs) -> kernel code `28`; aliases to `drem`.
- **Dependencies/integration:** `compat_symbol(...GLIBC_2_0)` and long-double compat hooks.
- **Risks/study notes:** NaN exclusions are semantically important.

### `sources/base-system/glibc/math/w_remainder_template.c`
- **Purpose:** Modern errno wrapper for `remainder`.
- **Key symbols/config:** sets `EDOM` on invalid finite/inf combos, calls `__ieee754_remainder`.
- **Dependencies/integration:** template path for all precisions.
- **Risks/study notes:** wrapper intentionally leaves NaN cases unflagged by this check.

### `sources/base-system/glibc/math/w_remainderf.c`
- **Purpose:** Builds template-based `remainderf` and `dremf` weak alias.
- **Key symbols/config:** include template with float macros.
- **Dependencies/integration:** modern wrapper path.
- **Risks/study notes:** alias continuity for legacy names.

### `sources/base-system/glibc/math/w_remainderf_compat.c`
- **Purpose:** Float compat `remainderf`.
- **Key symbols/config:** kernel code `128`; weak alias `dremf`.
- **Dependencies/integration:** compat symbol mapping.
- **Risks/study notes:** legacy ABI only.

### `sources/base-system/glibc/math/w_remainderl.c`
- **Purpose:** Builds template-based `remainderl` and `dreml` alias.
- **Key symbols/config:** include template + weak alias.
- **Dependencies/integration:** ldouble modern wrapper.
- **Risks/study notes:** deprecated alias exposure.

### `sources/base-system/glibc/math/w_remainderl_compat.c`
- **Purpose:** Long-double compat `remainderl`.
- **Key symbols/config:** kernel code `228`, alias `dreml`.
- **Dependencies/integration:** ldouble compat aliasing.
- **Risks/study notes:** behavior should remain aligned with double/float compat wrappers.

### `sources/base-system/glibc/math/w_scalb_compat.c`
- **Purpose:** Compat wrapper for deprecated `scalb` with SVID-specific behavior branch.
- **Key symbols/config:** `sysv_scalb` noinline path for `_LIB_VERSION==_SVID_`; overflow/underflow kernel codes `32/33`; non-SVID sets errno directly.
- **Dependencies/integration:** uses `__ieee754_scalb`, legacy math modes, aliases to `scalbl` in `NO_LONG_DOUBLE`.
- **Risks/study notes:** dual-policy function (SVID vs others) is subtle; deprecated API retained for compatibility only.

### `sources/base-system/glibc/math/w_scalb_template.c`
- **Purpose:** Modern wrapper template for deprecated `scalb` with errno behavior.
- **Key symbols/config:** handles NaN/inf/zero cases; explicitly disables `_FloatN` alias generation via macro undef/redef.
- **Dependencies/integration:** template plus alias macros.
- **Risks/study notes:** deliberate suppression of `_FloatN` aliases is an important policy choice for obsolescent API.

### `sources/base-system/glibc/math/w_scalbf_compat.c`
- **Purpose:** Float compat `scalbf` with SVID special branch.
- **Key symbols/config:** kernel codes `132/133`; non-SVID errno behavior mirrors double.
- **Dependencies/integration:** old compatibility modes.
- **Risks/study notes:** deprecated interface; behavior matrix is complex.

### `sources/base-system/glibc/math/w_scalbl_compat.c`
- **Purpose:** Long-double compat `scalbl`.
- **Key symbols/config:** SVID `sysv_scalbl` branch with codes `232/233`; non-SVID errno logic.
- **Dependencies/integration:** `__ieee754_scalbl`.
- **Risks/study notes:** same dual-policy complexity as other scalb wrappers.

### `sources/base-system/glibc/math/w_scalbln_template.c`
- **Purpose:** Wrapper `__w_scalbln` that sets `ERANGE` for overflow/underflow after scaling.
- **Key symbols/config:** bypasses special inputs (`!isfinite` or zero) by returning `x+x`; checks result finiteness/zero.
- **Dependencies/integration:** wraps `M_SUF(__scalbln)`, exports alias `scalbln`.
- **Risks/study notes:** wrapper name pattern (`__w_*`) differs from many other templates; track in symbol maps.

### `sources/base-system/glibc/math/w_sinh_compat.c`
- **Purpose:** Compat `sinh` overflow wrapper.
- **Key symbols/config:** non-finite output from finite input -> kernel code `25`.
- **Dependencies/integration:** compat symbol up to `GLIBC_2_44`, long-double compat hooks.
- **Risks/study notes:** alias branching complexity like `cosh`.

### `sources/base-system/glibc/math/w_sinh_template.c`
- **Purpose:** Modern `sinh` errno wrapper.
- **Key symbols/config:** sets `ERANGE` on finite-input overflow.
- **Dependencies/integration:** template generation.
- **Risks/study notes:** straightforward, low policy complexity.

### `sources/base-system/glibc/math/w_sinhf_compat.c`
- **Purpose:** Float compat `sinhf`.
- **Key symbols/config:** kernel code `125`.
- **Dependencies/integration:** old ABI compat export.
- **Risks/study notes:** only compatibility path.

### `sources/base-system/glibc/math/w_sinhl_compat.c`
- **Purpose:** Long-double compat `sinhl`.
- **Key symbols/config:** kernel code `225`.
- **Dependencies/integration:** ldouble alias macro.
- **Risks/study notes:** mirrors float/double legacy behavior.

### `sources/base-system/glibc/math/w_sqrt_compat.c`
- **Purpose:** Compat wrapper for `sqrt` domain handling plus narrow alias support.
- **Key symbols/config:** temporary macro hiding around `<math.h>` inclusion; on `x<0` in non-IEEE mode returns kernel code `26`; `libm_alias_double_narrow`.
- **Dependencies/integration:** interacts with math redirects and narrowing aliases (`math-narrow-alias.h`).
- **Risks/study notes:** pre-include macro hiding is brittle but necessary to avoid redirect conflicts; changes here can break narrow API aliases.

