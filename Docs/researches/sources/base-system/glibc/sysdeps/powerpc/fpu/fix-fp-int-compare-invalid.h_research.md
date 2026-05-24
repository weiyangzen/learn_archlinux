# Research: sources/base-system/glibc/sysdeps/powerpc/fpu/fix-fp-int-compare-invalid.h

Source group: `group-002850-e11fce620df2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/Makefile`
- **Purpose:** Wires PowerPC FPU-specific pieces into `math` and `stdlib` subdir builds.
- **Key config:** Adds `fenv_const fe_nomask fe_mask t_sqrt` to `libm-support`; adds `tst-setcontext-fpscr` test in `stdlib`.
- **Integration role:** Build-time entry point that ensures runtime code in this folder is actually linked/tested.
- **Risks / study notes:** Missing OS overrides for `fe_mask/fe_nomask` still compile (as stubs), so runtime behavior can be degraded despite successful build.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/e_sqrt.c`
- **Purpose:** PowerPC `__ieee754_sqrt` implementation for `double`, with either builtin path or table+Newton/FMA path.
- **Key symbols/config:** `USE_SQRT_BUILTIN`, `__t_sqrt[1024]`, `relax_fenv_state`, `fegetenv_register`/`fesetenv_register`, `f_wash`, `libm_alias_finite`.
- **Dependencies:** `math_private.h`, `fenv_libc.h`, PowerPC FMA behavior, exception APIs.
- **Integration role:** Core libm sqrt backend; handles finite, denormals, infinities, negatives, and exception signaling.
- **Risks / study notes:** Numerically delicate scheduling and fenv manipulation; denormal recursive path depends on precise scaling constants; behavior differs by hardware support for `FE_INVALID_SQRT`.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fclrexcpt.c`
- **Purpose:** Implements `feclearexcept` by clearing selected FPSCR exception bits.
- **Key symbols/config:** `__feclearexcept`, `FPSCR_VX`, `FE_ALL_INVALID`, `FPSCR_STICKY_BITS`.
- **Dependencies:** `fenv_libc.h`, symbol versioning/compat macros.
- **Integration role:** C/POSIX exception-flag clearing entry point for PowerPC libm.
- **Risks / study notes:** Bit mapping logic for invalid sub-bits must stay consistent with ABI; includes old/new symbol compatibility paths.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fe_mask.c`
- **Purpose:** Stub for `FE_MASK_ENV` helper (`__fe_mask_env`) to switch MSR FE0/FE1 into non-stop mode.
- **Key symbols/config:** Returns `FE_DFL_ENV`, sets `errno=ENOSYS`, `stub_warning`.
- **Dependencies:** OS-specific privileged MSR update mechanism is expected elsewhere.
- **Integration role:** Called by non-stop transition macros in `fenv_libc.h`.
- **Risks / study notes:** If not overridden by platform code, exception-mask transitions silently degrade to no-op semantics.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fe_nomask.c`
- **Purpose:** Stub for enabling precise/trapping mode (`__fe_nomask_env_priv`).
- **Key symbols/config:** Returns `FE_ENABLED_ENV`, sets `errno=ENOSYS`, `stub_warning`.
- **Dependencies:** Privileged MSR FE0/FE1 changes via kernel/syscall path.
- **Integration role:** Used when moving from no-enabled-exceptions to enabled exceptions.
- **Risks / study notes:** Missing override can prevent expected SIGFPE unmask behavior.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fedisblxcpt.c`
- **Purpose:** Implements GNU extension `fedisableexcept`.
- **Key symbols/config:** `fenv_reg_to_exceptions`, `fenv_exceptions_to_reg`, `__TEST_AND_ENTER_NON_STOP`.
- **Dependencies:** `fenv_libc.h` conversion helpers and control-register access.
- **Integration role:** Disables selected exception enables and returns previous mask.
- **Risks / study notes:** Rejects unsupported masks (`-1`); FE_INVALID group normalization logic is subtle.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/feenablxcpt.c`
- **Purpose:** Implements GNU extension `feenableexcept`.
- **Key symbols/config:** Same mapping helpers as disable path; `__TEST_AND_EXIT_NON_STOP`.
- **Dependencies:** `fenv_libc.h`.
- **Integration role:** Enables selected exception traps and returns prior enable state.
- **Risks / study notes:** Hardware/perf mode transition (non-stop -> precise) may have performance and signal-delivery side effects.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fegetenv.c`
- **Purpose:** Implements `fegetenv`.
- **Key symbols/config:** `__fegetenv` stores full `fenv_t` via `fegetenv_register`.
- **Dependencies:** `fenv_libc.h`, symbol versioning compatibility.
- **Integration role:** Base API for saving FPSCR state.
- **Risks / study notes:** ABI compatibility maintained via GLIBC_2.1/2.2 symbol plumbing.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fegetexcept.c`
- **Purpose:** Returns currently enabled exception mask (`fegetexcept` GNU extension).
- **Key symbols/config:** `__fegetexcept`, `fegetenv_control`, `fenv_reg_to_exceptions`.
- **Dependencies:** `fenv_libc.h`.
- **Integration role:** Query path for enable bits only (not full status).
- **Risks / study notes:** Depends on exact ABI shift mapping between FPSCR enables and `FE_*`.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fegetmode.c`
- **Purpose:** Implements `fegetmode` (store control modes).
- **Key symbols/config:** Stores `femode_t` from `fegetenv_control`.
- **Dependencies:** `fenv_libc.h`.
- **Integration role:** Pairs with `fesetmode` to snapshot/restore control without status noise.
- **Risks / study notes:** Relies on `femode_t` representation compatibility with control bits.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fegetround.c`
- **Purpose:** Returns current rounding mode.
- **Key symbols/config:** `__fegetround`, returns `fe.l & 0x3`.
- **Dependencies:** `fenv_libc.h`.
- **Integration role:** Standard rounding-mode query.
- **Risks / study notes:** Assumes RN bits are LSBs in stored FPSCR format.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/feholdexcpt.c`
- **Purpose:** Implements `feholdexcept` (save env, clear exceptions, disable traps).
- **Key symbols/config:** Clears all but RN+NI (`0xffffffff00000007LL` mask); `__TEST_AND_ENTER_NON_STOP`.
- **Dependencies:** `fenv_libc.h`, `fpu_control.h`.
- **Integration role:** Common prelude for numerically sensitive operations.
- **Risks / study notes:** Correctness depends on mask staying aligned with FPSCR layout across ISA variants.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fenv_const.c`
- **Purpose:** Defines binary constants backing `FE_DFL_ENV`, enabled env, non-IEEE env, and default mode alias.
- **Key symbols/config:** `__fe_dfl_env`, `__fe_enabled_env`, `__fe_nonieee_env`, alias `__fe_dfl_mode`.
- **Dependencies:** ABI-level representation of `fenv_t`/`femode_t`.
- **Integration role:** Central constant data referenced by fenv APIs/macros.
- **Risks / study notes:** Bit-pattern constants are architecture-sensitive and hard to audit without FPSCR map.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fenv_libc.h`
- **Purpose:** Core internal PowerPC fenv abstraction layer.
- **Key symbols/config:** Register access macros (`mffs`, `mffsl`, `mtfsf`, `mffscrn`), mode-transition macros, FPSCR bit enums/masks, conversion helpers, `f_wash`.
- **Dependencies:** `fenv.h`, loader hwcap (`GLRO(dl_hwcap/hwcap2)`), ISA feature macros.
- **Integration role:** Shared backbone for nearly all files in this directory.
- **Risks / study notes:** Most critical file for semantic correctness; mixed inline asm + feature gating + ABI shifts are high-risk. Also worth checking the `FPSCR_FEX_MASK` macro text for potential typo in this snapshot.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fenv_private.h`
- **Purpose:** Private libc helper layer for scoped rounding/env update contexts.
- **Key symbols/config:** `libc_feholdexcept_setround_ppc`, `__libc_femergeenv_ppc`, rm_ctx helpers, `HAVE_RM_CTX`.
- **Dependencies:** `fenv_libc.h`, `fpu_control.h`, included generic `fenv_private.h`.
- **Integration role:** Used by libc internals for efficient/consistent temporary fenv changes.
- **Risks / study notes:** Optimized merge fast-path (control-only set) must preserve exception semantics exactly; architecture-specific non-stop behavior differs on PWR8.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fesetenv.c`
- **Purpose:** Implements `fesetenv`.
- **Key symbols/config:** Full env replace via `fesetenv_register`; transition checks via `__TEST_AND_EXIT/ENTER_NON_STOP`.
- **Dependencies:** `fenv_libc.h`, `fpu_control.h`, symbol compatibility macros.
- **Integration role:** Primary restore path for saved `fenv_t`.
- **Risks / study notes:** Transition hooks depend on platform support for MSR FE0/FE1 updates.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fesetexcept.c`
- **Purpose:** C23-style `fesetexcept` for setting flags without unintended traps.
- **Key symbols/config:** Uses sticky bits + FE_INVALID->FE_INVALID_SOFTWARE mapping; trap-prevention check returns `-1`.
- **Dependencies:** `fenv_libc.h`, `feraiseexcept`.
- **Integration role:** Fine-grained flag-setting API.
- **Risks / study notes:** Explicitly enforces “do not trap while setting flags”; includes fallback for chips lacking FE_INVALID_SOFTWARE.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fesetmode.c`
- **Purpose:** Implements `fesetmode` (control-mode install, preserving status bits).
- **Key symbols/config:** Merges new control with old status; uses `fesetenv_control`.
- **Dependencies:** `fenv_libc.h`, `fpu_control.h`.
- **Integration role:** Lightweight mode restore path vs full `fesetenv`.
- **Risks / study notes:** Must preserve status exactly; non-stop transition hooks are applied similarly to `fesetenv`.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fesetround.c`
- **Purpose:** Implements `fesetround`.
- **Key symbols/config:** Validates `round` in `[0..3]`, delegates to `__fesetround_inline`.
- **Dependencies:** `fenv_libc.h`.
- **Integration role:** Standard rounding setter.
- **Risks / study notes:** Return convention is `1` on invalid input, not `-1`; callers expecting errno-style patterns should be checked.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/feupdateenv.c`
- **Purpose:** Implements `feupdateenv` (restore env and re-raise prior exceptions).
- **Key symbols/config:** Bit merge mask `0xffffffff1fffff00LL`/`0x1ff80fff`; atomic apply via `fesetenv_register`.
- **Dependencies:** `fenv_libc.h`, `fpu_control.h`, symbol compat.
- **Integration role:** Standard API for environment restore with exception merge.
- **Risks / study notes:** Hard-coded masks are opaque; correctness tightly coupled to FPSCR layout.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fgetexcptflg.c`
- **Purpose:** Implements `fegetexceptflag`.
- **Key symbols/config:** Saves `u.l & excepts & FE_ALL_EXCEPT`.
- **Dependencies:** `fenv_libc.h`, symbol compat.
- **Integration role:** Flag snapshot API for later `fesetexceptflag`.
- **Risks / study notes:** Stores only requested FE bits; ABI behavior depends on FE bit mapping.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fix-fp-int-compare-invalid.h`
- **Purpose:** Enables workaround for GCC compare codegen bug that misses invalid exceptions.
- **Key symbols/config:** `#define FIX_COMPARE_INVALID 1`.
- **Dependencies:** Consumers in math code that gate comparison sequences.
- **Integration role:** Policy flag to force safe compare behavior.
- **Risks / study notes:** Tied to compiler bug history; should be periodically revalidated against modern GCC behavior.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fraiseexcpt.c`
- **Purpose:** Implements `feraiseexcept`.
- **Key symbols/config:** Sets sticky bits + FE_INVALID_SOFTWARE mapping, writes FPSCR, fallback sets `FPSCR_VXSNAN` if needed.
- **Dependencies:** `fenv_libc.h`, symbol compat.
- **Integration role:** Core exception-raising primitive used by other APIs/math paths.
- **Risks / study notes:** Hardware differences (e.g., PPC601) explicitly handled; behavior with multiple simultaneous exceptions delegates to OS/hardware.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/fsetexcptflg.c`
- **Purpose:** Implements `fesetexceptflag`.
- **Key symbols/config:** Replaces selected exception-state bits; trap-prevention check per C23; FE_INVALID software fallback.
- **Dependencies:** `fenv_libc.h`, `feraiseexcept`, symbol compat.
- **Integration role:** Restores previously captured flags.
- **Risks / study notes:** Returns `-1` if requested state would trigger enabled trap; subtle invalid-bit group handling.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/ftestexcept.c`
- **Purpose:** Implements `fetestexcept`.
- **Key symbols/config:** Returns `u.l & excepts`.
- **Dependencies:** `fenv_libc.h`.
- **Integration role:** Fast exception-flag query.
- **Risks / study notes:** Assumes FE_INVALID aggregate interpretation aligns with hardware-reported bits.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/get-rounding-mode.h`
- **Purpose:** Inline libc helper to read current rounding mode.
- **Key symbols/config:** `get_rounding_mode()` -> `_FPU_GET_RC()`.
- **Dependencies:** `fenv.h`, `fpu_control.h`.
- **Integration role:** Internal utility used by generic math internals needing current RN.
- **Risks / study notes:** Thin wrapper; behavior defined by `_FPU_GET_RC` backend.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/math-barriers.h`
- **Purpose:** Prevents undesired compiler reordering/materialization of FP expressions.
- **Key symbols/config:** `math_opt_barrier`, `math_force_eval` using empty asm and `dwa` constraints.
- **Dependencies:** GCC/PowerPC inline-asm constraints.
- **Integration role:** Shared low-level tool for FP exception/timing-sensitive math code.
- **Risks / study notes:** Compiler-constraint portability is delicate; wrong constraint can reintroduce spills/optimizations.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/math-tests-trap-force.h`
- **Purpose:** Declares that setting FPSCR exception flags can force enabled traps.
- **Key symbols/config:** `EXCEPTION_SET_FORCES_TRAP 1`.
- **Dependencies:** Math test harness configuration.
- **Integration role:** Makes tests adapt expectations on PowerPC.
- **Risks / study notes:** Important for avoiding false test failures around `fesetexcept*`.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/math-use-builtins-fabs.h`
- **Purpose:** Builtin policy for `fabs*`.
- **Key symbols/config:** `USE_FABSL_BUILTIN 0` due to GCC bug 29253; float/double/_Float128 assumed generic builtin-safe.
- **Dependencies:** Compiler behavior.
- **Integration role:** Controls selection between builtin and libm implementations.
- **Risks / study notes:** Historical compiler bug gating should be revisited with newer GCCs.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/math-use-builtins-fma.h`
- **Purpose:** Builtin policy for FMA family.
- **Key symbols/config:** `USE_FMA_BUILTIN=1`, `USE_FMAF_BUILTIN=1`, `USE_FMAL_BUILTIN=0`, conditional `_Float128`.
- **Dependencies:** `__FP_FAST_FMAF128` and target endianness/ISA caveats.
- **Integration role:** Enables fast-path codegen where safe.
- **Risks / study notes:** `_Float128` support not uniform across P8/BE targets.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/math-use-builtins-fmax.h`
- **Purpose:** Builtin policy for `fmax*`.
- **Key symbols/config:** Enabled only with GCC>=14 and `_ARCH_PWR7`; long double/_Float128 disabled.
- **Dependencies:** Compiler version and ISA macro.
- **Integration role:** Prevents incorrect/slow builtin use on older toolchains/targets.
- **Risks / study notes:** Tight compiler gating suggests prior semantic/codegen issues.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/math-use-builtins-fmin.h`
- **Purpose:** Builtin policy for `fmin*`.
- **Key symbols/config:** Same gating as `fmax`.
- **Dependencies:** GCC/ISA checks.
- **Integration role:** Math implementation dispatch policy.
- **Risks / study notes:** Same maintainability concern as `fmax`: keep conditions synced with compiler fixes.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/math-use-builtins-sqrt.h`
- **Purpose:** Builtin policy for sqrt family.
- **Key symbols/config:** `USE_SQRT_BUILTIN`/`USE_SQRTF_BUILTIN` when `_ARCH_PPCSQ`; long double/_Float128 disabled.
- **Dependencies:** Target ISA macro.
- **Integration role:** Selects between hardware builtin and software/table algorithm (`e_sqrt.c`).
- **Risks / study notes:** Behavior/performance split by architecture capability.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/math-use-builtins-trunc.h`
- **Purpose:** Builtin policy for `trunc*`.
- **Key symbols/config:** Enabled on `_ARCH_PWR5X`; long double/_Float128 disabled.
- **Dependencies:** ISA macro.
- **Integration role:** Dispatch for trunc implementations.
- **Risks / study notes:** If ISA macro detection is wrong, may lose perf or semantic correctness.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/math_ldbl.h`
- **Purpose:** PowerPC-specific optimized pack/unpack for IBM `long double` (double-double).
- **Key symbols/config:** `ldbl_pack_ppc`, `ldbl_unpack_ppc`, register binding to `fr1/fr2`.
- **Dependencies:** ABI register conventions; includes generic `ldbl-128ibm` math helpers.
- **Integration role:** Supports long-double math routines without unnecessary stack spills.
- **Risks / study notes:** Highly ABI/compiler-sensitive inline asm register usage.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/math_private.h`
- **Purpose:** PowerPC overrides/extensions atop generic `math_private.h`.
- **Key symbols/config:** PWR9 ilogb/data-class builtins, optional `_Float128` sqrt asm (`xssqrtqp`), PWR6 round-even flags.
- **Dependencies:** ISA macros and compiler builtin availability.
- **Integration role:** Enables optimized primitives used by many libm routines.
- **Risks / study notes:** Complex compiler feature detection; wrong builtin assumptions can break correctness for special values.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/round_to_integer.h`
- **Purpose:** Shared implementation for ceil/floor/round/trunc/rint/nearbyint on PowerPC.
- **Key symbols/config:** `enum round_mode`, `set_fenv_mode`, `reset_fenv_mode`, `round_to_integer_float/double`.
- **Dependencies:** `fenv_private.h`, FPSCR bit helpers, `__fesetround_inline_disable_inexact`.
- **Integration role:** Centralized semantics and exception handling for multiple scalar rounding APIs.
- **Risks / study notes:** Manipulates rounding + inexact enable state directly; correctness for NaN/sign-zero/ties handled explicitly and should remain heavily tested.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_ceil.c`
- **Purpose:** `double ceil` entrypoint.
- **Key symbols/config:** Uses builtin on `_ARCH_PWR5X`, otherwise `round_to_integer_double(CEIL)`.
- **Dependencies:** `round_to_integer.h`, alias macros.
- **Integration role:** Public libm wrapper.
- **Risks / study notes:** Semantics rely on shared rounding helper in non-builtin path.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_ceilf.c`
- **Purpose:** `float ceilf` entrypoint.
- **Key symbols/config:** Builtin vs `round_to_integer_float(CEIL)`.
- **Dependencies:** Same pattern as double variant.
- **Integration role:** Float public wrapper.
- **Risks / study notes:** Must track helper behavior for NaN/sign/inexact consistency.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_floor.c`
- **Purpose:** `double floor` entrypoint.
- **Key symbols/config:** Builtin on `_ARCH_PWR5X`; otherwise helper with `FLOOR`.
- **Dependencies:** `round_to_integer.h`.
- **Integration role:** Public libm API binding.
- **Risks / study notes:** Delegated correctness to helper.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_floorf.c`
- **Purpose:** `float floorf` entrypoint.
- **Key symbols/config:** Builtin vs helper `FLOOR`.
- **Dependencies:** `round_to_integer.h`.
- **Integration role:** Float floor binding.
- **Risks / study notes:** Same helper-driven behavior caveats.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_logb.c`
- **Purpose:** PowerPC `double logb` specialization for PWR7; otherwise includes generic impl on newer/non-PWR7.
- **Key symbols/config:** VSX bit extraction asm (`xxland`, `fcfid`), denormal handling, INF/zero behavior.
- **Dependencies:** ISA feature conditions, `math_private.h`.
- **Integration role:** Provides efficient exponent extraction without FP->int conversions on targeted ISA.
- **Risks / study notes:** Inline asm + exponent edge-case logic (subnormals, signed zero) is subtle.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_logbf.c`
- **Purpose:** `float logbf` specialization (same dispatch strategy as `s_logb.c`).
- **Key symbols/config:** VSX-as-double operations, zero-divbyzero raising by `-1.0/fabs(x)`.
- **Dependencies:** ISA gating and libm alias macros.
- **Integration role:** Float exponent function backend.
- **Risks / study notes:** Mixed float/double internal operations need careful special-case consistency.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_logbl.c`
- **Purpose:** `long double logbl` specialization for PWR7 path.
- **Key symbols/config:** `ldbl_unpack`, high/low part exponent logic, correction when high part is power-of-two and low part opposite sign.
- **Dependencies:** `math_private.h`, IBM long double representation.
- **Integration role:** Long-double exponent extraction with double-double semantics.
- **Risks / study notes:** Double-double edge handling is complex and easy to regress.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_lrintf.c`
- **Purpose:** Placeholder noting `lrintf` is implemented in `s_llrint.c`.
- **Key symbols/config:** No code.
- **Dependencies:** Build/system file inclusion elsewhere.
- **Integration role:** Source-level redirection/documentation stub.
- **Risks / study notes:** Ensure build rules still pull the real implementation from referenced file.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_nearbyint.c`
- **Purpose:** `double nearbyint` implementation.
- **Key symbols/config:** Calls `round_to_integer_double(NEARBYINT)`.
- **Dependencies:** `fenv_private.h`, `round_to_integer.h`.
- **Integration role:** Nearbyint API with no inexact exception behavior.
- **Risks / study notes:** Depends on helper’s explicit XE handling.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_nearbyintf.c`
- **Purpose:** `float nearbyintf` implementation.
- **Key symbols/config:** Calls `round_to_integer_float(NEARBYINT)`.
- **Dependencies:** Same as double variant.
- **Integration role:** Float nearbyint API.
- **Risks / study notes:** Same XE suppression dependency.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_rint.c`
- **Purpose:** `double rint` implementation.
- **Key symbols/config:** `round_to_integer_double(RINT)`.
- **Dependencies:** `round_to_integer.h`.
- **Integration role:** Rounding according to current RN with exception semantics.
- **Risks / study notes:** RINT path intentionally avoids temporary mode switching; relies on caller environment.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_rintf.c`
- **Purpose:** `float rintf` implementation.
- **Key symbols/config:** `round_to_integer_float(RINT)`.
- **Dependencies:** same helper.
- **Integration role:** Float rint API.
- **Risks / study notes:** Same as double variant.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_round.c`
- **Purpose:** `double round` (half-away-from-zero) implementation.
- **Key symbols/config:** Builtin on `_ARCH_PWR5X`, else helper `ROUND` which emulates away-from-zero via ±0.5 in toward-zero mode.
- **Dependencies:** `round_to_integer.h`.
- **Integration role:** Public round API.
- **Risks / study notes:** Critical distinction from RN-even hardware behavior is explicitly encoded.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_roundf.c`
- **Purpose:** `float roundf` implementation.
- **Key symbols/config:** Builtin or helper `ROUND`.
- **Dependencies:** `round_to_integer.h`.
- **Integration role:** Float round API.
- **Risks / study notes:** Same tie-handling caveat.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_trunc.c`
- **Purpose:** `double trunc` implementation.
- **Key symbols/config:** Builtin on `_ARCH_PWR5X`, else helper `TRUNC`.
- **Dependencies:** `round_to_integer.h`.
- **Integration role:** Public trunc API.
- **Risks / study notes:** Relies on helper mode-save/restore correctness.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/s_truncf.c`
- **Purpose:** `float truncf` implementation.
- **Key symbols/config:** Builtin or helper `TRUNC`.
- **Dependencies:** `round_to_integer.h`.
- **Integration role:** Float trunc API.
- **Risks / study notes:** Same as double variant.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/t_sqrt.c`
- **Purpose:** Lookup table of initial approximations for `sqrt` and `1/(2*sqrt)` used by `e_sqrt.c`.
- **Key symbols/config:** `const float __t_sqrt[1024]`; includes generator code in `#if 0` comment.
- **Dependencies:** Consumed by `__ieee754_sqrt`.
- **Integration role:** Performance/accuracy seed data for Newton iterations.
- **Risks / study notes:** Data integrity is critical; regenerate script + assertions provide provenance but should be preserved with updates.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/fpu/tst-setcontext-fpscr.c`
- **Purpose:** Regression test ensuring `getcontext/setcontext/swapcontext` preserve FPSCR control bits (RN/DRN).
- **Key symbols/config:** Reads auxv HWCAP to distinguish 32/64-bit FPSCR handling; custom `_GET/_SET_*_FPSCR` macros; contexts `ctx[3]`.
- **Dependencies:** `ucontext`, `/proc/self/auxv`, `fpu_control.h`, support test helpers (`xmalloc`, `xfread`).
- **Integration role:** Validates interaction between libc context APIs and PowerPC FP control state.
- **Risks / study notes:** Uses architecture-specific inline asm and old ucontext APIs; ENOSYS path treated as skip/success, so availability varies by kernel/libc config.

