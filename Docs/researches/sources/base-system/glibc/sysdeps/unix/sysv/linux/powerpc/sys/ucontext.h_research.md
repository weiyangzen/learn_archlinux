# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/sys/ucontext.h

Source group: `group-003163-16c6394f4214`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/sys/ptrace.h`

- **Purpose**: PowerPC/Linux glibc user header for `ptrace` request IDs, exposing architecture-specific and generic tracing operations through `enum __ptrace_request`.
- **Important symbols/configuration**:
  - `enum __ptrace_request` values for classic ops (`PTRACE_TRACEME`, `PTRACE_PEEK*`, `PTRACE_POKE*`, `PTRACE_CONT`, `PTRACE_SINGLESTEP`), PowerPC-specific register ops (`PTRACE_GETVRREGS`, `PTRACE_GETEVRREGS`, `PTRACE_GETVSRREGS`, `PTRACE_GETREGS64`), and newer Linux ops (`PTRACE_SEIZE`, `PTRACE_GETREGSET`, `PTRACE_GET_SYSCALL_INFO`, `PTRACE_GET_RSEQ_CONFIGURATION`).
  - Legacy aliases `PT_*` map to `PTRACE_*` for compatibility.
  - Pre-undef block guarded by `_LINUX_PTRACE_H` / `_ASM_POWERPC_PTRACE_H` prevents kernel header macros from colliding with enum names.
- **Dependencies**:
  - `<features.h>`, `<bits/types.h>`, and trailing `<bits/ptrace-shared.h>` for shared ptrace constants/types.
- **Integration role**:
  - ABI bridge between glibc and Linux kernel ptrace request numbers on PowerPC.
  - Used by debuggers, tracers, seccomp tooling, syscall inspection, and signal manipulation code.
- **Risks / caveats**:
  - Numeric request values are kernel ABI and must not drift.
  - Mixed inclusion with kernel headers is fragile without the explicit `#undef` cleanup.
  - Self-referential compatibility macros (e.g., `#define PTRACE_GETREGSET PTRACE_GETREGSET`) are intentional no-op aliases but can confuse static analysis/readers.
- **Study notes**:
  - Separate mentally into three groups: classic Unix ptrace, PowerPC register extensions, and modern Linux ptrace extensions (`0x4200+` range).
  - Cross-read with `bits/ptrace-shared.h` for event/option constants not defined inline here.

---

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/sys/ucontext.h`

- **Purpose**: Defines PowerPC `ucontext_t`/`mcontext_t` machine context layouts used by signal handling, context switching APIs, and user-space unwinding.
- **Important symbols/configuration**:
  - `__ctx(fld)` macro changes field names based on `__USE_MISC` (public vs `__`-prefixed ABI names).
  - Major split by `__WORDSIZE`:
    - **32-bit**: explicit `gregset_t`, `fpregset_t`, `vrregset_t`, and `ucontext_t` layout with compatibility padding/indirection (`uc_mcontext` union + `uc_reg_space`).
    - **64-bit**: `mcontext_t` closely tracks kernel `sigcontext`, including `v_regs` pointer and `vmx_reserve` backing store for VMX/Altivec.
  - Register count macros: `__NGREG`, `__NFPREG`, `__NVRREG` (and `NGREG`/`NFPREG`/`NVRREG` under `__USE_MISC`).
  - Alignment constraints: VMX/Altivec register containers require 16-byte alignment.
- **Dependencies**:
  - `<features.h>`, `<bits/types/sigset_t.h>`, `<bits/types/stack_t.h>`.
  - Forward declaration `struct __ctx(pt_regs)` ties to kernel register structures.
- **Integration role**:
  - Core ABI contract for signal frame restoration and user-level context APIs.
  - Serves compatibility across kernel generations and old user binaries, especially in 32-bit layout decisions.
- **Risks / caveats**:
  - Highly ABI-sensitive struct packing/alignment; any field/order change is breaking.
  - 64-bit comment explicitly warns `v_regs` may be absent unless `AT_HWCAP` reports `PPC_FEATURE_HAS_ALTIVEC`; dereferencing blindly is unsafe.
  - 32-bit `uc_mcontext` indirection means register storage is not guaranteed at a fixed offset; code must follow provided pointers.
- **Study notes**:
  - Read this as ABI history encoded in structs: backward compatibility and heterogeneous kernel behavior drive complexity.
  - For practical debugging/unwinding, map `ucontext_t -> uc_mcontext -> register sets` differently for 32-bit vs 64-bit paths.

---

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/sys/user.h`

- **Purpose**: Exposes legacy `struct user` view of process/core state for PowerPC, traditionally used by ptrace/core-dump tooling and debuggers.
- **Important symbols/configuration**:
  - `struct user` fields include `struct pt_regs regs`, segment sizes (`u_tsize/u_dsize/u_ssize`), start addresses, signal cause, `u_ar0` register anchor, magic, and command name `u_comm[32]`.
- **Dependencies**:
  - `<asm/ptrace.h>` for `struct pt_regs`.
  - `<stddef.h>`, `<features.h>`.
- **Integration role**:
  - Compatibility header for old debugger/corefile expectations; glibc surfaces kernel-ish process layout metadata in user space.
- **Risks / caveats**:
  - `struct regs *u_ar0` is legacy/debugger-oriented and easy to misuse if assumed portable.
  - Layout is architecture-specific and not a stable cross-arch interface.
- **Study notes**:
  - Treat as legacy compatibility surface, not modern primary API.
  - Compare with ptrace register-set APIs (`PTRACE_GETREGSET`) for newer tooling paths.

