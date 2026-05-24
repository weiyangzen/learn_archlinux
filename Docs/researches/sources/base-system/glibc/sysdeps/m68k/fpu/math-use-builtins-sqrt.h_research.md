# Research: sources/base-system/glibc/sysdeps/m68k/fpu/math-use-builtins-sqrt.h

Source group: `group-002776-585f71c44f8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/fclrexcpt.c`
- Purpose: Implements `__feclearexcept(int excepts)` to clear selected FP exception flags in `fpsr`.
- Important symbols/configuration: `FE_ALL_EXCEPT` masking; inline asm reads/writes `%/fpsr`; `libm_hidden_def`, `versioned_symbol`, and GLIBC_2_1 compat aliasing.
- Dependencies: `<fenv.h>`, `<shlib-compat.h>`, m68k FPU register ABI.
- Integration role: Backend for `feclearexcept` on m68k, with symbol-version compatibility across old/new libm ABI.
- Risks: Always returns success; no validation beyond masking; direct register RMW can be sensitive to async signal timing.
- Study notes: Exception bits are treated as directly representable in `fexcept_t` low bits.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/fedisblxcpt.c`
- Purpose: Implements `fedisableexcept(int excepts)` to disable exception traps.
- Important symbols/configuration: Reads FP control register via `%!`; enable mask is extracted as `(fpcr >> 6) & FE_ALL_EXCEPT`; clears `excepts << 6`.
- Dependencies: `<fenv.h>`, m68k FPCR bit layout.
- Integration role: GNU extension API for dynamic trap-mask control.
- Risks: Semantics depend on architecture-specific bit placement; no error reporting path.
- Study notes: Return value is previous enabled-exception set (`old_exc`), not success/failure.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/feenablxcpt.c`
- Purpose: Implements `feenableexcept(int excepts)` to enable exception traps.
- Important symbols/configuration: Same FPCR scheme as disable path; sets `excepts << 6`; returns previous mask.
- Dependencies: `<fenv.h>`, m68k FPCR encoding.
- Integration role: Companion to `fedisableexcept`/`fegetexcept` for non-ISO exception-mask management.
- Risks: No handling for unsupported bits beyond `FE_ALL_EXCEPT` masking.
- Study notes: Symmetric with `fedisableexcept`; only differs in bit operation (`|=` vs `&=~`).

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/fegetenv.c`
- Purpose: Implements `__fegetenv(fenv_t *envp)` to snapshot full FP environment.
- Important symbols/configuration: `__mcoldfire__` path uses individual `fmove` for `fpcr/fpsr/fpiar`; non-ColdFire uses bulk `fmovem`.
- Dependencies: `<fenv.h>`, `<shlib-compat.h>`, `fenv_t` internal layout assumptions.
- Integration role: Core C fenv primitive with symbol versioning (`GLIBC_2_2`) and `GLIBC_2_1` compat symbol.
- Risks: Correctness relies on register-to-`fenv_t` field ordering/packing compatibility.
- Study notes: Always returns `0`; no null-pointer checks (caller contract).

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/fegetexcept.c`
- Purpose: Implements `fegetexcept(void)` to report currently enabled exception traps.
- Important symbols/configuration: Reads FPCR via `%!`; returns `(exc >> 6) & FE_ALL_EXCEPT`.
- Dependencies: `<fenv.h>`, m68k exception-enable bit mapping.
- Integration role: Query side of GNU trap-enable API trio.
- Risks: Non-standard function (portability caveat outside GNU/glibc environments).
- Study notes: Lightweight single-register read; no side effects.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/fegetmode.c`
- Purpose: Implements `fegetmode(femode_t *modep)` to capture control mode state.
- Important symbols/configuration: Uses `_FPU_GETCW(*modep)` macro; only control word, not full environment.
- Dependencies: `<fenv.h>`, `<fpu_control.h>`.
- Integration role: Newer mode-only API (separate from full `fenv_t` save/restore).
- Risks: Narrow scope can be misused if caller expects exception flags/status too.
- Study notes: Minimal wrapper; returns `0` unconditionally.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/fegetround.c`
- Purpose: Implements `__fegetround(void)` to read current rounding mode.
- Important symbols/configuration: Reads FPCR via `%!`; returns `fpcr & FE_UPWARD`; weak alias exported as `fegetround`.
- Dependencies: `<fenv.h>`, libm symbol-hiding/alias macros.
- Integration role: Standard C rounding query for m68k backend.
- Risks: Assumes rounding mode bits are fully represented by `FE_UPWARD` mask.
- Study notes: No transformation to enum; raw masked value returned.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/feholdexcpt.c`
- Purpose: Implements `__feholdexcept(fenv_t *envp)` (save env, clear flags, disable traps).
- Important symbols/configuration: Saves env (`fmovem` or ColdFire per-register moves); clears `fpsr` exception bits; clears FPCR enable bits `FE_ALL_EXCEPT << 6`.
- Dependencies: `<fenv.h>`, m68k `fpcr/fpsr/fpiar` behavior.
- Integration role: Standard C function used around numerically sensitive regions.
- Risks: No explicit null checks; direct register writes can interact with async contexts.
- Study notes: “Non-stop” mode here is represented by clearing exception-enable bits.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/fesetenv.c`
- Purpose: Implements `__fesetenv(const fenv_t *envp)` with special handling for default/nomask env constants.
- Important symbols/configuration: Starts from current env, clears mutable bits, then applies:
  - `FE_DFL_ENV`: keep cleared baseline.
  - `FE_NOMASK_ENV`: enable all exceptions (`FE_ALL_EXCEPT << 6`).
  - Otherwise import caller’s exception enables + rounding bits and exception status flags.
  Uses ColdFire/non-ColdFire write paths.
- Dependencies: `<fenv.h>`, `<shlib-compat.h>`, `__fesetenv` symbol versioning.
- Integration role: Central environment restore primitive used by higher-level fenv APIs.
- Risks: Intentionally does not fully trust/copy all saved fields; behavior is subtle if caller expects raw full-image restore.
- Study notes: Keeps current `fpiar` baseline in temp path; only selected fields are replaced from `envp`.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/fesetexcept.c`
- Purpose: Implements `fesetexcept(int excepts)` to set sticky exception flags.
- Important symbols/configuration: Reads `fpsr`, ORs `excepts & FE_ALL_EXCEPT`, writes back.
- Dependencies: `<fenv.h>`.
- Integration role: Complements clear/test/get/set-flag APIs for explicit flag manipulation.
- Risks: Sets status flags without raising traps directly; caller may misread semantic difference from `feraiseexcept`.
- Study notes: Very direct status-bit setter, always returns `0`.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/fesetmode.c`
- Purpose: Implements `fesetmode(const femode_t *modep)` for mode-only restore.
- Important symbols/configuration: Accepts `FE_DFL_MODE` sentinel mapped to `_FPU_DEFAULT`; otherwise applies `*modep` via `_FPU_SETCW`.
- Dependencies: `<fenv.h>`, `<fpu_control.h>`.
- Integration role: Pairs with `fegetmode` for lightweight control-word save/restore.
- Risks: Does not manage exception status flags/environment state beyond control word.
- Study notes: Useful when full `fesetenv` overhead/semantics are not desired.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/fesetround.c`
- Purpose: Implements `__fesetround(int round)` to update rounding mode.
- Important symbols/configuration: Validates `round` with `round & ~FE_UPWARD`; updates FPCR rounding bits only; weak alias `fesetround`.
- Dependencies: `<fenv.h>`, m68k FPCR format.
- Integration role: Standard C rounding setter for architecture-specific backend.
- Risks: Returns `1` (not `errno`) on invalid mode; callers must check return explicitly.
- Study notes: Read-modify-write preserves unrelated control bits.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/feupdateenv.c`
- Purpose: Implements `__feupdateenv(const fenv_t *envp)` (restore env then re-raise previously set exceptions).
- Important symbols/configuration: Saves `fpsr & FE_ALL_EXCEPT`, calls `__fesetenv(envp)`, then `__feraiseexcept(saved)`.
- Dependencies: `<fenv.h>`, internal `__fesetenv` and `__feraiseexcept`, symbol compat/version macros.
- Integration role: Standard C function preserving exception history across env restoration.
- Risks: Assumes `fexcept_t` representation matches `FE_*` bit values (explicitly noted in comment).
- Study notes: Common pattern for preserving sticky flags during env transitions.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/fgetexcptflg.c`
- Purpose: Implements `__fegetexceptflag(fexcept_t *flagp, int excepts)` to capture selected exception flags.
- Important symbols/configuration: Reads `fpsr`; stores `fpsr & excepts & FE_ALL_EXCEPT`; GLIBC_2_1 compat + GLIBC_2_2 versioning.
- Dependencies: `<fenv.h>`, `<shlib-compat.h>`.
- Integration role: Standard C flag snapshot primitive used with `fesetexceptflag`.
- Risks: No pointer validation; blindly writes through `flagp`.
- Study notes: Captures raw masked representation, not normalized boolean set.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/fsetexcptflg.c`
- Purpose: Implements `__fesetexceptflag(const fexcept_t *flagp, int excepts)` to restore selected exception flags.
- Important symbols/configuration: RMW on `fpsr`; clears target bits then ORs `*flagp & excepts & FE_ALL_EXCEPT`; symbol compat/versioning included.
- Dependencies: `<fenv.h>`, `<math.h>`, `<shlib-compat.h>`.
- Integration role: Partner to `fegetexceptflag` for save/restore of sticky status bits.
- Risks: Trusts bit pattern in `*flagp` after masking; no trapping side effects.
- Study notes: Touches only selected exception bits, preserving unrelated status fields.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/ftestexcept.c`
- Purpose: Implements `__fetestexcept(int excepts)` to test which requested exception flags are currently set.
- Important symbols/configuration: Reads `fpsr`; returns `fpsr & excepts & FE_ALL_EXCEPT`; weak alias to `fetestexcept`.
- Dependencies: `<fenv.h>`, libm hidden/alias macros.
- Integration role: Standard C query primitive used by math/runtime checks.
- Risks: None beyond architecture-specific interpretation of status bits.
- Study notes: Pure read-only check; no environment mutation.

### FILE: `sources/base-system/glibc/sysdeps/m68k/fpu/math-use-builtins-sqrt.h`
- Purpose: Per-target configuration deciding which `sqrt*` variants may use compiler builtins.
- Important symbols/configuration: `USE_SQRT_BUILTIN=1`, `USE_SQRTF_BUILTIN=1`, `USE_SQRTL_BUILTIN=0`, `USE_SQRTF128_BUILTIN=0`.
- Dependencies: Consumed by glibc/libm math build templates and compiler builtin availability.
- Integration role: Tunes performance/accuracy tradeoff by type for m68k.
- Risks: Wrong toggles could change precision, exception behavior, or ABI expectations for long double/float128 paths.
- Study notes: Choice suggests confidence in builtin `sqrt/sqrtf` behavior, but conservative fallback for `sqrtl` and `sqrtf128`.

