# Research: sources/virtualization-containers/qemu/linux-user/include/host/loongarch64/host-signal.h

Source group: `group-036495-ac3b3a9c1c76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/linux-user/include/host/loongarch64/host-signal.h`

### Purpose
LoongArch64 host-specific signal helper header for QEMU linux-user mode. It normalizes access to signal context (`PC`, signal mask) and provides `host_signal_write()` to infer whether the faulting instruction was a memory write/store.

### Important symbols / configuration
- `typedef ucontext_t host_sigcontext;`
  - Declares the host signal context type expected by SA_SIGINFO handlers.
- `host_signal_pc(host_sigcontext *uc)` / `host_signal_set_pc(...)`
  - Read/write `uc->uc_mcontext.__pc`.
- `host_signal_mask(host_sigcontext *uc)`
  - Returns pointer to `uc->uc_sigmask`.
- `host_signal_write(siginfo_t *info, host_sigcontext *uc)`
  - Decodes 32-bit instruction at faulting PC and returns `true` for recognized store/atomic-store classes.
  - Uses opcode-field switches for LoongArch instruction families (`ll/sc`, `st*`, `fst*`, indexed store, bounds-checking store, AMO range, etc.).
  - `info` is currently unused in this implementation.

### Dependencies
- Host ABI/types: `ucontext_t`, `siginfo_t`, `uintptr_t`, `bool`.
- Linux/glibc-style `ucontext_t` layout with `uc_mcontext.__pc` and `uc_sigmask`.
- Compiler support for GNU case-range syntax:
  - `case 0b00011000000 ... 0b00011100011:`.

### Integration role
This plugs into QEMU’s host-arch signal abstraction for linux-user emulation. Higher-level signal/fault code can ask:
- where execution was (`PC`),
- how to adjust it,
- whether a memory fault came from a write path.
That write classification is typically needed for page protection/COW and fault handling decisions.

### Risks / edge cases
- ABI fragility: direct use of `__pc` is libc/ABI-structure dependent.
- Decoder coverage risk: unhandled/new store opcodes can yield false `false` (misclassified as non-write).
- Assumes instruction fetch at `PC` is valid/readable in handler context.
- `info` unused: if kernel `siginfo` has authoritative write/read fault metadata, this path ignores it.

### Study notes
- The logic is intentionally lightweight: partial instruction decode only to classify write semantics.
- LoongArch fixed-width 32-bit instruction assumption is embedded (`uint32_t insn = pinsn[0]`).
- The function is architecture policy, not generic signal mechanics; compare with other `host/*/host-signal.h` to spot behavioral differences across hosts.

