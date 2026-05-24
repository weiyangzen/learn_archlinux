# Research: sources/virtualization-containers/qemu/linux-user/include/host/ppc64/host-signal.h

Source group: `group-036496-032cb9065ec6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/linux-user/include/host/ppc64/host-signal.h`

### Purpose
Architecture-specific signal-context helpers for **ppc64 host** in Linux-user mode.  
It abstracts how QEMU reads/writes faulting CPU state (PC, signal mask, fault type) from `ucontext_t`.

### Important symbols / configuration
- `typedef ucontext_t host_sigcontext;`
  - Standardizes the SA_SIGINFO third argument type for host-side handlers.
- `host_signal_pc(uc)` / `host_signal_set_pc(uc, pc)`
  - Read/write PC via `uc->uc_mcontext.gp_regs[PT_NIP]` (PowerPC next instruction pointer slot).
- `host_signal_mask(uc)`
  - Returns pointer to `uc->uc_sigmask` for signal-mask handling.
- `host_signal_write(info, uc)`
  - Determines whether fault was a write/store access:
    - Requires `PT_DSISR` bit `0x02000000` set (store-indicating bit on PPC DSISR).
    - Excludes trap code `0x400` (`PT_TRAP != 0x400`).

### Dependencies
- `<asm/ptrace.h>` for `PT_*` register index constants (`PT_NIP`, `PT_TRAP`, `PT_DSISR`).
- Relies on Linux PowerPC `ucontext_t`/`mcontext` layout and signal ABI.

### Integration role
Part of host-arch signal abstraction used by Linux-user fault/signal paths.  
Other generic signal code can call these helpers without hardcoding ppc64 `ucontext` internals.

### Risks / caveats
- Hardcoded trap value `0x400` and DSISR mask are ABI/arch-semantic sensitive; kernel or ABI mismatches could misclassify accesses.
- Direct indexing into `gp_regs` assumes expected register ordering from host headers.
- `host_signal_write` ignores `siginfo_t *info` currently; behavior depends entirely on mcontext fields.

### Study notes
- Verify meaning of `PT_TRAP == 0x400` in target kernel headers/docs when debugging fault classification.
- Cross-check DSISR store bit naming in kernel sources (`DSISR_ISSTORE`-style definitions) for readability/safety if refactoring.
- Compare with other `host/*/host-signal.h` implementations to understand common contract expected by linux-user core.

