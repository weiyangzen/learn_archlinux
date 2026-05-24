# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/fpu/libc_malloc_debug.abilist

Source group: `group-003152-cd285c909b7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/fpu/fe_mask.c`
- **Purpose:** Defines `__fe_mask_env()` for Linux ppc32 FPU handling of `FE_MASK_ENV`.
- **Important symbols/config:**
  - `__fe_mask_env(void)` returns `FE_DFL_ENV`.
  - Calls `prctl(PR_SET_FPEXC, PR_FP_EXC_DISABLED)` via `INTERNAL_SYSCALL_CALL`.
- **Dependencies:** `fenv.h`, Linux `prctl` constants from `sys/prctl.h`, glibc internal syscall wrapper (`sysdep.h`).
- **Integration role:** Bridges C floating-point environment API to Linux/PowerPC exception-control semantics; used when switching to masked/default exception mode.
- **Risks:**
  - Return value of `prctl` is ignored, so failure is silent.
  - Behavior is Linux+PowerPC specific; portability assumptions are unsafe outside this sysdeps path.
- **Study notes:** Compare with other arch implementations of `FE_MASK_ENV` to confirm whether silent `prctl` failure is intentional policy.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/fpu/fe_nomask.c`
- **Purpose:** Defines non-masked FP environment entry point for Linux ppc32 and keeps historical symbol compatibility.
- **Important symbols/config:**
  - `__fe_nomask_env_priv(void)` calls `prctl(PR_SET_FPEXC, PR_FP_EXC_PRECISE)` and returns `FE_ENABLED_ENV`.
  - `compat_symbol(... __fe_nomask_env, GLIBC_2_1)` under `SHLIB_COMPAT (libm, GLIBC_2_1, GLIBC_2_19)`.
- **Dependencies:** `fenv_libc.h`, `sys/prctl.h`, `sysdep.h`, `shlib-compat.h`.
- **Integration role:** Provides libm-visible `__fe_nomask_env` behavior for older ABI versions while using a private implementation symbol internally.
- **Risks:**
  - Same silent syscall-failure pattern as `fe_mask.c`.
  - Symbol-version compatibility logic is easy to break during refactors.
- **Study notes:** Correlate with `libm.abilist` entries for `__fe_nomask_env` and related `__fe_*_env` symbols.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/fpu/libc.abilist`
- **Purpose:** ABI contract file listing exported `libc.so` symbols and version tags for this target variant.
- **Important symbols/config:**
  - Format: `<VERSION> <SYMBOL> <TYPE>` where `F`=function, `D`=data (with size like `0x4`).
  - Covers versions from very old (`GLIBC_2.0`) through modern (`GLIBC_2.43`) entries.
- **Dependencies:** Consumed by glibc ABI validation tooling during build/test/release checks.
- **Integration role:** Guards symbol stability; any change indicates ABI growth/removal/retagging and must be deliberate.
- **Risks:**
  - Manual/accidental edits can create ABI regressions or false ABI drift.
  - Large surface area makes review difficult; subtle version-tag mistakes are high impact.
- **Study notes:** Treat as generated/maintained ABI baseline; when symbols change in code, update this list in lockstep with architecture-specific expectations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/fpu/libc_malloc_debug.abilist`
- **Purpose:** ABI list for `libc_malloc_debug` exports on this target.
- **Important symbols/config:**
  - Includes legacy hooks (`__malloc_hook`, `__free_hook`, `__realloc_hook`, `__memalign_hook`) and debug alloc APIs (`mcheck`, `mtrace`, `malloc_info`, etc.).
  - Versioned growth up to `GLIBC_2.43` (`free_sized`, `free_aligned_sized`).
- **Dependencies:** Same ABI-check pipeline model as other `.abilist` files.
- **Integration role:** Ensures debug malloc shim remains ABI-compatible for tooling and legacy consumers.
- **Risks:**
  - Hook-related symbols are historically sensitive/deprecated in many contexts; compatibility burden persists.
  - Mismatch with core malloc implementation changes can cause ABI/test failures.
- **Study notes:** Use this file to verify whether malloc-debug symbol exposure is expected before changing allocator-related exports.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/fpu/libm.abilist`
- **Purpose:** ABI contract for `libm.so` symbol exports for ppc32 FPU path.
- **Important symbols/config:**
  - Broad math API coverage (`sin`, `cos`, `pow`, complex math, TS 18661-style `f32/f64/f32x` families).
  - Includes floating-environment symbols: `__fe_dfl_env`, `__fe_enabled_env`, `__fe_nomask_env`, `__fe_nonieee_env`.
  - Version progression up to recent GLIBC tags (`GLIBC_2.44` entries shown).
- **Dependencies:** libm symbol-version scripts/tooling and ABI check framework.
- **Integration role:** Canonical export/version baseline for math and fenv interfaces, including compatibility aliases.
- **Risks:**
  - High churn risk with new math function families; easy to mis-version or omit aliases.
  - Cross-file coupling: `fe_nomask.c` behavior/symboling must remain consistent with this list.
- **Study notes:** For any libm symbol or fenv change, verify both implementation and this ABI list to avoid runtime/linker regressions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/fpu/localplt.data`
- **Purpose:** Declares expected local PLT references for this target (`libc.so`/`libm.so`).
- **Important symbols/config:**
  - `libc.so`: `_Unwind_Find_FDE`, `calloc`, `free`, `malloc`, `realloc`
  - `libm.so`: `matherr`
- **Dependencies:** Used by local-PLT validation checks in glibc test/build infrastructure.
- **Integration role:** Encodes allowed/known PLT calls so unexpected PLT entries are flagged.
- **Risks:**
  - Stale entries can hide real regressions or cause noisy failures when call patterns change.
  - `matherr` presence reflects legacy behavior surface that may surprise modern users.
- **Study notes:** If compiler/linker behavior changes PLT usage, update this file alongside check outputs rather than ad hoc suppression.

