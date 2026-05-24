# Research: sources/base-system/glibc/sysdeps/mips/fpu/math-use-builtins-sqrt.h

Source group: `group-002821-50f1d95c6c18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/mips/fpu/fclrexcpt.c`
- **Purpose:** Implements `__feclearexcept`/`feclearexcept` to clear selected FP exception flags in MIPS FCSR.
- **Important symbols/config:** `FE_ALL_EXCEPT` mask; `CAUSE_SHIFT` handling; clears both flag bits and cause bits.
- **Dependencies:** `<fenv.h>`, `<fenv_libc.h>`, `<fpu_control.h>`, `_FPU_GETCW`, `_FPU_SETCW`.
- **Integration role:** Core `fenv` API backend for MIPS; exported with hidden/weak aliases for libc/libm symbol plumbing.
- **Risks/study notes:** Clearing flags without clearing cause bits would retrigger exceptions on writeback; this file explicitly avoids that hazard.

### `sources/base-system/glibc/sysdeps/mips/fpu/fedisblxcpt.c`
- **Purpose:** Implements `fedisableexcept` to disable trapping for selected exceptions.
- **Important symbols/config:** `ENABLE_MASK`, `ENABLE_SHIFT`, `FE_ALL_EXCEPT`; returns previous enable mask.
- **Dependencies:** Same low-level control-word access via `_FPU_GETCW/_FPU_SETCW`.
- **Integration role:** GNU extension API for runtime trap-mask control on MIPS.
- **Risks/study notes:** Assumes enable bits are encoded as shifted `FE_*`; correctness depends on `fenv_libc.h` bit layout matching FCSR.

### `sources/base-system/glibc/sysdeps/mips/fpu/feenablxcpt.c`
- **Purpose:** Implements `feenableexcept` to enable trapping for selected exceptions.
- **Important symbols/config:** Uses `ENABLE_MASK/ENABLE_SHIFT`; ORs requested masked exceptions into enable field.
- **Dependencies:** `<fenv.h>`, `<fenv_libc.h>`, `<fpu_control.h>`.
- **Integration role:** Counterpart to `fedisableexcept`; used by code that wants synchronous FP traps.
- **Risks/study notes:** Same bit-layout coupling risk as disable path; no validation beyond `FE_ALL_EXCEPT` masking.

### `sources/base-system/glibc/sysdeps/mips/fpu/fegetenv.c`
- **Purpose:** Implements `__fegetenv`/`fegetenv` to snapshot full FP environment.
- **Important symbols/config:** Direct control-word copy into `fenv_t`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Baseline save primitive used by hold/update/restore flows.
- **Risks/study notes:** Minimal logic, so portability risk is mostly `fenv_t` layout compatibility with MIPS definition.

### `sources/base-system/glibc/sysdeps/mips/fpu/fegetexcept.c`
- **Purpose:** Implements `fegetexcept` to read currently enabled exception traps.
- **Important symbols/config:** Extracts enable field via `(exc & ENABLE_MASK) >> ENABLE_SHIFT`.
- **Dependencies:** `<fenv.h>`, `<fenv_libc.h>`, `<fpu_control.h>`.
- **Integration role:** Read-side counterpart for `feenableexcept`/`fedisableexcept`.
- **Risks/study notes:** Returns raw `FE_*`-style bitmask; consumers must not assume ISO C availability everywhere (GNU extension).

### `sources/base-system/glibc/sysdeps/mips/fpu/fegetmode.c`
- **Purpose:** Implements `fegetmode` to snapshot control modes (`femode_t`).
- **Important symbols/config:** Copies full CW into `*modep` without filtering.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Part of mode-only API (`fegetmode`/`fesetmode`) distinct from full environment ops.
- **Risks/study notes:** Since full CW is stored, later restore behavior depends on `fesetmode` masking strategy.

### `sources/base-system/glibc/sysdeps/mips/fpu/fegetround.c`
- **Purpose:** Implements `__fegetround`/`fegetround`.
- **Important symbols/config:** Returns `cw & _FPU_RC_MASK`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Standard rounding-mode query hook for libm/libc math behavior.
- **Risks/study notes:** Assumes rounding mode maps exactly to `_FPU_RC_MASK` bits with no translation.

### `sources/base-system/glibc/sysdeps/mips/fpu/feholdexcpt.c`
- **Purpose:** Implements `__feholdexcept`/`feholdexcept`: save env, clear traps and accrued exceptions.
- **Important symbols/config:** Saves `__fp_control_register`; clears `_FPU_MASK_{V,Z,O,U,I}` and `FE_ALL_EXCEPT`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Used before numerically sensitive regions that must run non-stop and restore later.
- **Risks/study notes:** Uses explicit mask list, so maintainers must keep it synchronized with architecture exception set.

### `sources/base-system/glibc/sysdeps/mips/fpu/fenv_libc.h`
- **Purpose:** Internal bit-layout constants for MIPS fenv implementation.
- **Important symbols/config:** `ENABLE_MASK=0x00F80U`, `CAUSE_MASK=0x1F000U`, `ENABLE_SHIFT=5`, `CAUSE_SHIFT=10`.
- **Dependencies:** Consumed by multiple `.c` files and `fenv_private.h`.
- **Integration role:** Central contract mapping `FE_*` flags to MIPS FCSR enable/cause fields.
- **Risks/study notes:** Any wrong constant here breaks multiple APIs subtly; high leverage header for audits.

### `sources/base-system/glibc/sysdeps/mips/fpu/fenv_private.h`
- **Purpose:** MIPS-optimized inline implementations for internal math runtime fenv operations.
- **Important symbols/config:** `_FPU_MASK_ALL`; inline helpers for hold/setround/setenv/update/test; `HAVE_RM_CTX`; `rm_ctx` variants tracking `updated_status`.
- **Dependencies:** `<fenv.h>`, `<fenv_libc.h>`, `<fpu_control.h>`, plus `#include_next <fenv_private.h>`.
- **Integration role:** Performance path for libm internals, avoiding external function-call overhead.
- **Risks/study notes:** Bit-level semantics are dense; especially `libc_feupdateenv_test_mips` where cause-bit reassertion can trigger traps by design.

### `sources/base-system/glibc/sysdeps/mips/fpu/fesetenv.c`
- **Purpose:** Implements `__fesetenv`/`fesetenv` to install FP environment.
- **Important symbols/config:** Special-cases `FE_DFL_ENV` -> `_FPU_DEFAULT`, `FE_NOMASK_ENV` -> `_FPU_IEEE`; pipeline flush read before write.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Core restore primitive used by higher-level env APIs.
- **Risks/study notes:** Sentinel-pointer handling is ABI-critical; wrong comparison logic would mis-handle default/nonmask modes.

### `sources/base-system/glibc/sysdeps/mips/fpu/fesetexcept.c`
- **Purpose:** Implements `fesetexcept` to set exception flags directly.
- **Important symbols/config:** ORs `(excepts & FE_ALL_EXCEPT)` into current CW.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** C11/C2x style targeted flag-setting API in MIPS backend.
- **Risks/study notes:** Sets flags only, not cause bits; differs intentionally from raise semantics (`feraiseexcept`).

### `sources/base-system/glibc/sysdeps/mips/fpu/fesetmode.c`
- **Purpose:** Implements `fesetmode` for mode-only restore.
- **Important symbols/config:** `FCSR_STATUS 0xfe83f07c` preserved from current CW; writes only non-status subset from mode/default.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Allows changing control modes while retaining live status/flags.
- **Risks/study notes:** Magic mask is architecture-specific and opaque; this constant is a key review point for ISA/FCSR revisions.

### `sources/base-system/glibc/sysdeps/mips/fpu/fesetround.c`
- **Purpose:** Implements `__fesetround`/`fesetround`.
- **Important symbols/config:** Validates `round` fits `_FPU_RC_MASK`; returns `1` on invalid mode.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Standard rounding control entrypoint used by both apps and internal math context code.
- **Risks/study notes:** Nonzero error return is simple but callers must check it; no errno side channel here.

### `sources/base-system/glibc/sysdeps/mips/fpu/feupdateenv.c`
- **Purpose:** Implements `__feupdateenv`/`feupdateenv`: restore env and re-raise prior exceptions.
- **Important symbols/config:** Saves `FE_ALL_EXCEPT`, calls `__fesetenv`, then `__feraiseexcept(saved)`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`, relies on internal symbols `__fesetenv` and `__feraiseexcept`.
- **Integration role:** Standard “restore + preserve accrued exceptions” semantic required by C fenv.
- **Risks/study notes:** Re-raising can trap depending on enabled bits in restored env; that behavior is intentional but easy to misread.

### `sources/base-system/glibc/sysdeps/mips/fpu/fgetexcptflg.c`
- **Purpose:** Implements `fegetexceptflag` to snapshot selected exception flags.
- **Important symbols/config:** Saves only `temp & excepts & FE_ALL_EXCEPT`; intentionally excludes cause/other bits.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Paired with `fesetexceptflag` for save/restore of flag subsets.
- **Risks/study notes:** Comment highlights critical safety rule: do not persist cause bits, or restores may generate spurious exceptions.

### `sources/base-system/glibc/sysdeps/mips/fpu/fraiseexcpt.c`
- **Purpose:** Implements `__feraiseexcept`/`feraiseexcept` to raise exceptions.
- **Important symbols/config:** Sets both flag bits and `(excepts << CAUSE_SHIFT)` cause bits after `FE_ALL_EXCEPT` masking.
- **Dependencies:** `<fenv.h>`, `<fenv_libc.h>`, `<fpu_control.h>`.
- **Integration role:** Canonical raise primitive used directly and by `feupdateenv`.
- **Risks/study notes:** Trap generation depends on enable bits; this dual-bit write is central MIPS behavior to understand.

### `sources/base-system/glibc/sysdeps/mips/fpu/fsetexcptflg.c`
- **Purpose:** Implements `fesetexceptflag` to restore chosen flag bits from saved representation.
- **Important symbols/config:** Masks `excepts` with `FE_ALL_EXCEPT`; updates only selected flag bits via merge expression.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Safe restore counterpart to `fegetexceptflag`.
- **Risks/study notes:** Ignores non-flag bits from `*flagp`, preventing accidental control/cause corruption.

### `sources/base-system/glibc/sysdeps/mips/fpu/ftestexcept.c`
- **Purpose:** Implements `__fetestexcept`/`fetestexcept`.
- **Important symbols/config:** Returns `cw & excepts & FE_ALL_EXCEPT`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Standard query API for currently raised exception flags.
- **Risks/study notes:** Straightforward, but correctness still hinges on FE bit definitions matching hardware flag positions.

### `sources/base-system/glibc/sysdeps/mips/fpu/math-use-builtins-fma.h`
- **Purpose:** Compile-time policy for enabling compiler built-in FMA usage on MIPS.
- **Important symbols/config:** `__mips_isa_rev >= 6`; `__mips_single_float`; sets `USE_FMA_BUILTIN`, `USE_FMAF_BUILTIN`, disables `FMAL/FMAF128`.
- **Dependencies:** `<isarev.h>` and compiler predefined macros.
- **Integration role:** Guides libm math implementation selection for fused multiply-add paths.
- **Risks/study notes:** Correctness/perf tradeoff depends on ISA and FP subset detection; single-float mode disables double FMA builtin as intended.

### `sources/base-system/glibc/sysdeps/mips/fpu/math-use-builtins-sqrt.h`
- **Purpose:** Compile-time policy for enabling sqrt built-ins.
- **Important symbols/config:** Enables `USE_SQRT_BUILTIN` and `USE_SQRTF_BUILTIN` when `_MIPS_ISA >= _MIPS_ISA_MIPS2`; disables long-double/float128 variants.
- **Dependencies:** `<sgidefs.h>` for ISA macros.
- **Integration role:** Chooses fast builtin sqrt paths in libm where ISA guarantees support.
- **Risks/study notes:** Coarse ISA gating; if toolchain/ABI quirks exist, this header is where feature assumptions are encoded.

