# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/fpu/fe_nomask.c

Source group: `group-003160-df758567deaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/fpu/fe_mask.c`

**Purpose**
- Implements `__fe_mask_env()` for Linux ppc64 to realize `FE_MASK_ENV` behavior: request masked FP exceptions, then return default FP environment pointer.

**Important symbols / configuration**
- `__fe_mask_env(void) -> const fenv_t *`
- Compile-time gate: `#if defined PR_SET_FPEXC && defined PR_FP_EXC_DISABLED`
- Uses `INTERNAL_SYSCALL_CALL(prctl, PR_SET_FPEXC, PR_FP_EXC_DISABLED)`
- Fallback path sets `errno` to `ENOSYS` via `__set_errno`
- Always returns `FE_DFL_ENV`

**Dependencies**
- `<fenv.h>` for `fenv_t`, `FE_DFL_ENV`
- Linux headers `<sys/prctl.h>`, `<sys/syscall.h>` for `prctl` constants/syscall plumbing
- glibc internal `<sysdep.h>` for `INTERNAL_SYSCALL_CALL`
- `<errno.h>` for `ENOSYS`/`errno`

**Integration role**
- Arch/OS-specific backend in glibc FPU env stack (`sysdeps/.../linux/powerpc64/fpu`).
- Bridges ISO C floating-point environment API semantics to Linux ppc64 kernel `prctl` FP exception control.

**Risks / edge cases**
- No runtime check of `prctl` return value; function returns `FE_DFL_ENV` even if syscall fails.
- Behavior depends on kernel support and header macro availability; unsupported builds only signal via `errno=ENOSYS`.
- Side effect is process-thread state mutation through `prctl`; callers may assume pure pointer-return behavior.

**Study notes**
- `FE_MASK_ENV` here is operational (syscall side effect) plus symbolic return (`FE_DFL_ENV`), not just static data.
- Good file to compare with other arch implementations for divergence in exception-mask mechanisms.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/fpu/fe_nomask.c`

**Purpose**
- Implements ppc64 Linux non-masked FP environment helper `__fe_nomask_env_priv()` used for `FE_NOMASK_ENV`-style behavior (enable precise FP exceptions), with ABI compatibility export for older libm.

**Important symbols / configuration**
- `__fe_nomask_env_priv(void) -> const fenv_t *`
- Compile-time gate: `#if defined PR_SET_FPEXC && defined PR_FP_EXC_PRECISE`
- Syscall: `INTERNAL_SYSCALL_CALL(prctl, PR_SET_FPEXC, PR_FP_EXC_PRECISE)`
- Fallback: `__set_errno(ENOSYS)`
- Returns `FE_ENABLED_ENV`
- ABI compatibility block:
  - `SHLIB_COMPAT(libm, GLIBC_2_3, GLIBC_2_19)`
  - `compat_symbol(libm, __fe_nomask_env_priv, __fe_nomask_env, GLIBC_2_3)`

**Dependencies**
- `<fenv_libc.h>` for libc-internal FP env constants (`FE_ENABLED_ENV`)
- `<sysdep.h>` internal syscall wrapper
- Linux `<sys/prctl.h>`, `<sys/syscall.h>`
- `<shlib-compat.h>` for symbol versioning
- `<errno.h>`

**Integration role**
- Provides Linux ppc64-specific implementation for unmasked/precise FP exception mode.
- Maintains historical libm ABI by mapping legacy `__fe_nomask_env` symbol to current private implementation in version range.

**Risks / edge cases**
- Same silent-failure pattern: return environment pointer regardless of syscall result.
- Macro-gated compile behavior can differ across kernel header versions.
- Symbol compatibility constraints can complicate refactors; ABI break risk if symbol/version handling changes.

**Study notes**
- Distinguishes internal implementation symbol (`__fe_nomask_env_priv`) from exported compat symbol.
- Useful example of glibc combining low-level kernel control with long-term symbol-version maintenance.

