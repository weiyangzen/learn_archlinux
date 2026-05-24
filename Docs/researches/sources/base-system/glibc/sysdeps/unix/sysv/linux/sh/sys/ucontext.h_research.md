# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sys/ucontext.h

Source group: `group-003188-ca1284b28f39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sys/ucontext.h`

- **Purpose**
  - Defines SH (SuperH) user-space context types for signal/context APIs: `greg_t`, `gregset_t`, `fpregset_t`, `mcontext_t`, and `ucontext_t`.
  - Encodes register layout used when saving/restoring execution state.

- **Important symbols / configuration**
  - `__NGREG` = 16 general registers; exported as `NGREG` under `__USE_MISC`.
  - `gregset_t` is an array of 16 `int` registers.
  - `REG_R0`..`REG_R15` enum (only when `__USE_MISC`) gives index mapping into `gregset_t`.
  - `__NFPREG` = 16 FP registers; exported as `NFPREG` under `__USE_MISC`.
  - `mcontext_t` includes CPU state (`pc`, `pr`, `sr`, `gbr`, `mach`, `macl`), FP state (`fpregs`, `xfpregs`, `fpscr`, `fpul`), and `ownedfp`.
  - `__ctx(fld)` macro switches member naming (`fld` vs `__fld`) based on `__USE_MISC`, affecting ABI-visible field names in headers.
  - `ucontext_t` contains `uc_flags`, `uc_link`, `uc_stack`, `uc_mcontext`, `uc_sigmask`.

- **Dependencies**
  - `<features.h>` for feature-test macros (`__USE_MISC`).
  - `<bits/types/sigset_t.h>` and `<bits/types/stack_t.h>` for signal mask and stack types.

- **Integration role**
  - Core arch-specific header used by libc signal handling and context APIs (`getcontext`/`setcontext`-style structures, signal frame interop expectations).
  - Bridges generic POSIX-facing `ucontext_t` to SH register-level machine context.

- **Risks / caveats**
  - Register ordering and field layout are ABI-critical; any mismatch with kernel signal frame conventions can break unwinding/debugging/signal return.
  - `greg_t`/`freg_t` are `int`; width assumptions are architecture-specific and must stay consistent with SH ABI.
  - Conditional member naming via `__USE_MISC` can confuse consumers if feature-test macros differ across translation units.

- **Study notes**
  - Compare with SH kernel signal frame/`sigcontext` definitions to confirm one-to-one register semantics.
  - Verify how `oldmask` and `uc_sigmask` interact in runtime signal paths.
  - Check where `ownedfp` is interpreted (lazy FPU ownership semantics).

---

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sys/user.h`

- **Purpose**
  - Provides SH definitions for process/user register views used by tracing/core-dump tooling (`struct user`, ELF greg/fpreg sets).

- **Important symbols / configuration**
  - Includes `<asm/ptrace.h>`, then explicitly `#undef`s many `PTRACE_*` macros to reduce namespace pollution in user headers.
  - `elf_greg_t` is `unsigned long`.
  - `ELF_NGREG` computed from `sizeof(struct pt_regs)/sizeof(elf_greg_t)`; `elf_gregset_t` is sized from kernel `pt_regs`.
  - `struct user_fpu_struct` stores `fp_regs[16]`, `xfp_regs[16]`, `fpscr`, `fpul`; typedef’d as `elf_fpregset_t`.
  - `struct user` aggregates `pt_regs`, FPU state, memory segment sizes/addresses, signal info, pointers/metadata (`u_ar0`, `u_fpstate`, `magic`, `u_comm[32]`).

- **Dependencies**
  - `<asm/ptrace.h>` for `struct pt_regs` and ptrace-related kernel ABI definitions.
  - `<stddef.h>` for `size_t`.

- **Integration role**
  - Acts as libc-side mirror of kernel-exposed tracing/register structures for debuggers, core utilities, and low-level introspection paths.
  - `ELF_NGREG` ties user-space register set size directly to kernel `pt_regs` layout.

- **Risks / caveats**
  - Tight coupling to kernel headers means kernel ABI/layout changes can affect compatibility expectations.
  - Namespace cleanup via `#undef PTRACE_*` may surprise code expecting those macros after including this header.
  - `struct user` is legacy-sensitive; consumers may incorrectly assume portability across architectures.

- **Study notes**
  - Cross-check SH `pt_regs` layout in kernel headers when investigating debugger/register mismatches.
  - Review where `struct user` is still consumed versus modern `ptrace` regset APIs.
  - Validate expectations around `u_comm` length (fixed 32 bytes here) in tooling interfaces.

