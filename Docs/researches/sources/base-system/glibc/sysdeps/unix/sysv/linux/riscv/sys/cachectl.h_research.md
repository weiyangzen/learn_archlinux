# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/sys/cachectl.h

Source group: `group-003170-8be40047ff62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/sys/cachectl.h`
- **Purpose:** Declares the RISC-V instruction-cache flush entrypoint exposed by glibc: `__riscv_flush_icache(start, end, flags)`.
- **Important symbols/config:** Include guard `_SYS_CACHECTL_H`; `__BEGIN_DECLS`/`__END_DECLS` for C++ compatibility; no flag constants defined here.
- **Dependencies:** `#include <features.h>` for glibc feature macros and declaration helpers.
- **Integration role:** Public arch-specific header used by code that needs explicit I-cache coherence after runtime code generation or patching.
- **Risks:** Header provides declaration only, so callers must know valid `flags` and address semantics from kernel/glibc implementation docs; misuse can lead to stale instruction fetch behavior.
- **Study notes:** Trace implementation and ABI contract in matching RISC-V glibc syscall wrapper/source files to confirm expected `flags` and error behavior.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/sys/hwprobe.h`
- **Purpose:** Defines/declares RISC-V hardware capability probing API via `__riscv_hwprobe`, including fallback key definitions when kernel headers are missing.
- **Important symbols/config:**  
  - `struct riscv_hwprobe { key, value }` and `RISCV_HWPROBE_KEY_*` constants.  
  - Compatibility type `__RISCV_HWPROBE_CPUS_TYPE`: either `cpu_set_t *` or transparent union with `unsigned long *` for older headers.  
  - `__riscv_hwprobe` declaration with nonnull/access attributes.  
  - `__riscv_hwprobe_t` function-pointer typedef for IFUNC selectors.  
  - Inline helper `__riscv_hwprobe_one(...)` returning `0`, `ENOSYS`, `ENOENT`, or underlying probe error.
- **Dependencies:** `features.h`, `sched.h`, `stddef.h`, `errno.h`, optional `<asm/hwprobe.h>` via `__has_include`.
- **Integration role:** Bridges kernel hwprobe ABI to glibc/runtime dispatch logic, especially IFUNC-based CPU feature selection.
- **Risks:**  
  - Fallback constants may become stale vs newer kernel UAPI.  
  - Dual pointer-type compatibility can hide migration issues in mixed-header environments.  
  - `__riscv_hwprobe_one` treats `NULL` function pointer as unsupported; exotic libc/platform behavior is explicitly caveated.
- **Study notes:** Compare with current Linux `asm/hwprobe.h` and glibc IFUNC users to map which keys drive dispatch and how negative `pair.key` is interpreted.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/sys/ucontext.h`
- **Purpose:** Defines RISC-V `ucontext_t`/`mcontext_t` machine context structures for signal/context save-restore.
- **Important symbols/config:**  
  - GP register storage: `__riscv_mc_gp_state[32]`, `greg_t`, `gregset_t`; MISC-only register index macros (`REG_PC`, `REG_RA`, etc., `NGREG`).  
  - FP state variants: `__riscv_mc_f_ext_state`, `__d_ext_state`, `__q_ext_state`; union `__riscv_mc_fp_state`.  
  - `ucontext_t` layout includes `uc_sigmask`, reserved padding, and `uc_mcontext` at end for future ISA extensibility.
- **Dependencies:** `features.h`, `bits/types/sigset_t.h`, `bits/types/stack_t.h`; feature-test gate `__USE_MISC`.
- **Integration role:** Core ABI-facing data layout used by signal handlers, unwinding/debug tooling, and context APIs on RISC-V Linux.
- **Risks:**  
  - File warns interface is “messed up” and may require breaking changes.  
  - Structure layout is ABI-sensitive; any mismatch with kernel sigcontext expectations is high impact.  
  - Future ISA extensions (for example vector state) imply expansion pressure and compatibility complexity.
- **Study notes:** Validate against kernel RISC-V signal frame/sigcontext definitions and glibc signal trampoline code to understand exact save/restore guarantees.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/sys/user.h`
- **Purpose:** Placeholder `sys/user.h` for this arch in glibc; currently contains only include guards.
- **Important symbols/config:** `_SYS_USER_H` guard only; no structs/macros exported.
- **Dependencies:** None beyond preprocessor.
- **Integration role:** Satisfies include-path/API presence expectations without providing arch-specific `sys/user` content.
- **Risks:** Consumers expecting ptrace/debug register structures from `sys/user.h` will not get them here; portability assumptions may fail.
- **Study notes:** Check other arches and Linux UAPI headers to see where equivalent user/ptrace structures are sourced for RISC-V builds.

