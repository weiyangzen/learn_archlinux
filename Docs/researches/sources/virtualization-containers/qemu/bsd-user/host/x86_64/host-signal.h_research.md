# Research: sources/virtualization-containers/qemu/bsd-user/host/x86_64/host-signal.h

Source group: `group-036095-0e78ea115669`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/bsd-user/host/x86_64/host-signal.h`

### Purpose
Architecture-specific (FreeBSD/amd64 host) signal helpers for QEMU `bsd-user` mode.  
It extracts and updates guest execution PC from host `ucontext_t`, and classifies whether a faulting signal came from a write page fault.

### Important Symbols / Configuration
- `host_signal_pc(ucontext_t *uc) -> uintptr_t`  
  Returns instruction pointer from `uc->uc_mcontext.mc_rip`.
- `host_signal_set_pc(ucontext_t *uc, uintptr_t pc)`  
  Writes instruction pointer to `mc_rip`.
- `host_signal_write(siginfo_t *info, ucontext_t *uc) -> bool`  
  Returns true when:
  - trap is page fault: `mc_trapno == T_PAGEFLT`
  - page-fault error indicates write: `mc_err & PGEX_W`
- Header guard: `X86_64_HOST_SIGNAL_H`.
- Comment notes ABI/layout assumption: `mc_err == tr_err` via trapframe/mcontext type punning on FreeBSD/amd64.

### Dependencies
- System/arch headers:
  - `<sys/param.h>`
  - `<sys/ucontext.h>`
  - `<machine/trap.h>` (`T_PAGEFLT`)
  - `<vm/pmap.h>`, `<machine/pmap.h>` (`PGEX_W`)
- Uses `ucontext_t`, `siginfo_t`, `uintptr_t`, `bool`.

### Integration Role
This file is part of host-arch signal abstraction used by QEMU’s BSD user-mode signal handling path.  
It provides x86_64-specific primitives needed by generic signal/exception emulation logic (PC recovery/adjustment and fault access-type decoding).

### Risks / Fragility
- Strongly tied to FreeBSD amd64 `mcontext` field names/layout (`mc_rip`, `mc_trapno`, `mc_err`).
- Depends on kernel/user ABI conventions noted in comment; changes in trapframe/mcontext mapping could break fault classification.
- `siginfo_t *info` is currently unused in `host_signal_write`, so future assumptions about needing `siginfo` details are not represented here.

### Study Notes
- Compare with sibling host-arch `host-signal.h` files to see portability pattern.
- If debugging misclassified faults, inspect FreeBSD `sys/amd64/amd64/trap.c` and definitions of `T_PAGEFLT` / `PGEX_W`.
- Useful checkpoint: this header only handles minimal signal metadata extraction; broader signal-to-guest translation occurs elsewhere in `bsd-user`.

