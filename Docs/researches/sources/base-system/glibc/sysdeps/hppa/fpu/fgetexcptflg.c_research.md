# Research: sources/base-system/glibc/sysdeps/hppa/fpu/fgetexcptflg.c

Source group: `group-002697-e1ccd090470f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/hppa/fpu/fclrexcpt.c`
- **Purpose:** HPPA `feclearexcept` implementation; clears requested floating-point *status flags* in current env.
- **Key symbols/config:** `__feclearexcept`, `FE_ALL_EXCEPT`, flag-bit mapping via `<< 27`, `libm_hidden_def`/`weak_alias`.
- **Dependencies:** `fenv.h`, HPPA inline asm (`fstd`/`fldd`) using `fr0` as the architectural status/control carrier.
- **Integration role + risks/study notes:** Part of glibc fenv ABI surface; correctness depends on HPPA bit layout and `sw[0]` halfword selection in the 64-bit union.

### `sources/base-system/glibc/sysdeps/hppa/fpu/fedisblxcpt.c`
- **Purpose:** Disables trap-enables for requested exceptions and returns previously enabled mask.
- **Key symbols/config:** `fedisableexcept`, low-bit exception mask (`FE_ALL_EXCEPT`), `old_exc = s.sw[0] & FE_ALL_EXCEPT`.
- **Dependencies:** `fenv.h`, direct FPSR read/modify/write via asm.
- **Integration role + risks/study notes:** GNU extension API (`fe*except` enable/disable family); must preserve non-target FPSR bits when clearing trap mask.

### `sources/base-system/glibc/sysdeps/hppa/fpu/feenablxcpt.c`
- **Purpose:** Enables trap-enables for requested exceptions and returns prior enable mask.
- **Key symbols/config:** `feenableexcept`, `s.sw[0] |= (excepts & FE_ALL_EXCEPT)`.
- **Dependencies:** `fenv.h`, HPPA `fstd`/`fldd`.
- **Integration role + risks/study notes:** Symmetric counterpart to `fedisableexcept`; relies on exception-enable bits living in low FPSR bits.

### `sources/base-system/glibc/sysdeps/hppa/fpu/fegetenv.c`
- **Purpose:** Saves current floating-point environment into `fenv_t`.
- **Key symbols/config:** `__fegetenv`, temporary `buf[4]`, final `memcpy(envp, buf, sizeof(*envp))`.
- **Dependencies:** `fenv.h`, `string.h`, inline asm sequence preserving `fr0`.
- **Integration role + risks/study notes:** Core fenv snapshot primitive used by higher-level env ops; sensitive to exact `fenv_t` layout vs saved binary blob.

### `sources/base-system/glibc/sysdeps/hppa/fpu/fegetexcept.c`
- **Purpose:** Returns currently enabled FP exception traps.
- **Key symbols/config:** `fegetexcept`, result `s.sw[0] & FE_ALL_EXCEPT`.
- **Dependencies:** `fenv.h`, asm FPSR access.
- **Integration role + risks/study notes:** Read-only helper for GNU trap-mask API; distinguishes enable bits (low) from sticky status bits (high/shifted).

### `sources/base-system/glibc/sysdeps/hppa/fpu/fegetmode.c`
- **Purpose:** Reads current FP control modes (`femode_t`).
- **Key symbols/config:** `fegetmode`, `_FPU_GETCW(*modep)`.
- **Dependencies:** `fenv.h`, `fpu_control.h`.
- **Integration role + risks/study notes:** C11/POSIX mode API glue over HPPA control-word macro; mode object is essentially a filtered control word.

### `sources/base-system/glibc/sysdeps/hppa/fpu/fegetround.c`
- **Purpose:** Returns active rounding mode.
- **Key symbols/config:** `__fegetround`, `get_rounding_mode()`, hidden/weak aliases.
- **Dependencies:** `get-rounding-mode.h` helper abstraction.
- **Integration role + risks/study notes:** Delegates rounding decode to shared helper rather than local bit math, reducing HPPA duplication risk.

### `sources/base-system/glibc/sysdeps/hppa/fpu/feholdexcpt.c`
- **Purpose:** Saves env, clears pending exceptions, sets non-stop mode (disables traps).
- **Key symbols/config:** `__feholdexcept`, manipulates `fenv_t.__exception` queue and `__status_word` (`FE_ALL_EXCEPT`, `FE_ALL_EXCEPT<<27`).
- **Dependencies:** `fenv.h`, `string.h`, asm load/store via `fr0`.
- **Integration role + risks/study notes:** Required for transactional numeric sections; relies on glibc-internal `fenv_t` fields (`__exception`, `__status_word`) being stable for HPPA.

### `sources/base-system/glibc/sysdeps/hppa/fpu/fesetenv.c`
- **Purpose:** Installs a provided FP environment with filtering/normalization for special env constants.
- **Key symbols/config:** `__fesetenv`, handles `FE_DFL_ENV` and `FE_NOMASK_ENV`, preserves only selected bits (`FE_ALL_EXCEPT`, flags `<<27`, `FE_DOWNWARD`).
- **Dependencies:** `fenv.h`, HPPA asm for FPSR RMW.
- **Integration role + risks/study notes:** Central env-restore path used by `feupdateenv`; risk surface is selective-bit policy (drops unspecified bits intentionally).

### `sources/base-system/glibc/sysdeps/hppa/fpu/fesetexcept.c`
- **Purpose:** Sets (raises) specified exception flags directly in status register.
- **Key symbols/config:** `fesetexcept`, `_FPU_HPPA_SHIFT_FLAGS`, conditional `_FPU_SETCW`.
- **Dependencies:** `fenv.h`, `fpu_control.h`.
- **Integration role + risks/study notes:** Efficient flag-set without forcing arithmetic trap generation; differs from `feraiseexcept` behavior (no synthetic operations).

### `sources/base-system/glibc/sysdeps/hppa/fpu/fesetmode.c`
- **Purpose:** Installs FP control modes (`femode_t`).
- **Key symbols/config:** `FPU_CONTROL_BITS` (`_FPU_HPPA_MASK_RM | 0x20 | _FPU_HPPA_MASK_INT`), `FE_DFL_MODE`, `_FPU_DEFAULT`.
- **Dependencies:** `fenv.h`, `fpu_control.h`.
- **Integration role + risks/study notes:** Mode setter for newer mode API; notable magic bit `0x20` should be traced in HPPA docs when auditing semantics.

### `sources/base-system/glibc/sysdeps/hppa/fpu/fesetround.c`
- **Purpose:** Sets rounding direction.
- **Key symbols/config:** `__fesetround`, validates `round & ~FE_DOWNWARD` (rejects unsupported bit patterns), writes `FE_DOWNWARD` bit only.
- **Dependencies:** `fenv.h`, asm FPSR RMW.
- **Integration role + risks/study notes:** HPPA-specific rounding encoding appears compact (default + downward bit); study with `get_rounding_mode` to confirm full mode mapping.

### `sources/base-system/glibc/sysdeps/hppa/fpu/feupdateenv.c`
- **Purpose:** Restores env while preserving currently raised exception flags.
- **Key symbols/config:** `__feupdateenv`, merges `s.sw[0] & (FE_ALL_EXCEPT << 27)` into target env then calls `__fesetenv`.
- **Dependencies:** `fenv.h`, `string.h`, internal dependency on `__fesetenv`.
- **Integration role + risks/study notes:** Implements standard “update+re-raise” semantics by flag merge; correctness hinges on shift-27 sticky-flag convention.

### `sources/base-system/glibc/sysdeps/hppa/fpu/fgetexcptflg.c`
- **Purpose:** Captures exception flag state into `fexcept_t`.
- **Key symbols/config:** `fegetexceptflag`, extraction `(s.sw[0] >> 27) & excepts & FE_ALL_EXCEPT`.
- **Dependencies:** `fenv.h`, asm FPSR read.
- **Integration role + risks/study notes:** Paired with `fesetexceptflag`; stores logical flags (not raw full FPSR) to a portable `fexcept_t` mask.

### `sources/base-system/glibc/sysdeps/hppa/fpu/fpu_control.h`
- **Purpose:** HPPA control-word contract: masks, shifts, types, and low-level get/set macros.
- **Key symbols/config:** `_FPU_HPPA_MASK_INT`, `_FPU_HPPA_MASK_RM`, `_FPU_HPPA_SHIFT_FLAGS=27`, `_FPU_GETCW`, `_FPU_SETCW`, `_FPU_DEFAULT`, `_FPU_IEEE`, `fpu_control_t`.
- **Dependencies:** Inline HPPA asm; consumed by multiple fenv source files.
- **Integration role + risks/study notes:** Single source of truth for bit positions; high audit value because many files duplicate assumptions around low enable bits vs shifted sticky flags.

### `sources/base-system/glibc/sysdeps/hppa/fpu/fraiseexcpt.c`
- **Purpose:** Raises requested exceptions via deliberate FP operations, one class at a time, honoring HPPA delayed-trap behavior.
- **Key symbols/config:** `__feraiseexcept`, ordered handling (`INVALID`, `DIVBYZERO`, `OVERFLOW`, `UNDERFLOW`, `INEXACT`), trap flush using `fldd 0(%sr0,%sp),...`.
- **Dependencies:** `fenv.h`, `float.h`, `math.h`, volatile inline asm with scratch `fr22`.
- **Integration role + risks/study notes:** Semantically richer than direct flag-set; fragile by design (depends on exact instruction ordering and anti-optimization constraints).

### `sources/base-system/glibc/sysdeps/hppa/fpu/fsetexcptflg.c`
- **Purpose:** Restores selected exception flags from `fexcept_t`.
- **Key symbols/config:** `fesetexceptflag`, masks requested exceptions, clears and rewrites shifted flag bits (`<< _FPU_HPPA_SHIFT_FLAGS`).
- **Dependencies:** `fenv.h`, `fpu_control.h`.
- **Integration role + risks/study notes:** Complements `fegetexceptflag`; conditional write avoids unnecessary control-word updates.

### `sources/base-system/glibc/sysdeps/hppa/fpu/ftestexcept.c`
- **Purpose:** Tests which requested exception flags are currently raised.
- **Key symbols/config:** `__fetestexcept`, returns `((s.sw[0] >> 27) & excepts & FE_ALL_EXCEPT)`, hidden/weak aliases.
- **Dependencies:** `fenv.h`, asm FPSR read.
- **Integration role + risks/study notes:** Standard status-query endpoint; reinforces the shared HPPA convention that sticky exception flags are stored at bit offset 27.

