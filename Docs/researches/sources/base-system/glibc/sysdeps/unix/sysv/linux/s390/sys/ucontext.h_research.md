# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/sys/ucontext.h

Source group: `group-003174-d391fe158517`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/sys/elf.h`

- **Purpose**: Legacy compatibility shim for S/390 Linux; marks `<sys/elf.h>` obsolete and redirects consumers to `<sys/procfs.h>`.
- **Important symbols/config**:
  - Include guard `_SYS_ELF_H`.
  - Preprocessor warning: `#warning "This header is obsolete; use <sys/procfs.h> instead."`
- **Dependencies**: Directly includes `<sys/procfs.h>`.
- **Integration role**: Keeps old code building while steering users toward the maintained procfs interface.
- **Risks**:
  - Builds with `-Werror` may fail due to `#warning`.
  - Any code still including this is carrying technical debt.
- **Study notes**: Treat as a deprecation bridge, not a functional ELF API surface.

---

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/sys/ptrace.h`

- **Purpose**: S/390-specific `ptrace` request constants and aliases for debugger/tracer tooling compatibility on Linux.
- **Important symbols/config**:
  - `enum __ptrace_request` defines request IDs (`PTRACE_TRACEME`, `PTRACE_ATTACH`, `PTRACE_SETOPTIONS`, S/390-specific `PTRACE_*_USR_AREA`, `PTRACE_ENABLE_TE`, etc.).
  - PT-style aliases (`PT_READ_I`, `PT_ATTACH`, etc.) map to `PTRACE_*`.
  - Conflict-avoidance block: if `_LINUX_PTRACE_H` or `_S390_PTRACE_H` already defined, many `PTRACE_*` macros are `#undef`ed first.
  - Includes shared extension definitions via `<bits/ptrace-shared.h>`.
- **Dependencies**:
  - `<features.h>`, `<bits/types.h>`, `<bits/ptrace-shared.h>`.
  - C linkage wrappers via `__BEGIN_DECLS`/`__END_DECLS`.
- **Integration role**: Forms glibc’s architecture-specific ptrace ABI contract for debuggers (`gdb`, `strace`) and low-level tracing tools.
- **Risks**:
  - Tight numeric ABI coupling with kernel ptrace request values; mismatches break tooling.
  - Heavy macro/enum aliasing can create subtle include-order issues.
  - Self-referential macro defines (e.g., `#define PTRACE_SEIZE PTRACE_SEIZE`) are intentional for preprocessor visibility but non-obvious to readers.
- **Study notes**: Read alongside Linux UAPI ptrace headers and `bits/ptrace-shared.h` to separate generic vs S/390-only requests.

---

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/sys/ucontext.h`

- **Purpose**: Defines user-context and machine-context data types for S/390 signal handling/context switching APIs (`ucontext_t` family).
- **Important symbols/config**:
  - `__ctx(fld)` macro changes field naming based on `__USE_MISC` (public names vs `__`-prefixed internal names).
  - Core types: `__psw_t`, `greg_t`, `gregset_t`, `fpreg_t`, `fpregset_t`, `mcontext_t`, `ucontext_t`.
  - `__NGREG` = 27 (`NGREG` exposed under `__USE_MISC`).
  - Alignment constraints on `__psw_t` and `gregset_t` (`__aligned__(8)`), explicitly noting kernel compatibility.
- **Dependencies**:
  - `<features.h>`, `<bits/types/sigset_t.h>`, `<bits/types/stack_t.h>`.
- **Integration role**: ABI-critical structure layout used by signal frames, context save/restore, and tooling that inspects machine state.
- **Risks**:
  - Any layout/alignment drift from kernel expectations can corrupt context handling.
  - Conditional field naming can confuse mixed-source consumers if feature-test macros differ.
- **Study notes**: Compare with kernel S/390 `ucontext`/`sigcontext` definitions when debugging signal-frame or unwinding issues.

---

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/sys/user.h`

- **Purpose**: GDB-oriented definitions for S/390 user register/core-dump layout (`struct user` and sub-structures).
- **Important symbols/config**:
  - Explicit warning in comments: intended for **GDB usage**.
  - Structures: `_user_psw_struct`, `_user_fpregs_struct`, `_user_per_struct`, `_user_regs_struct`, `struct user`.
  - Page/layout macros: `PAGE_SHIFT`, `PAGE_SIZE`, `PAGE_MASK`, `NBPG`, `UPAGES`.
  - Address helpers: `HOST_TEXT_START_ADDR`, `HOST_STACK_END_ADDR`.
- **Dependencies**: No includes; standalone type/macro definitions.
- **Integration role**: Legacy/debug ABI surface used by debuggers and core-file readers to interpret process state.
- **Risks**:
  - Not a general-purpose stable programming interface despite being in libc headers.
  - Bitfields and machine-word assumptions are architecture/ABI-sensitive.
  - Strong coupling to debugger/core format expectations; changes can break tooling.
- **Study notes**: Use only for debugger/core introspection contexts; prefer modern procfs/ptrace interfaces for runtime process control.

