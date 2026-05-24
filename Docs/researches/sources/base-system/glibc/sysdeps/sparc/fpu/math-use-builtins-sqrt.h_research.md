# Research: sources/base-system/glibc/sysdeps/sparc/fpu/math-use-builtins-sqrt.h

Source group: `group-003027-dd8f9918b505`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/sparc/fpu/fclrexcpt.c`
- **Purpose:** Implements `__feclearexcept(int excepts)` by clearing selected FP status flags in SPARC FSR.
- **Key symbols/config:** `FE_ALL_EXCEPT` mask; `__fenv_stfsr`/`__fenv_ldfsr`; symbol versioning via `libm_hidden_def`, `compat_symbol`, `versioned_symbol`.
- **Dependencies:** `<fenv.h>`, local `<fenv_private.h>`, `<shlib-compat.h>`.
- **Integration role:** Backend for public `feclearexcept`, including ABI compatibility for `GLIBC_2_1` and versioned export at `GLIBC_2_2`.
- **Risks/study notes:** Assumes exception flags map directly into low FSR bits; review SPARC FSR layout when changing masks.

### `sources/base-system/glibc/sysdeps/sparc/fpu/fedisblxcpt.c`
- **Purpose:** Implements GNU extension `fedisableexcept`, disabling selected trap-enables.
- **Key symbols/config:** Trap-enable bits assumed at `FSR[22:18]` (`>> 18`, `<< 18`); returns previous enabled mask.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Runtime control for non-stop mode on selected exceptions.
- **Risks/study notes:** Bit-position constant is implicit/magic; any FSR layout variation breaks behavior.

### `sources/base-system/glibc/sysdeps/sparc/fpu/feenablxcpt.c`
- **Purpose:** Implements GNU extension `feenableexcept`, enabling selected FP traps.
- **Key symbols/config:** Same `FSR[22:18]` mapping, using OR to enable; returns old enabled mask.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Complement to `fedisableexcept` and queried by `fegetexcept`.
- **Risks/study notes:** Enabling traps can change program control flow (SIGFPE); callers must manage signal semantics.

### `sources/base-system/glibc/sysdeps/sparc/fpu/fegetenv.c`
- **Purpose:** Saves full current FP environment into `fenv_t`.
- **Key symbols/config:** `__fegetenv(fenv_t*)`; ABI macros for old/new symbol versions.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`, `<shlib-compat.h>`.
- **Integration role:** Core primitive used by higher-level save/restore workflows.
- **Risks/study notes:** No validation of `envp`; assumes caller-supplied valid pointer per libc contract.

### `sources/base-system/glibc/sysdeps/sparc/fpu/fegetexcept.c`
- **Purpose:** Returns currently enabled FP exceptions.
- **Key symbols/config:** Reads FSR and extracts `((exc >> 18) & FE_ALL_EXCEPT)`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Read-side pair for `feenableexcept`/`fedisableexcept`.
- **Risks/study notes:** Same hardcoded enable-bit field dependency.

### `sources/base-system/glibc/sysdeps/sparc/fpu/fegetmode.c`
- **Purpose:** Stores current FP control mode into `femode_t`.
- **Key symbols/config:** `fegetmode(femode_t *modep)` just snapshots FSR.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** GNU mode API support distinct from full `fenv_t` state save.
- **Risks/study notes:** “Mode” extraction is deferred to consumers; function does no masking.

### `sources/base-system/glibc/sysdeps/sparc/fpu/fegetround.c`
- **Purpose:** Returns current rounding mode.
- **Key symbols/config:** `__FE_ROUND_MASK`; exported as `__fegetround` with weak alias `fegetround`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Standard C rounding query API, with hidden/internal symbol wiring.
- **Risks/study notes:** Relies on correct `__FE_ROUND_MASK` definition from arch fenv headers.

### `sources/base-system/glibc/sysdeps/sparc/fpu/feholdexcpt.c`
- **Purpose:** Implements `feholdexcept`: save env, clear accrued exceptions, set non-stop mode.
- **Key symbols/config:** Clears `(0x1f << 23)` plus `FE_ALL_EXCEPT`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Used for temporary FP region execution without immediate traps.
- **Risks/study notes:** `0x1f << 23` is another magic bitfield; ties to SPARC trap-mask layout.

### `sources/base-system/glibc/sysdeps/sparc/fpu/fenv_private.h`
- **Purpose:** SPARC internal fenv helpers/macros for fast inline env/rounding/trap operations and rm-context hooks.
- **Key symbols/config:** `__fenv_stfsr/__fenv_ldfsr` wrappers over `_FPU_GETCW/_FPU_SETCW`; inline helpers (`libc_feholdexcept`, `libc_fesetround`, `libc_feupdateenv_test`, context variants); `HAVE_RM_CTX 1`.
- **Dependencies:** `<fenv.h>`, local `<fpu_control.h>`, `#include_next <fenv_private.h>`, `__glibc_unlikely`, `struct rm_ctx`.
- **Integration role:** Shared low-level implementation substrate for libm/libc FP routines across float/double/long double via macro aliases.
- **Risks/study notes:** Heavy aliasing/macro indirection can obscure call sites; verify `rm_ctx` fields (`env`, `updated_status`) match generic expectations.

### `sources/base-system/glibc/sysdeps/sparc/fpu/fesetenv.c`
- **Purpose:** Installs requested FP environment (`fesetenv` backend).
- **Key symbols/config:** Special-cases `FE_DFL_ENV` to `0`, `FE_NOMASK_ENV` to `(0x1f << 23)`; legacy comment about historical `-fPIC` GCC bug.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`, `<shlib-compat.h>`.
- **Integration role:** Central restore operation used directly and indirectly (`feupdateenv`).
- **Risks/study notes:** Constant encodings are SPARC-specific; ABI/versioning must remain stable.

### `sources/base-system/glibc/sysdeps/sparc/fpu/fesetexcept.c`
- **Purpose:** SPARC `fesetexcept` implementation: sets selected exception status flags.
- **Key symbols/config:** ORs `excepts & FE_ALL_EXCEPT` into current FSR.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Complements clear/test/get exception-flag APIs.
- **Risks/study notes:** Only sets sticky flags; does not raise traps by arithmetic side effects (different from `feraiseexcept`).

### `sources/base-system/glibc/sysdeps/sparc/fpu/fesetmode.c`
- **Purpose:** Installs FP control mode (`femode_t`) without overwriting non-control status bits.
- **Key symbols/config:** `FPU_CONTROL_BITS 0xcfc00000UL`; `FE_DFL_MODE` and `_FPU_DEFAULT`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`, local `<fpu_control.h>`.
- **Integration role:** Mode-level setter for GNU fenv extensions.
- **Risks/study notes:** Correctness depends on `FPU_CONTROL_BITS` covering exactly intended control fields.

### `sources/base-system/glibc/sysdeps/sparc/fpu/fesetround.c`
- **Purpose:** Sets current rounding mode with validity check.
- **Key symbols/config:** Rejects bits outside `__FE_ROUND_MASK` (returns `1` on invalid); updates FSR round field.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Standard C rounding setter, weakly exported as `fesetround`.
- **Risks/study notes:** Error code is numeric (`1`) rather than errno-based; callers should follow fenv API conventions.

### `sources/base-system/glibc/sysdeps/sparc/fpu/feupdateenv.c`
- **Purpose:** Implements `feupdateenv`: save current exceptions, load new env, re-raise saved exceptions.
- **Key symbols/config:** Uses `fexcept_t tmp`, masks with `FE_ALL_EXCEPT`, calls `__fesetenv` then `__feraiseexcept`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`, `<shlib-compat.h>`.
- **Integration role:** Standard transactional env update primitive preserving exception history.
- **Risks/study notes:** Assumes `fexcept_t` bit representation matches FE_* constants on SPARC (explicitly documented in comment).

### `sources/base-system/glibc/sysdeps/sparc/fpu/fgetexcptflg.c`
- **Purpose:** Stores selected current exception flags into user `fexcept_t`.
- **Key symbols/config:** `__fegetexceptflag(flagp, excepts)` masks with `excepts & FE_ALL_EXCEPT`; versioned symbol only (no hidden def shown).
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`, `<shlib-compat.h>`.
- **Integration role:** Read half of `fegetexceptflag`/`fesetexceptflag` pair.
- **Risks/study notes:** Representation copied directly from FSR low exception bits; portability is architecture-bound.

### `sources/base-system/glibc/sysdeps/sparc/fpu/fpu_control.h`
- **Purpose:** Defines SPARC FPU control bit constants and inline asm accessors for `%fsr`.
- **Key symbols/config:** Mask bits `_FPU_MASK_*`, precision/rounding constants, `_FPU_DEFAULT`, `_FPU_GETCW/_FPU_SETCW`, `fpu_control_t`, external `__fpu_control`.
- **Dependencies:** `<features.h>`, `<bits/wordsize.h>`, arch conditionals (`__WORDSIZE`, `__leon__`).
- **Integration role:** Hardware-interface layer consumed by `fenv_private.h` and related fenv code.
- **Risks/study notes:** Inline asm differs for 32/64-bit and LEON hazard workaround (`nop; st %%fsr`); architecture/compiler constraints are critical.

### `sources/base-system/glibc/sysdeps/sparc/fpu/fraiseexcpt.c`
- **Purpose:** Raises requested FP exceptions by executing arithmetic operations that trigger each condition.
- **Key symbols/config:** Ordered raising sequence (invalid, div-by-zero, overflow, underflow, inexact); uses constants (`DBL_MAX`, `DBL_MIN`, `M_PI`), `math_force_eval`.
- **Dependencies:** `<fenv.h>`, `<float.h>`, `<math.h>`, `<math-barriers.h>`, `<shlib-compat.h>`.
- **Integration role:** Core mechanism used by `feupdateenv` and public `feraiseexcept`.
- **Risks/study notes:** Exception ordering is intentional and subtle; compiler optimization barriers are required to prevent folding/elision.

### `sources/base-system/glibc/sysdeps/sparc/fpu/fsetexcptflg.c`
- **Purpose:** Restores selected exception flags from saved `fexcept_t`.
- **Key symbols/config:** Clear selected bits then OR saved bits (`tmp &= ~mask; tmp |= saved&mask`).
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`, `<math.h>`, `<shlib-compat.h>`.
- **Integration role:** Write half of exception-flag save/restore API.
- **Risks/study notes:** Only modifies status flags requested by `excepts`; caller must provide matching mask to avoid partial restore mistakes.

### `sources/base-system/glibc/sysdeps/sparc/fpu/ftestexcept.c`
- **Purpose:** Tests which requested exception flags are currently set.
- **Key symbols/config:** Returns `tmp & excepts & FE_ALL_EXCEPT`; hidden/weak symbol wiring for `fetestexcept`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Fast query primitive for exception-state checks.
- **Risks/study notes:** Direct bit test, no synchronization semantics beyond FSR read.

### `sources/base-system/glibc/sysdeps/sparc/fpu/math-use-builtins-sqrt.h`
- **Purpose:** Compile-time policy flags for sqrt builtin usage on SPARC math code.
- **Key symbols/config:** `USE_SQRT_BUILTIN 1`, `USE_SQRTF_BUILTIN 1`, `USE_SQRTL_BUILTIN 0`, `USE_SQRTF128_BUILTIN 0`.
- **Dependencies:** Header consumed by math implementation selection logic elsewhere.
- **Integration role:** Guides whether compiler builtins are used per floating type.
- **Risks/study notes:** Long double / float128 builtins disabled; performance/accuracy tradeoffs likely handled in separate software paths.

