# Research: sources/virtualization-containers/qemu/bsd-user/host/arm/host-signal.h

Source group: `group-036093-728f75b7241b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/bsd-user/host/arm/host-signal.h`

### Purpose
Architecture-specific helpers for BSD-user signal handling on ARM hosts. It provides a tiny abstraction for reading/updating the faulting PC from `ucontext_t` and determining whether a fault came from a write access.

### Important symbols / configuration
- `host_signal_pc(ucontext_t *uc) -> uintptr_t`
  - Returns PC from `uc->uc_mcontext.__gregs[_REG_PC]`.
- `host_signal_set_pc(ucontext_t *uc, uintptr_t pc)`
  - Writes PC back into the same register slot.
- `host_signal_write(siginfo_t *info, ucontext_t *uc) -> bool`
  - Uses `info->si_trapno` as ARM FSR value and returns bit 11 (`WnR`) via `extract32(fsr, 11, 1)`.
  - `uc` is unused in this helper (signature likely normalized with other hosts).
- Include guard: `ARM_HOST_SIGNAL_H`.

### Dependencies
- System ABI headers/types:
  - `<sys/ucontext.h>` (`ucontext_t`, machine context layout, `_REG_PC`).
  - `siginfo_t` (likely from broader include chain).
- QEMU utility macro/function:
  - `extract32(...)`.
- Implicit platform contract:
  - FreeBSD ARM signal metadata exposes FSR bits through `si_trapno`.

### Integration role
Part of QEMU BSD-user host/arch signal backend. These helpers are likely called by common signal/exception handling code to:
- inspect/redirect guest execution around faults (PC get/set),
- classify memory faults as read vs write for emulation logic.

### Risks / caveats
- Strongly tied to FreeBSD ARM `ucontext_t` internals (`__gregs`, `_REG_PC`) and `si_trapno` semantics.
- If kernel/userspace ABI changes, fault classification or PC access can silently break.
- Unused `uc` in `host_signal_write` may hide future assumptions unless validated.
- Correctness depends on bit interpretation of FSR bit 11; wrong decoding would mis-handle memory fault type.

### Study notes
- Verify where `host_signal_write` is consumed to see impact of read/write classification.
- Cross-check sibling `host-signal.h` files for other architectures to understand expected contract uniformity.
- Confirm include chain for `extract32` and `siginfo_t` to avoid hidden coupling.

