# Research: sources/base-system/glibc/sysdeps/arc/fpu/math-use-builtins-sqrt.h

Source group: `group-002647-bbe260caff3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/fclrexcpt.c`
- **Purpose:** Implements `__feclearexcept` for ARC: clears selected FP exception flags in current status register.
- **Important symbols/config:** `_FPU_GETS`, `_FPU_SETS`; masks with `~excepts`; comment notes FWE bit is preserved by selective clear.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`, glibc symbol plumbing `libm_hidden_def`, `weak_alias`.
- **Integration role:** Backend for standard `feclearexcept`, ARC-specific sysdeps override.
- **Risks:** No explicit mask to `FE_ALL_EXCEPT`; caller can pass non-exception bits and clear unintended writable status bits.
- **Study notes:** Compare behavior with other arch implementations that sanitize `excepts`.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/fegetenv.c`
- **Purpose:** Saves full current floating-point environment to `fenv_t`.
- **Important symbols/config:** Reads control (`_FPU_GETCW`) and status (`_FPU_GETS`) into `envp->__fpcr`/`envp->__fpsr`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`, hidden/weak symbol macros.
- **Integration role:** Core primitive used by higher-level env save/restore APIs.
- **Risks:** Assumes ARC `fenv_t` layout fields are stable and ABI-matching.
- **Study notes:** Track where `__fpcr`/`__fpsr` are defined for ARC ABI.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/fegetmode.c`
- **Purpose:** Stores current control mode only (not exception flags) into `femode_t`.
- **Important symbols/config:** `fegetmode(femode_t *modep)` assigns raw `fpcr` to `*modep`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Implements GNU extension mode-only save API.
- **Risks:** Raw copy means reserved/control bits are preserved as-is.
- **Study notes:** Pair with `fesetmode` to understand round-trip guarantees.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/fegetround.c`
- **Purpose:** Returns active rounding mode from FP control register.
- **Important symbols/config:** Uses `__FPU_RND_SHIFT` and `__FPU_RND_MASK` from `fenv_private.h`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`, `_FPU_GETCW`.
- **Integration role:** ARC implementation of standard `fegetround`.
- **Risks:** Depends on correctness of ARC-specific shift/mask constants.
- **Study notes:** Validate returned values map to `FE_TONEAREST` etc. constants.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/feholdexcpt.c`
- **Purpose:** Saves environment and clears currently raised exception flags.
- **Important symbols/config:** Stores both registers in `envp`; clears `fpsr &= ~FE_ALL_EXCEPT`; rewrites FPCR/FPSR.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Implements `feholdexcept`, used for temporary non-stop FP sections.
- **Risks:** Does not visibly modify trap-enable policy beyond exception-bit clearing; architecture semantics matter.
- **Study notes:** Check whether ARC requires additional trap-disabling for strict C99 `feholdexcept` expectations.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/fesetenv.c`
- **Purpose:** Installs full FP environment, including defaults via `FE_DFL_ENV`.
- **Important symbols/config:** Uses `_FPU_DEFAULT` and `_FPU_FPSR_DEFAULT`; otherwise copies `envp->__fpcr/__fpsr`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`, hidden/weak symbol macros.
- **Integration role:** Primary restore primitive for environment management.
- **Risks:** Explicitly trusts provided bits (“IoW” comment), so malformed env objects may write unexpected writable bits.
- **Study notes:** Check definition of `_FPU_FPSR_DEFAULT` and reserved-bit write behavior on ARC hardware.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/fesetexcept.c`
- **Purpose:** Sets selected exception flags in current FPSR.
- **Important symbols/config:** Read-modify-write: `fpsr |= excepts`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Implements `fesetexcept` GNU/C extension path for software flag manipulation.
- **Risks:** No filtering to exception mask; can set non-exception status bits if caller passes them.
- **Study notes:** Compare with `feraiseexcept` semantics (flag set vs architecturally raising).

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/fesetmode.c`
- **Purpose:** Installs control-mode state only; supports `FE_DFL_MODE`.
- **Important symbols/config:** Default path uses `_FPU_DEFAULT`; otherwise raw `*modep`; writes via `_FPU_SETCW`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Companion to `fegetmode` for mode-only save/restore.
- **Risks:** Trusts input mode bits, including possibly reserved bits.
- **Study notes:** Clarify how `femode_t` is represented across ARC toolchains.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/fesetround.c`
- **Purpose:** Sets rounding mode in FPCR.
- **Important symbols/config:** Extract/compare current mode; if changed, clear and set rounding field using `__FPU_RND_MASK/SHIFT`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`, `_FPU_GETCW/_FPU_SETCW`.
- **Integration role:** ARC `fesetround` implementation with write-avoidance optimization.
- **Risks:** No validation that `round` is one of standard constants; always returns success.
- **Study notes:** Check if glibc expects `EINVAL`-style failure on invalid inputs for ARC or handles elsewhere.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/feupdateenv.c`
- **Purpose:** Restores env while preserving currently raised exceptions (union behavior).
- **Important symbols/config:** Reads current `fpsr`; if not `FE_DFL_ENV`, ORs in `envp->__fpsr`; sets FPCR and resulting FPSR.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`, hidden/weak symbol macros.
- **Integration role:** Implements `feupdateenv` fast path for ARC.
- **Risks:** For `FE_DFL_ENV`, function keeps current `fpsr` rather than explicitly merging default flags; verify against intended standard behavior.
- **Study notes:** Compare with generic glibc `feupdateenv` contract and tests for default-env case.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/fgetexcptflg.c`
- **Purpose:** Captures selected exception flag representation into `fexcept_t`.
- **Important symbols/config:** `*flagp = fpsr & excepts`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`, `_FPU_GETS`.
- **Integration role:** Implements `fegetexceptflag`.
- **Risks:** Stores raw masked bits; portability relies on ARC `fexcept_t` matching FPSR bit encoding.
- **Study notes:** Validate `fexcept_t` type width and bit mapping.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/fraiseexcpt.c`
- **Purpose:** Raises requested FP exceptions by setting status flags.
- **Important symbols/config:** `fpsr |= excepts`; includes `<float.h>` and `<math.h>` though not used in body.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`, symbol visibility macros.
- **Integration role:** ARC backend for `feraiseexcept`.
- **Risks:** May not trigger hardware exception side effects beyond sticky flags; semantics differ on some platforms.
- **Study notes:** Compare to architectures that raise via actual FP ops versus direct flag set.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/fsetexcptflg.c`
- **Purpose:** Restores selected exception flags from saved `fexcept_t`.
- **Important symbols/config:** Clears target bits (`&= ~excepts`) then sets from `*flagp & excepts`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Implements `fesetexceptflag`.
- **Risks:** No sanitization of `excepts`; caller controls bitmask scope.
- **Study notes:** Good reference for exact “replace selected subset” behavior pattern.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/ftestexcept.c`
- **Purpose:** Returns currently raised exceptions intersected with requested mask.
- **Important symbols/config:** `return fpsr & excepts;`; exports hidden + weak aliases.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`, `<fenv_private.h>`, `<stdio.h>` (appears unused).
- **Integration role:** ARC `fetestexcept` implementation.
- **Risks:** Unused include (`stdio.h`) suggests minor cleanup debt; no input sanitization.
- **Study notes:** Check if `<stdio.h>` is accidental leftover and can be removed safely.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/math-use-builtins-fma.h`
- **Purpose:** Compile-time capability switches for FMA builtin usage on ARC.
- **Important symbols/config:** `USE_FMA_BUILTIN` gated by `__ARC_FPU_DP_FMA__`; `USE_FMAF_BUILTIN` by `__ARC_FPU_SP_FMA__`; long-double/float128 forced `0`.
- **Dependencies:** Compiler predefined ARC feature macros.
- **Integration role:** Consumed by math templates to choose builtin vs fallback implementations.
- **Risks:** Feature macro/toolchain mismatch can silently choose slower or incorrect path.
- **Study notes:** Verify which GCC/Clang ARC targets define these macros.

### FILE: `sources/base-system/glibc/sysdeps/arc/fpu/math-use-builtins-sqrt.h`
- **Purpose:** Compile-time switches for sqrt builtin usage.
- **Important symbols/config:** `USE_SQRT_BUILTIN` gated by `__ARC_FPU_DP_DIV__`; `USE_SQRTF_BUILTIN` by `__ARC_FPU_SP_DIV__`; long-double/float128 forced `0`.
- **Dependencies:** ARC compiler feature macros for division capability.
- **Integration role:** Controls optimized sqrt code-path selection in libm build.
- **Risks:** Using DIV feature macros as proxy for SQRT support may be architecture-policy dependent; wrong assumptions could mis-optimize.
- **Study notes:** Confirm ARC ISA rationale linking DIV capability to sqrt builtin availability.

