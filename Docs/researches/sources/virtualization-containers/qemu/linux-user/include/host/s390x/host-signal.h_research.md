# Research: sources/virtualization-containers/qemu/linux-user/include/host/s390x/host-signal.h

Source group: `group-036498-c1e14b8cff08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/linux-user/include/host/s390x/host-signal.h`

### Purpose
Architecture-specific Linux-user signal helpers for **s390x host** in QEMU.  
It defines how generic signal-handling code reads/writes execution context (PC, signal mask) and heuristically determines whether a faulting access was a write.

### Important symbols / configuration
- Include guard: `S390_HOST_SIGNAL_H`
- `typedef ucontext_t host_sigcontext`
  - Declares the 3rd SA_SIGINFO argument type used by this host backend.
- `host_signal_pc(host_sigcontext *uc)`
  - Returns `uc->uc_mcontext.psw.addr` (s390 PSW instruction address).
- `host_signal_set_pc(host_sigcontext *uc, uintptr_t pc)`
  - Updates `uc->uc_mcontext.psw.addr`.
- `host_signal_mask(host_sigcontext *uc)`
  - Returns pointer to `uc->uc_sigmask`.
- `host_signal_write(siginfo_t *info, host_sigcontext *uc)`
  - Infers write-vs-read by decoding opcode bytes at faulting PC.
  - Covers selected store / RMW / vector / atomic instruction encodings (`ST`, `CS`, `CDS`, `RIL`, `RXY`, `RSY`, etc.).
  - Returns `true` for known write-ish instructions, else `false`.

### Dependencies
- Relies on Linux signal/ucontext ABI layout for s390x:
  - `ucontext_t`, `siginfo_t`, `uc_mcontext.psw.addr`, `uc_sigmask`.
- Uses fixed-width/boolean types (`uintptr_t`, `uint16_t`, `bool`) from surrounding includes in the compilation unit.

### Integration role
This header is a host-arch plug-in for QEMU linux-user signal handling.  
Higher-level signal/emulation code can stay generic and call these helpers to:
- inspect/adjust guest execution point after host signal delivery,
- access signal masks uniformly,
- decide whether a protection fault likely came from a store (important for self-modifying-code tracking and page protection logic).

### Risks / limitations
- The write-detection logic is explicitly incomplete (`"not even close to complete"` in comments).
- Linux s390 RT signal path does not expose hardware write metadata used by non-RT handler, so instruction parsing is a fallback heuristic.
- RMW operations are treated as writes by policy (good for SMC tracking, not semantically exact for all analyses).
- Decoding reads instruction bytes from faulting PC directly; classification can be wrong for unhandled encodings.

### Study notes
- The key architectural detail is `psw.addr` as the canonical PC source/sink.
- The most valuable follow-up is comparing this heuristic against s390 opcode coverage and any page-flag-based alternatives mentioned in comments.
- This file is small but critical: mistakes here affect signal recovery correctness and write-fault classification behavior globally on s390x hosts.

