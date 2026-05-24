# Research: sources/base-system/glibc/math/gen-fromfp-tests-inputs

Source group: `group-002456-a8d6e8a9224d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/math/conj_template.c`
- Purpose: Template implementation of complex conjugate for the current `CFLOAT` instantiation.
- Key symbols/config: `M_DECL_FUNC(__conj)`, `CFLOAT`, `~z` (GNU complex conjugation operator), `declare_mgen_alias(__conj, conj)`.
- Dependencies: `<complex.h>` plus glibc math-template macro framework.
- Integration role: Generates typed `conj*` entrypoints via macro expansion and aliases internal/public symbols.
- Risks/study notes: Relies on compiler support for GNU complex operator `~` on complex numbers; behavior portability is compiler-dependent outside glibc toolchain assumptions.

### `sources/base-system/glibc/math/creal_template.c`
- Purpose: Template implementation returning real part of a complex value.
- Key symbols/config: `M_DECL_FUNC(__creal)`, `__real__ z`, `declare_mgen_alias(__creal, creal)`.
- Dependencies: `<complex.h>` and type macros (`FLOAT`, `CFLOAT`).
- Integration role: Produces `creal*` family and internal aliasing for symbol-versioned math builds.
- Risks/study notes: Uses GNU extension `__real__`; portability outside GCC-compatible compilers is limited.

### `sources/base-system/glibc/math/divtc3.c`
- Purpose: Implements complex long-double division helper `__divtc3` used by compiler/runtime math operations.
- Key symbols/config: `__divtc3(a,b,c,d)`, branch on `fabsl(c) < fabsl(d)`, NaN recovery path using `isnan/isinf/isfinite`, `copysignl`, `INFINITY`, `I`.
- Dependencies: `<math.h>`, `<complex.h>`, `<stdbool.h>`.
- Integration role: Provides numerically safer complex division and canonical special-value handling expected by libgcc/compiler-generated code.
- Risks/study notes: Comments acknowledge non-ideal scaling (no logarithmic scaling); edge behavior is heavily branchy and should be regression-tested for signed-zero/NaN/Inf combinations.

### `sources/base-system/glibc/math/e_exp2_template.c`
- Purpose: Template for `__ieee754_exp2` (`2^x`) with overflow/underflow handling.
- Key symbols/config: `M_MAX_EXP`, `M_MIN_EXP`, `M_MANT_DIG`, `M_SCALBN`, `M_EXP`, `M_LN2`, `math_check_force_underflow_nonneg`, finite alias `__exp2`.
- Dependencies: `<math.h>`, `math_private.h`, `math-underflow.h`, `<float.h>`.
- Integration role: Core fallback implementation used across float types through macro instantiation.
- Risks/study notes: Uses integer split `int intx=(int)x`; correctness depends on guarded range checks; underflow path deliberately returns `M_MIN*M_MIN` to raise conditions.

### `sources/base-system/glibc/math/e_scalb_template.c`
- Purpose: Template for `__ieee754_scalb(x, fn)` (scale by floating exponent argument).
- Key symbols/config: `invalid_fn` helper, `M_SUF(rint)`, clamp thresholds `±65000`, cast-check `(FLOAT)(int)fn != fn`, final `M_SCALBN`.
- Dependencies: `<math.h>`, `math_private.h`, `libm-alias-finite.h`.
- Integration role: Implements legacy `scalb` semantics while routing valid integral exponents to `scalbn`.
- Risks/study notes: Non-integer or huge `fn` intentionally triggers NaN/overflow-like behavior through `invalid_fn`; behavior is compatibility-driven rather than mathematically “clean”.

### `sources/base-system/glibc/math/fclrexcpt.c`
- Purpose: Stub `feclearexcept` for targets without real fenv exception-state support.
- Key symbols/config: `__feclearexcept`, return `(excepts != 0)`, symbol versioning/compat macros, `stub_warning`.
- Dependencies: `<fenv.h>`, `<shlib-compat.h>`.
- Integration role: ABI-preserving fallback implementation in libm.
- Risks/study notes: Semantically non-functional except no-op success case; callers expecting real exception clearing will not get it on this configuration.

### `sources/base-system/glibc/math/fedisblxcpt.c`
- Purpose: Stub GNU extension `fedisableexcept`.
- Key symbols/config: returns `0` unconditionally; `stub_warning`.
- Dependencies: `<fenv.h>`.
- Integration role: Signals “all traps disabled” on platforms where traps are effectively unsupported.
- Risks/study notes: Can mask unsupported behavior as success; useful to detect at build/runtime via stub warnings.

### `sources/base-system/glibc/math/feenablxcpt.c`
- Purpose: Stub GNU extension `feenableexcept`.
- Key symbols/config: returns `-1` when any nonzero mask requested, else `0`.
- Dependencies: `<fenv.h>`.
- Integration role: Provides fail-fast ABI for enabling traps when unsupported.
- Risks/study notes: Explicitly blocks trap enablement; software relying on SIGFPE trap control must use arch-specific implementations.

### `sources/base-system/glibc/math/fegetenv.c`
- Purpose: Stub retrieval of floating-point environment.
- Key symbols/config: `__fegetenv(fenv_t*)` returns `0`; symbol compat/version glue.
- Dependencies: `<fenv.h>`, `<shlib-compat.h>`.
- Integration role: ABI anchor for `fegetenv` even when no state is represented.
- Risks/study notes: Does not populate `*envp`; safe only if “no state” model is valid for target.

### `sources/base-system/glibc/math/fegetexcept.c`
- Purpose: Stub query for enabled exception traps.
- Key symbols/config: `fegetexcept()` returns `0`.
- Dependencies: `<fenv.h>`.
- Integration role: GNU-extension API compatibility.
- Risks/study notes: Always reports no enabled traps, which may hide unsupported trap-management capabilities.

### `sources/base-system/glibc/math/fegetmode.c`
- Purpose: Stub C23/IEC control-mode getter.
- Key symbols/config: `fegetmode(femode_t*)` returns `0`.
- Dependencies: `<fenv.h>`.
- Integration role: Keeps newer API surface present across platforms.
- Risks/study notes: No actual mode serialization occurs.

### `sources/base-system/glibc/math/fegetround.c`
- Purpose: Stub current rounding-mode getter.
- Key symbols/config: returns `FE_TONEAREST` if defined, else `0`; weak alias `fegetround`; `stub_warning`.
- Dependencies: `<fenv.h>`.
- Integration role: Provides minimal round-mode contract.
- Risks/study notes: Hardcoded tonearest may diverge from real hardware mode on unsupported backends.

### `sources/base-system/glibc/math/feholdexcpt.c`
- Purpose: Stub `feholdexcept` (save env + clear flags + disable traps).
- Key symbols/config: `__feholdexcept(fenv_t*)` returns `0`; weak alias + hidden symbols.
- Dependencies: `<fenv.h>`.
- Integration role: ABI placeholder for code paths expecting this API.
- Risks/study notes: No save/clear/disable actually performed.

### `sources/base-system/glibc/math/fenv.h`
- Purpose: Public `<fenv.h>` API and contracts for exception flags, rounding, env, mode, GNU extensions.
- Key symbols/config: declares `fenv_t`, `fexcept_t`, `femode_t` via `<bits/fenv.h>`; feature gates `__GLIBC_USE(...)`; GNU functions `feenableexcept/fedisableexcept/fegetexcept`.
- Dependencies: `<bits/fenv.h>`, libc header-start machinery, feature macros.
- Integration role: Central interface between ISO C/C23 specs and arch-specific fenv backends.
- Risks/study notes: Many functions may be stubs on certain targets; feature macros gate availability and must match test expectations.

### `sources/base-system/glibc/math/fesetenv.c`
- Purpose: Stub setter for floating-point environment.
- Key symbols/config: `__fesetenv`, special-case `FE_NOMASK_ENV` failure return `1`, otherwise `0`; symbol compatibility/versioning.
- Dependencies: `<fenv.h>`, `<shlib-compat.h>`.
- Integration role: ABI-preserving implementation with minimal semantics.
- Risks/study notes: `FE_NOMASK_ENV` unsupported; real environment restore not performed.

### `sources/base-system/glibc/math/fesetexcept.c`
- Purpose: Stub C23 `fesetexcept`.
- Key symbols/config: returns failure when `excepts != 0`.
- Dependencies: `<fenv.h>`.
- Integration role: API presence for C23 extension.
- Risks/study notes: No exception flag state mutation available.

### `sources/base-system/glibc/math/fesetmode.c`
- Purpose: Stub C23 control-mode setter.
- Key symbols/config: `fesetmode(const femode_t*)` returns `0`.
- Dependencies: `<fenv.h>`.
- Integration role: Placeholder for platforms without separate control-mode state.
- Risks/study notes: Silent no-op may mislead callers expecting strict mode changes.

### `sources/base-system/glibc/math/fesetround.c`
- Purpose: Stub round-mode setter.
- Key symbols/config: succeeds only for `FE_TONEAREST`; else failure (`1`); weak alias.
- Dependencies: `<fenv.h>`.
- Integration role: Minimal conformance path for code that only needs default mode.
- Risks/study notes: Any non-nearest rounding request is unsupported.

### `sources/base-system/glibc/math/fetestexceptflag.c`
- Purpose: Tests exception bits in saved flag object.
- Key symbols/config: `return *flagp & excepts & FE_ALL_EXCEPT`.
- Dependencies: `<fenv.h>`.
- Integration role: Lightweight helper consistent with common `fegetexceptflag` storage formats.
- Risks/study notes: Assumes bitmask-compatible representation of `fexcept_t`; architecture-specific deviations could break this assumption.

### `sources/base-system/glibc/math/feupdateenv.c`
- Purpose: Stub `feupdateenv`.
- Key symbols/config: same `FE_NOMASK_ENV` guard as `fesetenv`; returns `0` otherwise; symbol versioning.
- Dependencies: `<fenv.h>`, `<shlib-compat.h>`.
- Integration role: ABI entrypoint for save/restore+raise semantics.
- Risks/study notes: Does not re-raise saved exceptions in this stub backend.

### `sources/base-system/glibc/math/fgetexcptflg.c`
- Purpose: Stub getter for exception flags.
- Key symbols/config: `*flagp = 0; return 0;`, symbol compat/versioning.
- Dependencies: `<fenv.h>`, `<shlib-compat.h>`.
- Integration role: Provides stable API while modeling “all exceptions clear”.
- Risks/study notes: Caller cannot distinguish “unsupported” from genuinely clear flags.

### `sources/base-system/glibc/math/fpu_control.c`
- Purpose: Defines global default FPU control word variable.
- Key symbols/config: `fpu_control_t __fpu_control = _FPU_DEFAULT;`.
- Dependencies: `<fpu_control.h>`, `<math.h>`.
- Integration role: Startup/default control-word reference used by low-level FPU setup paths.
- Risks/study notes: Arch-specific meaning of `_FPU_DEFAULT`; tuning this affects global floating-point behavior.

### `sources/base-system/glibc/math/fraiseexcpt.c`
- Purpose: Stub raiser for floating exceptions.
- Key symbols/config: `__feraiseexcept` returns failure unless `excepts==0`; compat/versioned exports.
- Dependencies: `<fenv.h>`, `<shlib-compat.h>`.
- Integration role: Maintains ABI for exception-raising API on unsupported targets.
- Risks/study notes: No actual exception generation; test suites must account for stub behavior.

### `sources/base-system/glibc/math/fromfp.h`
- Purpose: Shared helper header for C23 `fromfp`/`ufromfp` family generation.
- Key symbols/config: compile-time knobs `UNSIGNED`, `INEXACT`, `FLOAT`, `PREFIX`, `SUFFIX`; helpers `fromfp_adjust_width`, `fromfp_max_exponent`, `fromfp_round`, `fromfp_domain_error`, `fromfp_return`.
- Dependencies: `<errno.h>`, `<fenv.h>`, `<math.h>`, barriers, float/int headers.
- Integration role: Centralizes width/range/rounding/domain/inexact policy across multiple concrete fromfp variants.
- Risks/study notes: Correctness depends on caller-defined macros and FP_INT_* constants; careful audit needed for signed/unsigned width boundaries and inexact signaling.

### `sources/base-system/glibc/math/fsetexcptflg.c`
- Purpose: Stub setter for saved exception flags.
- Key symbols/config: `__fesetexceptflag` always returns `0`; symbol compat/versioning.
- Dependencies: `<fenv.h>`, `<shlib-compat.h>`.
- Integration role: ABI compatibility where exceptions are modeled perpetually clear.
- Risks/study notes: Ignores inputs (`flagp`, `excepts`), so semantic fidelity is intentionally absent.

### `sources/base-system/glibc/math/ftestexcept.c`
- Purpose: Stub current exception-test function.
- Key symbols/config: `__fetestexcept(int)` returns `0`; weak alias and hidden defs.
- Dependencies: `<fenv.h>`.
- Integration role: Uniform “no exceptions set” backend behavior.
- Risks/study notes: Could hide real hardware exceptions if this backend is selected incorrectly.

### `sources/base-system/glibc/math/gen-auto-libm-tests.c`
- Purpose: Generator that computes expected libm test outputs using MPFR/MPC across formats and rounding modes.
- Key symbols/config: format tables (`fp_formats`), rounding table (`rounding_modes`), exception enums/flags, `test_function` catalog with calc method dispatch, parsing/expansion of input tests, output of `auto-libm-test-out-*`.
- Dependencies: GMP/MPFR/MPC libraries and standard C runtime.
- Integration role: Authoritative oracle builder for extensive libm conformance test vectors and flag/errno expectations.
- Risks/study notes: Very complex combinatorial expansion and conditional-flag logic; high regression risk from parser/format assumptions; requires current MPFR/MPC behavior consistency.

### `sources/base-system/glibc/math/gen-fromfp-tests-inputs`
- Purpose: Data file defining canonical and edge-case inputs for fromfp-family test generation.
- Key symbols/config: line types `i` (integer/range width), `t` (non-integer with positional rounding class), conditional blocks on `MANT_DIG`/`MAX_EXP`, `c23` delimiter.
- Dependencies: Consumed by `gen-fromfp-tests.py`.
- Integration role: Encodes range boundaries, tie cases, ulp-adjacent values, overflow-dependent-on-rounding scenarios.
- Risks/study notes: Dense manual dataset; maintenance errors here silently skew generated tests across multiple functions.

### `sources/base-system/glibc/math/gen-fromfp-tests.py`
- Purpose: Expands `gen-fromfp-tests-inputs` into concrete `TEST_*` macro lines for fromfp variants.
- Key symbols/config: compat mode (`compat_` prefix), invalid-result policy (`IGNORE` vs `qnan_value`), rounding map logic, width list generation including `UINT_MAX`.
- Dependencies: Python 3, stdin input data format.
- Integration role: Automates large matrix of rounding/width/unsigned/signed expectations for libm test sources.
- Risks/study notes: Logic is encoding-heavy; subtle mistakes in width thresholds or tie-handling propagate broadly.

### `sources/base-system/glibc/math/gen-libm-test.py`
- Purpose: Generates libm C test files and ULP tables from `.inc`, auto-generated outputs, and ulps data files.
- Key symbols/config: `Ulps` class, rounding/flag/exception maps, parsing of `TEST_*` and `AUTO_TESTS_*`, condition conversion, `generate_testfile`, header/manual table emitters.
- Dependencies: Python 3 (`argparse`, `re`, filesystem).
- Integration role: Main glue script from declarative test definitions to compiled test artifacts.
- Risks/study notes: `main()` references `all_ulps` in `generate_err_table(all_ulps, ...)` without local definition (likely bug/unfinished path); script correctness is central to test build integrity.

### `sources/base-system/glibc/math/gen-tgmath-tests.py`
- Purpose: Generates exhaustive `<tgmath.h>` dispatch/type-selection tests across real/complex/integer/FloatN types.
- Key symbols/config: `Type` model and ordering rules, `combine_types`, conditional combinability checks, macro coverage via `add_all_tests`, runtime validator comparing expected called function and mantissa precision.
- Dependencies: Python 3, target compiler/type macros at compile-time of generated C.
- Integration role: Validates C99/C23/TS18661 tgmath overload-resolution behavior for glibc macros.
- Risks/study notes: Encodes nuanced type-order rules and GCC-version contingencies; high sensitivity to language-standard or compiler behavior changes.

### `sources/base-system/glibc/math/k_casinh_template.c`
- Purpose: Kernel complex asinh implementation for finite nonzero arguments, optionally adjusted for related function reuse.
- Key symbols/config: `__kernel_casinh(CFLOAT x, int adj)`, quadrant reduction, multiple region-specific formulas, use of `__csqrt`/`__clog`, sign restoration, underflow check.
- Dependencies: `<complex.h>`, `<math.h>`, `math_private.h`, `math-underflow.h`, `<float.h>`.
- Integration role: Numerically stable core used by higher-level complex inverse hyperbolic functions.
- Risks/study notes: Many branch regions tuned for cancellation/overflow control; boundary conditions (`ix==1`, tiny `rx`) are delicate and deserve focused tests.

### `sources/base-system/glibc/math/k_sincosl.c`
- Purpose: Placeholder file intentionally empty.
- Key symbols/config: none.
- Dependencies: none.
- Integration role: Build-system slot indicating no separate long-double kernel implementation needed here.
- Risks/study notes: Empty file may confuse source scanners; behavior is intentional.

### `sources/base-system/glibc/math/lgamma-compat.h`
- Purpose: Macro framework for ABI-compatible `lgamma`/`gamma` variants across symbol-version eras.
- Key symbols/config: `USE_AS_COMPAT`, `LGAMMA_OLD_VER/NEW_VER`, `BUILD_LGAMMA`, `LGFUNC`, `GAMMA_ALIAS`, `CALL_LGAMMA(...)` with `signgam`/`__signgam` handling and `_LIB_VERSION` checks.
- Dependencies: `math-svid-compat.h`, `shlib-compat.h`.
- Integration role: Ensures old binaries keep historical `signgam` and SVID semantics while new ones follow modern behavior.
- Risks/study notes: Compatibility matrix is subtle; wrong macro setup can create ABI or namespace regressions.

### `sources/base-system/glibc/math/libm-test-acos.inc`
- Purpose: Test specification for `acos`.
- Key symbols/config: `TEST_f_f` special-value/domain cases, `AUTO_TESTS_f_f(acos)`, `ALL_RM_TEST`.
- Dependencies: `libm-test-driver.c` and auto-generated test machinery.
- Integration role: Mixes explicit edge cases with generated exhaustive cases.
- Risks/study notes: Domain-error expectations (`|x|>1`) are explicit; generated tests provide rounding coverage.

### `sources/base-system/glibc/math/libm-test-acosh.inc`
- Purpose: Test specification for `acosh`.
- Key symbols/config: invalid region `x<1`, infinities/NaNs, `AUTO_TESTS_f_f(acosh)`.
- Dependencies: shared test driver.
- Integration role: Confirms domain handling and exception/errno contracts.
- Risks/study notes: Extensive explicit invalid-input list reduces ambiguity for boundary behavior.

### `sources/base-system/glibc/math/libm-test-acospi.inc`
- Purpose: Test specification for C23/TS-style `acospi`.
- Key symbols/config: mirrors `acos` semantics but scaled by π, includes `AUTO_TESTS_f_f(acospi)`.
- Dependencies: test driver + auto tests.
- Integration role: Validates newly added function behavior and exception parity with `acos`.
- Risks/study notes: Newer API surface; portability across architectures/compiler libm combos needs watch.

### `sources/base-system/glibc/math/libm-test-asin.inc`
- Purpose: Test specification for `asin`.
- Key symbols/config: explicit NaN/sNaN/domain `|x|>1` checks + `AUTO_TESTS_f_f(asin)`.
- Dependencies: test harness macros.
- Integration role: Baseline correctness and error semantics.
- Risks/study notes: Similar to `acos`; ensures invalid exception and `EDOM` mapping consistency.

### `sources/base-system/glibc/math/libm-test-asinh.inc`
- Purpose: Test specification for `asinh`.
- Key symbols/config: finite/inf/NaN/sNaN core expectations, `AUTO_TESTS_f_f(asinh)`.
- Dependencies: shared harness.
- Integration role: Lightweight explicit smoke cases plus generated coverage.
- Risks/study notes: Fewer explicit corner cases than some peers; relies more on auto-generated matrix.

### `sources/base-system/glibc/math/libm-test-asinpi.inc`
- Purpose: Test specification for `asinpi`.
- Key symbols/config: domain and NaN behavior akin to `asin`, with `AUTO_TESTS_f_f(asinpi)`.
- Dependencies: test driver.
- Integration role: Validates π-scaled inverse-sine function contract.
- Risks/study notes: File header has leading whitespace oddity; functionally harmless but style-noisy.

### `sources/base-system/glibc/math/libm-test-atan.inc`
- Purpose: Test specification for `atan`.
- Key symbols/config: NaN/sNaN handling and `AUTO_TESTS_f_f(atan)`.
- Dependencies: harness/auto tests.
- Integration role: Minimal manual cases, broad generated rounding coverage.
- Risks/study notes: Manual section intentionally small because domain is unrestricted.

### `sources/base-system/glibc/math/libm-test-atan2.inc`
- Purpose: Extensive manual test set for `atan2(y,x)` special-value combinations.
- Key symbols/config: huge matrix over qNaN/sNaN/±inf/±0/sign variants; `AUTO_TESTS_ff_f(atan2)`.
- Dependencies: test driver and auto outputs.
- Integration role: Encodes branch-cut/sign conventions and NaN-propagation policy not trivial to infer automatically.
- Risks/study notes: High maintenance burden due to size/repetition; easy to introduce duplicate or inconsistent cases.

### `sources/base-system/glibc/math/libm-test-atan2pi.inc`
- Purpose: Extensive special-case tests for `atan2pi`, including quadrant constants in units of π.
- Key symbols/config: explicit expectations for infinities and sign-zero cases (e.g., ±0, ±0.25, ±0.5, ±1), large NaN matrix, `AUTO_TESTS_ff_f(atan2pi)`.
- Dependencies: shared harness.
- Integration role: Validates function-specific scaling and branch semantics beyond generic `atan2`.
- Risks/study notes: Similar complexity risks as `atan2.inc`; correctness depends on consistent sign conventions.

### `sources/base-system/glibc/math/libm-test-atanh.inc`
- Purpose: Test specification for `atanh`.
- Key symbols/config: poles at ±1 -> ±inf with divide-by-zero; invalid for `|x|>1`; auto tests.
- Dependencies: test harness.
- Integration role: Ensures domain/pole exception and errno behavior.
- Risks/study notes: Explicitly asserts `ERANGE` on pole and `EDOM` on out-of-domain; these are critical ABI-visible behaviors.

### `sources/base-system/glibc/math/libm-test-atanpi.inc`
- Purpose: Test specification for `atanpi`.
- Key symbols/config: ±inf map to ±0.5, NaN/sNaN handling, auto tests.
- Dependencies: harness.
- Integration role: Confirms π-scaled output normalization.
- Risks/study notes: Small manual set; depends on auto tests for deeper rounding stress.

### `sources/base-system/glibc/math/libm-test-cabs.inc`
- Purpose: Test specification for complex magnitude `cabs`.
- Key symbols/config: checks `cabs` as `hypot(x,y)`, infinities and NaNs, `AUTO_TESTS_c_f(cabs)`.
- Dependencies: complex test driver macros.
- Integration role: Validates complex-to-real reduction semantics.
- Risks/study notes: Contains duplicated line (`minus_infty, qnan_value`) likely intentional but worth cleanup review.

### `sources/base-system/glibc/math/libm-test-cacos.inc`
- Purpose: Test specification for complex arccos.
- Key symbols/config: extensive branch/special-value expectations; constants like `lit_pi_4_d`, `lit_pi_2_d`; `IGNORE_ZERO_INF_SIGN` and optional invalid flags; auto tests.
- Dependencies: complex test harness and constants from driver.
- Integration role: Verifies principal-value selection, infinities, NaN behavior for complex branch cuts.
- Risks/study notes: Complex-analytic branch behavior is subtle; manual cases are essential and should track standards defect resolutions.

### `sources/base-system/glibc/math/libm-test-cacosh.inc`
- Purpose: Test specification for complex arccosh.
- Key symbols/config: special infinities/zeros/NaNs, noted unspecified sign case comment from WG14 discussion, `AUTO_TESTS_c_c(cacosh)`.
- Dependencies: complex harness.
- Integration role: Confirms principal branch and implementation-defined/unspecified behavior handling.
- Risks/study notes: File explicitly documents standard ambiguity (imaginary sign for certain NaN inputs); test infrastructure limitations are acknowledged.

