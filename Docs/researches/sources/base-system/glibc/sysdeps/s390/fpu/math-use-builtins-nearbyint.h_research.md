# Research: sources/base-system/glibc/sysdeps/s390/fpu/math-use-builtins-nearbyint.h

Source group: `group-003006-2952673cb758`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/s390/fpu/e_sqrtl.c`
Purpose: s390-specific `long double` square root entrypoint.  
Key symbols/config: `__ieee754_sqrtl`, inline asm `sqxbr`, `libm_alias_finite(__ieee754_sqrtl, __sqrtl)`.  
Dependencies: `math_private.h`, `libm-alias-finite.h`.  
Integration role: hardware-backed implementation used by libm symbol plumbing.  
Risks/study notes: behavior depends on FPU exception/rounding state; no software fallback in this file.

### `sources/base-system/glibc/sysdeps/s390/fpu/fclrexcpt.c`
Purpose: clear selected floating-point exception flags in current environment.  
Key symbols/config: `__feclearexcept`, `FE_ALL_EXCEPT`, `FPC_FLAGS_SHIFT`, `FPC_DXC_SHIFT`, `FPC_NOT_FPU_EXCEPTION`.  
Dependencies: `fenv_libc.h`, `fpu_control.h` (`_FPU_GETCW/_FPU_SETCW`).  
Integration role: arch backend for standard `feclearexcept` plus hidden/weak aliases.  
Risks/study notes: DXC handling is conditional; understanding s390 DXC semantics is essential.

### `sources/base-system/glibc/sysdeps/s390/fpu/fedisblxcpt.c`
Purpose: disable trap-enable bits for selected exceptions.  
Key symbols/config: `fedisableexcept`, `FPC_EXCEPTION_MASK`, `FPC_EXCEPTION_MASK_SHIFT`.  
Dependencies: `fenv_libc.h`, `fpu_control.h`.  
Integration role: returns old enabled-mask while writing new control word.  
Risks/study notes: only `FE_ALL_EXCEPT` bits are acted on; caller must interpret return mask.

### `sources/base-system/glibc/sysdeps/s390/fpu/feenablxcpt.c`
Purpose: enable trap bits for selected exceptions.  
Key symbols/config: `feenableexcept`, same mask/shift logic as disable path.  
Dependencies: `fenv_libc.h`, `fpu_control.h`.  
Integration role: counterpart to `fedisableexcept`; returns previous enable state.  
Risks/study notes: enabling traps can change runtime signal behavior immediately.

### `sources/base-system/glibc/sysdeps/s390/fpu/fegetenv.c`
Purpose: snapshot current FP environment into `fenv_t`.  
Key symbols/config: `__fegetenv`, stores to `envp->__fpc`.  
Dependencies: `fenv_libc.h`, `fpu_control.h`.  
Integration role: base implementation of `fegetenv` with hidden/weak aliases.  
Risks/study notes: only raw control word saved; correctness depends on `fenv_t` layout contract.

### `sources/base-system/glibc/sysdeps/s390/fpu/fegetexcept.c`
Purpose: report currently enabled FP exception traps.  
Key symbols/config: `fegetexcept`, extracts `(exc & FPC_EXCEPTION_MASK) >> SHIFT`.  
Dependencies: `fenv_libc.h`, `fpu_control.h`.  
Integration role: low-level query API used by fenv consumers.  
Risks/study notes: returns enable mask, not raised status flags.

### `sources/base-system/glibc/sysdeps/s390/fpu/fegetmode.c`
Purpose: snapshot current FP control “mode” (`femode_t`).  
Key symbols/config: `fegetmode`, `_FPU_GETCW(*modep)`.  
Dependencies: `fenv.h`, `fpu_control.h`.  
Integration role: GNU mode API backend.  
Risks/study notes: stores full control word representation; portability is arch-specific.

### `sources/base-system/glibc/sysdeps/s390/fpu/fegetround.c`
Purpose: return current rounding mode.  
Key symbols/config: `__fegetround`, `get_rounding_mode()`.  
Dependencies: `get-rounding-mode.h`.  
Integration role: standard `fegetround` wrapper with alias visibility macros.  
Risks/study notes: correctness delegated to `get-rounding-mode.h` bit extraction.

### `sources/base-system/glibc/sysdeps/s390/fpu/feholdexcpt.c`
Purpose: save env and enter non-trapping/cleared-exception hold state.  
Key symbols/config: `__feholdexcept`, `libc_feholdexcept_s390`.  
Dependencies: `fenv_private.h`.  
Integration role: thin wrapper over shared s390 inline helper.  
Risks/study notes: semantics entirely defined in helper; check helper for trap-mask + flag clearing details.

### `sources/base-system/glibc/sysdeps/s390/fpu/fenv_libc.h`
Purpose: s390 FPC bit definitions used by fenv/libm internals.  
Key symbols/config: `FPC_*_MASK`, shifts, `FPC_NOT_FPU_EXCEPTION`, `FPC_VALID_MASK`.  
Dependencies: `fenv.h`.  
Integration role: central constants header for all s390 fenv operations.  
Risks/study notes: these constants are ABI-critical; any mismatch breaks exception/rounding logic globally.

### `sources/base-system/glibc/sysdeps/s390/fpu/fenv_private.h`
Purpose: main s390 private fenv implementation helpers (inline).  
Key symbols/config: `libc_feholdexcept_s390`, `libc_fesetround_s390` (`srnm`), `libc_fetestexcept_s390`, `libc_feupdateenv_test_s390`, `libc_handle_user_fenv_s390`, RM context helpers, `HAVE_RM_CTX`.  
Dependencies: `fenv.h`, `fenv_libc.h`, `fpu_control.h`, `__feraiseexcept`, `include_next <fenv_private.h>`.  
Integration role: shared backend used by multiple public APIs; encapsulates s390-specific control-word and DXC behavior.  
Risks/study notes: most subtle file in this set; review exception-merge/raise ordering and FE_DFL_ENV/FE_NOMASK_ENV handling carefully.

### `sources/base-system/glibc/sysdeps/s390/fpu/fesetenv.c`
Purpose: install a full floating-point environment.  
Key symbols/config: `__fesetenv`, `libc_handle_user_fenv_s390`, `libc_fesetenv_s390`.  
Dependencies: `fenv_private.h`.  
Integration role: public `fesetenv` implementation, including special env constants mapping.  
Risks/study notes: special pointers (`FE_DFL_ENV`, `FE_NOMASK_ENV`) are normalized first; this is intentional ABI behavior.

### `sources/base-system/glibc/sysdeps/s390/fpu/fesetexcept.c`
Purpose: set specified exception status flags.  
Key symbols/config: `fesetexcept`, writes into `FPC_FLAGS_SHIFT`.  
Dependencies: `fenv.h`, `fpu_control.h`, `fenv_libc.h`.  
Integration role: explicit flag-setting API for s390.  
Risks/study notes: does not update DXC field here; compare with `fesetexceptflag` behavior for nuanced differences.

### `sources/base-system/glibc/sysdeps/s390/fpu/fesetmode.c`
Purpose: install control modes while preserving current status fields.  
Key symbols/config: `FPC_STATUS` (`FLAGS|DXC`), `FE_DFL_MODE`, `_FPU_DEFAULT`.  
Dependencies: `fenv.h`, `fpu_control.h`, `fenv_libc.h`.  
Integration role: GNU `fesetmode` backend.  
Risks/study notes: intentionally preserves status bits; mode writes are masked to avoid clobbering runtime exception history.

### `sources/base-system/glibc/sysdeps/s390/fpu/fesetround.c`
Purpose: set rounding mode with validation.  
Key symbols/config: `__fesetround`, validity check `(round | FPC_RM_MASK) != FPC_RM_MASK`, `libc_fesetround_s390`.  
Dependencies: `fenv_private.h`.  
Integration role: standard `fesetround` entrypoint.  
Risks/study notes: returns `1` for invalid mode; uses direct s390 asm path via helper.

### `sources/base-system/glibc/sysdeps/s390/fpu/feupdateenv.c`
Purpose: restore env and re-raise pending exceptions per C fenv semantics.  
Key symbols/config: `__feupdateenv`, `libc_feupdateenv_s390`, env normalization helper.  
Dependencies: `fenv_private.h`.  
Integration role: wrapper over core merge/raise logic implemented inline in helper header.  
Risks/study notes: raised exceptions depend on enabled-mask in new env; subtle trap behavior comes from helper logic.

### `sources/base-system/glibc/sysdeps/s390/fpu/fgetexcptflg.c`
Purpose: capture current exception flags into `fexcept_t`.  
Key symbols/config: `fegetexceptflag`, `libc_fetestexcept_s390(excepts)`.  
Dependencies: `fenv_private.h`.  
Integration role: public flag snapshot API.  
Risks/study notes: result is masked by requested exceptions; includes DXC-derived bits through helper.

### `sources/base-system/glibc/sysdeps/s390/fpu/fix-fp-int-compare-invalid.h`
Purpose: compiler-version gate for workaround of missing invalid exceptions in FP compares.  
Key symbols/config: `FIX_COMPARE_INVALID` based on `__GNUC_PREREQ(10,0)`.  
Dependencies: GCC version macros.  
Integration role: toggles whether higher-level math templates need explicit `feraiseexcept(FE_INVALID)` workaround.  
Risks/study notes: toolchain-sensitive; wrong detection can cause missing or duplicated invalid signaling.

### `sources/base-system/glibc/sysdeps/s390/fpu/fpu_control.h`
Purpose: raw s390 FPU control word interface.  
Key symbols/config: `_FPU_GETCW` (`efpc`), `_FPU_SETCW` (`sfpc`), `_FPU_DEFAULT`, `_FPU_RESERVED`, `fpu_control_t`, `__fpu_control`.  
Dependencies: `features.h`, inline asm.  
Integration role: foundational hardware access layer for all other files here.  
Risks/study notes: any misuse of reserved bits or wrong asm constraints would affect global FP behavior.

### `sources/base-system/glibc/sysdeps/s390/fpu/fraiseexcpt.c`
Purpose: raise requested FP exceptions by executing operations that trigger them.  
Key symbols/config: `__feraiseexcept`, helper ops `fexceptdiv/fexceptadd`, optional `fexceptround` (`ledbra`) under `HAVE_S390_MIN_Z196_ZARCH_ASM_SUPPORT`.  
Dependencies: `fenv_libc.h`, `float.h`, `math.h`.  
Integration role: canonical exception-raising primitive used by other fenv flows.  
Risks/study notes: exception order is deliberate (invalid → div0 → overflow/underflow → inexact); z196 path avoids spurious inexact in overflow/underflow cases.

### `sources/base-system/glibc/sysdeps/s390/fpu/fsetexcptflg.c`
Purpose: restore selected exception flags from saved representation.  
Key symbols/config: `fesetexceptflag`, clears then sets `FPC_FLAGS_SHIFT`; conditional DXC clearing via `FPC_NOT_FPU_EXCEPTION`.  
Dependencies: `fenv_libc.h`, `math.h`, `fpu_control.h`.  
Integration role: paired with `fegetexceptflag` for save/restore semantics.  
Risks/study notes: writes full control word (no separate status register), so careful masking is critical.

### `sources/base-system/glibc/sysdeps/s390/fpu/ftestexcept.c`
Purpose: test currently raised exceptions.  
Key symbols/config: `__fetestexcept`, `libc_fetestexcept_s390`.  
Dependencies: `fenv_private.h`.  
Integration role: public `fetestexcept` backend with symbol aliasing.  
Risks/study notes: delegated helper merges flag and DXC information.

### `sources/base-system/glibc/sysdeps/s390/fpu/get-rounding-mode.h`
Purpose: inline utility to read current rounding mode from FPC.  
Key symbols/config: `get_rounding_mode`, `FPC_RM_MASK`.  
Dependencies: `fenv.h`, `fenv_libc.h`, `fpu_control.h`.  
Integration role: used by `fegetround` and internal rounding queries.  
Risks/study notes: assumes mask maps directly to public rounding constants.

### `sources/base-system/glibc/sysdeps/s390/fpu/math-barriers.h`
Purpose: optimization/evaluation barriers for FP expressions on s390 (including vector-register variants).  
Key symbols/config: `ASM_CONSTRAINT_VR`, `ASM_LONG_DOUBLE_IN_VR`, `math_opt_barrier`, `math_force_eval`, `HAVE_S390_VX_GCC_SUPPORT`, `__LONG_DOUBLE_VX__`.  
Dependencies: compiler builtins and asm constraints.  
Integration role: prevents undesired reordering/elision of FP ops in libm codegen-sensitive paths.  
Risks/study notes: compiler-version/register-class interactions are delicate, especially for `_Float128`/`long double`.

### `sources/base-system/glibc/sysdeps/s390/fpu/math-use-builtins-ceil.h`
Purpose: per-type enable flags for ceil builtins.  
Key symbols/config: `USE_CEIL*` macros gated by z196 + GCC>=8 for f128.  
Dependencies: `HAVE_S390_MIN_Z196_ZARCH_ASM_SUPPORT`, `__GNUC_PREREQ`.  
Integration role: build-time dispatch control for generic math templates.  
Risks/study notes: wrong gating can regress correctness/perf on older toolchains.

### `sources/base-system/glibc/sysdeps/s390/fpu/math-use-builtins-floor.h`
Purpose: builtin-use policy for floor family.  
Key symbols/config: `USE_FLOOR*` macros with same z196/GCC gating pattern.  
Dependencies: same as ceil header.  
Integration role: compile-time selection in shared math code.  
Risks/study notes: f128 support explicitly depends on compiler capability check.

### `sources/base-system/glibc/sysdeps/s390/fpu/math-use-builtins-fma.h`
Purpose: builtin-use policy for fma family.  
Key symbols/config: `USE_FMA_BUILTIN=1`, `USE_FMAF_BUILTIN=1`, `USE_FMAL_BUILTIN=0`, `USE_FMAF128_BUILTIN=0`.  
Dependencies: macro-only config header.  
Integration role: steers template selection for FMA implementations by type.  
Risks/study notes: long-double and f128 intentionally avoid builtin path here.

### `sources/base-system/glibc/sysdeps/s390/fpu/math-use-builtins-nearbyint.h`
Purpose: builtin-use policy for nearbyint family.  
Key symbols/config: `USE_NEARBYINT*` macros, z196 + GCC>=8 gating for f128.  
Dependencies: feature/version macros.  
Integration role: compile-time feature switch for math templates.  
Risks/study notes: behavior differs by target CPU baseline and compiler.

### `sources/base-system/glibc/sysdeps/s390/fpu/math-use-builtins-rint.h`
Purpose: builtin-use policy for rint family.  
Key symbols/config: `USE_RINT*` macros with same conditional pattern.  
Dependencies: feature/version macros.  
Integration role: controls whether generic code uses compiler builtins.  
Risks/study notes: impacts exception/rounding semantics if builtin lowering differs.

### `sources/base-system/glibc/sysdeps/s390/fpu/math-use-builtins-round.h`
Purpose: builtin-use policy for round family.  
Key symbols/config: `USE_ROUND*` macros with z196/GCC checks.  
Dependencies: feature/version macros.  
Integration role: dispatch knob for template-based round implementations.  
Risks/study notes: f128 path only enabled on newer GCC.

### `sources/base-system/glibc/sysdeps/s390/fpu/math-use-builtins-sqrt.h`
Purpose: builtin-use policy for sqrt family.  
Key symbols/config: `USE_SQRT_BUILTIN=1`, `USE_SQRTF_BUILTIN=1`, `USE_SQRTL_BUILTIN=0`, `USE_SQRTF128_BUILTIN=0`.  
Dependencies: macro-only config.  
Integration role: chooses builtin for float/double but not long-double/f128.  
Risks/study notes: aligns with dedicated `e_sqrtl.c` asm implementation.

### `sources/base-system/glibc/sysdeps/s390/fpu/math-use-builtins-trunc.h`
Purpose: builtin-use policy for trunc family.  
Key symbols/config: `USE_TRUNC*` macros with z196/GCC gating.  
Dependencies: feature/version macros.  
Integration role: compile-time switch in shared trunc templates.  
Risks/study notes: target baseline directly controls optimization path availability.

### `sources/base-system/glibc/sysdeps/s390/fpu/math_private.h`
Purpose: s390 math-private augmentations for optimized int-conversion helpers.  
Key symbols/config: `TOINT_INTRINSICS`, `roundtoint` (`fidbra`), `converttoint` (`cfdbra`), `include_next <math_private.h>`.  
Dependencies: `stdint.h`, `math.h`, z196 feature macro.  
Integration role: injects arch-tuned helpers before falling through to generic math-private defs.  
Risks/study notes: relies on precise instruction modes (ties-away, suppress inexact).

### `sources/base-system/glibc/sysdeps/s390/fpu/s_llrint.c`
Purpose: s390 `llrint(double)` optimized implementation.  
Key symbols/config: `__llrint`, asm `cgdbra` with two-pass (suppress inexact then redo), `libm_alias_double`.  
Dependencies: `math.h`, z196 feature macro; fallback include for non-z196.  
Integration role: provides arch-accelerated conversion with correct inexact behavior in-range.  
Risks/study notes: condition-code (`jo`) path handles out-of-range/NaN; verify against generic fallback semantics.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_llrintf.c`
Purpose: s390 `llrintf(float)` optimized path.  
Key symbols/config: `__llrintf`, asm `cgebra` two-pass, `libm_alias_float`.  
Dependencies: `math.h`, z196 gating, fallback generic include.  
Integration role: float variant of `llrint` with same exception strategy.  
Risks/study notes: alias macro argument naming should be checked against libm alias macro conventions when auditing symbols.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_llrintl.c`
Purpose: s390 `llrintl` for `_Float128` long-double ABI.  
Key symbols/config: `__llrintl`, asm `cgxbra` two-pass, `libm_alias_ldouble`.  
Dependencies: `math.h`, `math_private.h`, z196 gating, fallback include.  
Integration role: long-double/f128 rounding-to-integer conversion backend.  
Risks/study notes: tightly coupled to s390 long-double-as-`_Float128` configuration.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_llround.c`
Purpose: s390 `llround(double)` implementation (ties away from zero).  
Key symbols/config: `__llround`, single `cgdbra` with M3=1/M4=4, alias macro.  
Dependencies: `math.h`, z196 gating, fallback include.  
Integration role: optimized non-current-rounding-mode variant.  
Risks/study notes: suppresses inexact by design; confirm this matches `llround` requirements.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_llroundf.c`
Purpose: s390 `llroundf(float)` optimized implementation.  
Key symbols/config: `__llroundf`, `cgebra` M3=1/M4=4, `libm_alias_float`.  
Dependencies: `math.h`, z196 gating.  
Integration role: float parallel to `s_llround.c`.  
Risks/study notes: same alias-convention audit note as other float wrappers.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_llroundl.c`
Purpose: s390 `llroundl` (`_Float128`) optimized implementation.  
Key symbols/config: `__llroundl`, `cgxbra` M3=1/M4=4, ldouble alias.  
Dependencies: `math.h`, `math_private.h`, z196 gating.  
Integration role: long-double branch for llround family.  
Risks/study notes: correctness depends on expected long-double type mapping.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_lrint.c`
Purpose: s390 `lrint(double)` optimized implementation.  
Key symbols/config: `__lrint`, `cgdbra` two-pass inexact handling, alias macro.  
Dependencies: `math.h`, z196 gating/fallback include.  
Integration role: `long`-width variant of rint-to-integer conversion.  
Risks/study notes: out-of-range/NaN path indicated by condition code; verify architecture-specific overflow behavior.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_lrintf.c`
Purpose: s390 `lrintf(float)` optimized implementation.  
Key symbols/config: `__lrintf`, `cgebra` two-pass, float alias macro.  
Dependencies: `math.h`, z196 gating/fallback include.  
Integration role: float variant in lrint family.  
Risks/study notes: same symbol-alias convention check as sibling files.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_lrintl.c`
Purpose: s390 `lrintl` for `_Float128` long-double ABI.  
Key symbols/config: `__lrintl`, `cgxbra` two-pass, ldouble alias macro.  
Dependencies: `math.h`, `math_private.h`, z196 gating/fallback include.  
Integration role: long-double lrint backend.  
Risks/study notes: ABI-specific type assumptions should be verified in broader s390 config.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_lround.c`
Purpose: s390 `lround(double)` implementation.  
Key symbols/config: `__lround`, `cgdbra` (ties-away, inexact suppressed), alias macro.  
Dependencies: `math.h`, z196 gating/fallback include.  
Integration role: `long` return-size round-to-int backend.  
Risks/study notes: fixed rounding mode independent of current FE rounding mode.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_lroundf.c`
Purpose: s390 `lroundf(float)` implementation.  
Key symbols/config: `__lroundf`, `cgebra` M3=1/M4=4, float alias macro.  
Dependencies: `math.h`, z196 gating/fallback include.  
Integration role: float version for lround family.  
Risks/study notes: maintain parity with double/ldouble implementations for edge cases.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_lroundl.c`
Purpose: s390 `lroundl` (`_Float128`) implementation.  
Key symbols/config: `__lroundl`, `cgxbra` M3=1/M4=4, ldouble alias macro.  
Dependencies: `math.h`, `math_private.h`, z196 gating/fallback include.  
Integration role: long-double endpoint for lround family.  
Risks/study notes: depends on z196 instruction availability and long-double ABI.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_roundeven.c`
Purpose: s390 `roundeven(double)` implementation.  
Key symbols/config: `__roundeven`, `fidbra` M3=4 (ties-to-even), `NO_MATH_REDIRECT`, alias macro.  
Dependencies: `math.h`, z196 gating/fallback include.  
Integration role: optimized IEEE-style round-to-nearest-even function.  
Risks/study notes: inexact suppressed via M4=4; confirm expected exception semantics.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_roundevenf.c`
Purpose: s390 `roundevenf(float)` implementation.  
Key symbols/config: `__roundevenf`, `fiebra` M3=4/M4=4, `NO_MATH_REDIRECT`, float alias macro.  
Dependencies: `math.h`, z196 gating/fallback include.  
Integration role: float counterpart of roundeven.  
Risks/study notes: keep behavior aligned with double/ldouble variants.

### `sources/base-system/glibc/sysdeps/s390/fpu/s_roundevenl.c`
Purpose: s390 `roundevenl` for `_Float128`.  
Key symbols/config: `__roundevenl`, `fixbra` M3=4/M4=4, `NO_MATH_REDIRECT`, ldouble alias macro.  
Dependencies: `math.h`, `math_private.h`, z196 gating/fallback include.  
Integration role: long-double roundeven backend.  
Risks/study notes: relies on `_Float128`-capable instruction path and matching symbol alias conventions.

