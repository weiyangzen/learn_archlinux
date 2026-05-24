# Research: sources/virtualization-containers/qemu/linux-user/include/host/sparc64/host-signal.h

Source group: `group-036499-a877187b4daa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/linux-user/include/host/sparc64/host-signal.h`

**Purpose**
- SPARC64 host-specific signal-context helpers for QEMU linux-user mode.
- Provides architecture-aware accessors for program counter and signal mask, plus instruction classification for faulting writes.

**Important symbols / configuration**
- `typedef struct sigcontext host_sigcontext;`
  - Declares that SA_SIGINFO handler’s third argument is `struct sigcontext` on this host.
- `host_signal_pc(host_sigcontext *sc)`
  - Returns current trap PC via `sc->sigc_regs.tpc`.
- `host_signal_set_pc(host_sigcontext *sc, uintptr_t pc)`
  - Sets `tpc = pc` and `tnpc = pc + 4` (SPARC next-PC semantics).
- `host_signal_mask(host_sigcontext *sc)`
  - Returns pointer to `sc->sigc_mask`.
- `host_signal_write(siginfo_t *info, host_sigcontext *uc)`
  - Reads 32-bit instruction at fault PC and checks opcode fields to identify store-like instructions.
  - Returns `true` for enumerated SPARC store/cas opcodes (e.g., `st*`, `stf*`, `casa`, `casxa`), else `false`.
  - `info` is unused in this implementation.

**Dependencies**
- Relies on host kernel ABI layout of `struct sigcontext` (fields `sigc_regs.tpc`, `sigc_regs.tnpc`, `sigc_mask`).
- Uses standard types/macros (`uintptr_t`, `uint32_t`, `bool`, `siginfo_t`) expected from surrounding QEMU/Linux headers.
- Assumes instruction fetch from `host_signal_pc(uc)` is valid and readable in signal context.

**Integration role**
- Part of per-host signal abstraction used by linux-user signal/fault handling paths.
- Supports emulation logic that needs to:
  - inspect/advance PC after signal handling,
  - adjust blocked signal set,
  - determine whether a fault came from a write instruction (important for page protection / fault classification).

**Risks / edge cases**
- Direct dereference of faulting PC (`*(uint32_t *)...`) can be fragile if memory is unmapped/corrupt.
- Hardcoded opcode table must stay correct with SPARC ISA expectations; omissions misclassify access type.
- `pc + 4` assumes standard 4-byte instruction step; appropriate for SPARC fixed-width instructions, but tightly architecture-coupled.
- Unused `info` parameter may indicate intentionally uniform interface, but can hide potentially useful fault metadata.

**Study notes**
- Compare with other host `host-signal.h` variants to understand cross-architecture contract.
- Trace callers of `host_signal_write` in linux-user fault handling to see how write-detection affects emulation behavior.
- Verify how QEMU ensures safe instruction fetch in signal handlers on SPARC64.

