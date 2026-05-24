# Research: sources/base-system/glibc/sysdeps/csky/fpu/fix-fp-int-convert-overflow.h

Source group: `group-002679-56fd1222d01f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/csky/fpu/fclrexcpt.c`
- **Purpose:** Implements `feclearexcept` for C-SKY by clearing selected exception state in FPSR.
- **Important symbols/config:** `FE_ALL_EXCEPT`, `CAUSE_SHIFT`, `_FPU_GETFPSR`, `_FPU_SETFPSR`, `__feclearexcept`.
- **Dependencies:** `fenv.h`, `fenv_libc.h`, `fpu_control.h`; glibc symbol plumbing via `libm_hidden_def`/`weak_alias`.
- **Integration role:** Architecture backend for standard `feclearexcept`, mapped into libm/libc symbol visibility rules.
- **Risks:** Clears both `excepts` and `(excepts << CAUSE_SHIFT)`; correctness depends on C-SKY’s dual-bit exception encoding assumptions.
- **Study notes:** Compare with `fesetexceptflag`/`fetestexcept` to validate consistent treatment of status vs cause bit lanes.

### `sources/base-system/glibc/sysdeps/csky/fpu/fedisblxcpt.c`
- **Purpose:** Implements GNU extension `fedisableexcept` by clearing enable bits in FP control word.
- **Important symbols/config:** `ENABLE_MASK`, `ENABLE_SHIFT`, `_FPU_GETCW`, `_FPU_SETCW`.
- **Dependencies:** `fenv_libc.h` bit layout constants and `fpu_control.h` register accessors.
- **Integration role:** Runtime trap-mask control used by code wanting non-stop exception behavior.
- **Risks:** Always returns prior enable mask even for unsupported requested bits (masked out), so caller must not assume full request applied.
- **Study notes:** Pair with `feenableexcept` and `fegetexcept` to confirm API-level round-trip behavior.

### `sources/base-system/glibc/sysdeps/csky/fpu/feenablxcpt.c`
- **Purpose:** Implements GNU extension `feenableexcept` by setting exception-enable bits.
- **Important symbols/config:** `ENABLE_MASK`, `ENABLE_SHIFT`, `FE_ALL_EXCEPT`, `_FPU_GETCW`, `_FPU_SETCW`.
- **Dependencies:** `fenv_libc.h`, `fpu_control.h`.
- **Integration role:** Enables synchronous traps for selected FP exceptions on C-SKY.
- **Risks:** No validation beyond `FE_ALL_EXCEPT` masking; behavior for mixed/invalid caller masks is silent truncation.
- **Study notes:** Verify interaction with `__feupdateenv`/`__feraiseexcept` when traps become enabled after env restore.

### `sources/base-system/glibc/sysdeps/csky/fpu/fegetenv.c`
- **Purpose:** Saves current floating-point environment (`FPCR` + `FPSR`) into `fenv_t`.
- **Important symbols/config:** `__fegetenv`, `envp->__fpcr`, `envp->__fpsr`.
- **Dependencies:** `fenv.h` structure internals and `fpu_control.h` read macros.
- **Integration role:** Core primitive for env save/restore APIs (`feholdexcept`, `feupdateenv`, etc.).
- **Risks:** Hard-codes `fenv_t` internal fields; ABI/layout must match C-SKY `fenv.h`.
- **Study notes:** Check consistency with `__fesetenv` handling of reserved bits.

### `sources/base-system/glibc/sysdeps/csky/fpu/fegetexcept.c`
- **Purpose:** Returns currently enabled exception traps.
- **Important symbols/config:** `fegetexcept`, `ENABLE_MASK`, `ENABLE_SHIFT`.
- **Dependencies:** `fenv_libc.h` for control-word bit extraction.
- **Integration role:** Read-side complement to `feenableexcept`/`fedisableexcept`.
- **Risks:** Returns raw enabled mask subset; callers may misinterpret as pending exception flags.
- **Study notes:** Document semantic distinction: enable-state (FPCR) vs raised-state (FPSR).

### `sources/base-system/glibc/sysdeps/csky/fpu/fegetmode.c`
- **Purpose:** Stores current control mode (`femode_t`) from FP control word.
- **Important symbols/config:** `fegetmode`, `_FPU_GETCW`.
- **Dependencies:** `fenv.h` (`femode_t`) and `fpu_control.h`.
- **Integration role:** Mode-only snapshot API (separate from full `fenv_t`).
- **Risks:** Assumes `femode_t` can hold full control word encoding on this target.
- **Study notes:** Cross-check with `fesetmode` for `FE_DFL_MODE` special handling.

### `sources/base-system/glibc/sysdeps/csky/fpu/fegetround.c`
- **Purpose:** Reads active rounding mode.
- **Important symbols/config:** `__FE_ROUND_MASK`, `_FPU_GETCW`, `__fegetround`.
- **Dependencies:** `fenv.h`, `fpu_control.h`, symbol alias/hide macros.
- **Integration role:** Standard `fegetround` entry point for math runtime decisions.
- **Risks:** Returns masked raw mode bits; relies on mode constants matching mask representation.
- **Study notes:** Compare with `libc_fesetround_vfp` implementation to ensure shared mask logic.

### `sources/base-system/glibc/sysdeps/csky/fpu/feholdexcpt.c`
- **Purpose:** Implements `feholdexcept` by delegating to private helper.
- **Important symbols/config:** `__feholdexcept`, `libc_feholdexcept_vfp`.
- **Dependencies:** `fenv_private.h` helper layer; `fenv_t` ABI.
- **Integration role:** Thin architecture wrapper binding generic API to C-SKY inline backend.
- **Risks:** Includes `<stdio.h>` unused (hygiene issue only).
- **Study notes:** Helper does both env save and non-stop/flag clear; verify exact standard semantics via helper.

### `sources/base-system/glibc/sysdeps/csky/fpu/fenv_libc.h`
- **Purpose:** Defines C-SKY-specific exception bit masks/shifts for fenv operations.
- **Important symbols/config:** `ENABLE_MASK`, `CAUSE_MASK`, `ENABLE_SHIFT`, `CAUSE_SHIFT`.
- **Dependencies:** Consumed broadly by `fe*except*` implementations.
- **Integration role:** Canonical mapping between `FE_*` flags and FPCR/FPSR bit locations.
- **Risks:** Single point of truth; any mismatch with hardware docs breaks multiple APIs silently.
- **Study notes:** Validate against `fpu_control.h` register definitions and exception layout comments.

### `sources/base-system/glibc/sysdeps/csky/fpu/fenv_private.h`
- **Purpose:** C-SKY private inline backend for rounding/env/exceptions fast paths and context helpers.
- **Important symbols/config:** `libc_feholdexcept_vfp`, `libc_fesetround_vfp`, `libc_feupdateenv_test_vfp`, context APIs, `HAVE_RM_CTX`, macro remaps, `include_next <fenv_private.h>`.
- **Dependencies:** `fenv.h`, `fpu_control.h`, `fenv_libc.h`, generic parent `fenv_private.h`.
- **Integration role:** Central implementation layer reused by multiple exported wrappers; minimizes duplicated arch logic.
- **Risks:** Uses `FE_DOWNWARD` as rounding-bit selector in several places; depends on target constant encoding being mask-compatible. Also invokes `__feraiseexcept` during update path, which can introduce trap/side-effect sensitivity.
- **Study notes:** Highest-value audit target in this group; verify rounding-mask correctness and preserved bits across all helper writes.

### `sources/base-system/glibc/sysdeps/csky/fpu/fesetenv.c`
- **Purpose:** Installs full floating-point environment, including defaults and nomask variants.
- **Important symbols/config:** `FE_DFL_ENV`, `FE_NOMASK_ENV`, `_FPU_RESERVED`, `_FPU_FPSR_RESERVED`, `_FPU_DEFAULT`, `_FPU_FPCR_IEEE`.
- **Dependencies:** `fenv.h`, `fpu_control.h`.
- **Integration role:** Core restore primitive used directly and by higher-level APIs.
- **Risks:** Pointer-identity checks for special environments are intentional but strict; custom env pointers must use exact constants or normal path.
- **Study notes:** Reserved-bit preservation is explicit and important; this file defines the canonical write-order (`FPSR` then `FPCR`).

### `sources/base-system/glibc/sysdeps/csky/fpu/fesetexcept.c`
- **Purpose:** Sets selected exception flags in status register without computing operations.
- **Important symbols/config:** `fesetexcept`, `FE_ALL_EXCEPT`, `CAUSE_SHIFT`.
- **Dependencies:** `fenv_libc.h` cause-bit mapping; `fpu_control.h`.
- **Integration role:** Flag-manipulation API complementing clear/test/get/setflag calls.
- **Risks:** Pure flag write does not necessarily trigger synchronous traps; callers needing traps should use `feraiseexcept`.
- **Study notes:** Efficient conditional write (`if (new_fpsr != fpsr)`) avoids unnecessary register update.

### `sources/base-system/glibc/sysdeps/csky/fpu/fesetmode.c`
- **Purpose:** Installs control mode (`femode_t`) or default mode constant.
- **Important symbols/config:** `FE_DFL_MODE`, `_FPU_DEFAULT`, `_FPU_SETCW`.
- **Dependencies:** `fenv.h`, `fpu_control.h`.
- **Integration role:** Mode-only setter used where status flags should not be restored.
- **Risks:** Direct control-word write; does not preserve prior mode bits if caller-provided value is malformed.
- **Study notes:** Simple API, but correctness depends on external validation of `femode_t` contents.

### `sources/base-system/glibc/sysdeps/csky/fpu/fesetround.c`
- **Purpose:** Exports `fesetround` using private VFP helper.
- **Important symbols/config:** `__fesetround`, `libc_fesetround_vfp`.
- **Dependencies:** `fenv_private.h` for actual rounding logic.
- **Integration role:** Public wrapper keeping rounding implementation centralized in private header.
- **Risks:** Includes `<stdio.h>` unused; functional risk mainly inherited from helper’s rounding-bit masking strategy.
- **Study notes:** Verify that helper rejects/normalizes invalid `round` values as required by expected API behavior.

### `sources/base-system/glibc/sysdeps/csky/fpu/feupdateenv.c`
- **Purpose:** Saves current exceptions, restores target environment, then re-raises saved exceptions.
- **Important symbols/config:** `CAUSE_SHIFT`, `FE_ALL_EXCEPT`, `__fesetenv`, `feraiseexcept`.
- **Dependencies:** `fenv_libc.h` and core env APIs.
- **Integration role:** Implements standard `feupdateenv` semantics for exception propagation across env restore.
- **Risks:** Re-raising exceptions via arithmetic side effects may trigger traps depending on newly restored enables; this is intended but operationally sensitive.
- **Study notes:** Compare with `libc_feupdateenv_test_vfp` helper to check consistency between inline and out-of-line paths.

### `sources/base-system/glibc/sysdeps/csky/fpu/fgetexcptflg.c`
- **Purpose:** Implements `fegetexceptflag` by reading current raised exceptions.
- **Important symbols/config:** `fegetexceptflag`, `libc_fetestexcept_vfp`.
- **Dependencies:** Private helper layer plus standard fenv interfaces.
- **Integration role:** Stores portable `fexcept_t` snapshot for later restore.
- **Risks:** Depends on helper returning representation compatible with `fexcept_t`; includes unused `<stdio.h>`.
- **Study notes:** Check parity with `fesetexceptflag` round-trip for each `FE_*` bit.

### `sources/base-system/glibc/sysdeps/csky/fpu/fix-fp-int-convert-overflow.h`
- **Purpose:** Enables target-specific workarounds for FP-to-integer overflow exception behavior.
- **Important symbols/config:** `FIX_*_CONVERT_OVERFLOW` macros all set to `1`.
- **Dependencies:** Consumed by conversion templates/paths elsewhere in glibc math code.
- **Integration role:** Compile-time policy toggle ensuring IEEE-invalid behavior on out-of-range conversions.
- **Risks:** May trade performance for correctness/compatibility; broad enablement affects float/double/long double and long/long long variants.
- **Study notes:** Track where these macros gate alternative code paths to estimate runtime impact.

### `sources/base-system/glibc/sysdeps/csky/fpu/fraiseexcpt.c`
- **Purpose:** Implements `feraiseexcept` by executing FP operations that trigger each requested exception.
- **Important symbols/config:** `__feraiseexcept`, `FE_INVALID`, `FE_DIVBYZERO`, `FE_OVERFLOW`, `FE_UNDERFLOW`, `FE_INEXACT`, `__FE_DENORMAL`, `__csky_fpuv1__`.
- **Dependencies:** `float.h`, `math.h`, inline asm constraints/opcodes, fenv constants.
- **Integration role:** Canonical exception-raising backend used directly and by `feupdateenv`/private helpers.
- **Risks:** Highly architecture/compiler-sensitive inline asm; exception ordering is deliberate but generated ops can still have secondary effects. `__FE_DENORMAL` path only in non-v1 branch.
- **Study notes:** Good candidate for hardware regression tests across FPU versions and optimization levels.

### `sources/base-system/glibc/sysdeps/csky/fpu/fsetexcptflg.c`
- **Purpose:** Restores selected exception flags from stored `fexcept_t`.
- **Important symbols/config:** `fesetexceptflag`, `CAUSE_SHIFT`, `FE_ALL_EXCEPT`.
- **Dependencies:** FPSR access macros and cause-bit mapping.
- **Integration role:** Completes `fegetexceptflag`/`fesetexceptflag` save-restore workflow.
- **Risks:** Rebuilds and writes shifted temp value; may drop non-target FPSR bits if those bits are meaningful beyond cause flags.
- **Study notes:** Validate against C-SKY FPSR definition to ensure reserved/other status bits are preserved as required.

### `sources/base-system/glibc/sysdeps/csky/fpu/ftestexcept.c`
- **Purpose:** Implements `fetestexcept` using private helper.
- **Important symbols/config:** `__fetestexcept`, `libc_fetestexcept_vfp`.
- **Dependencies:** `fenv_private.h` helper and fenv constants.
- **Integration role:** Public raised-exception query endpoint for C-SKY.
- **Risks:** Includes unused `<stdio.h>`; functional behavior depends on helper’s CAUSE_SHIFT extraction.
- **Study notes:** Cross-check with `fesetexcept`, `feclearexcept`, and `feupdateenv` to ensure consistent observable exception state transitions.

