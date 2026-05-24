# Research: sources/virtualization-containers/qemu/linux-user/include/host/riscv64/host-signal.h

Source group: `group-036497-33b866a7d3aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/linux-user/include/host/riscv64/host-signal.h`

### Purpose
Architecture-specific (`riscv64` host) signal-context helpers for QEMU linux-user mode. It standardizes how signal handlers read/update host PC and infer whether a faulting instruction is a write/store.

### Important Symbols / Configuration
- `typedef ucontext_t host_sigcontext;`
  - Declares the SA_SIGINFO third-arg context type for this host.
- `host_signal_pc(host_sigcontext *uc)`
  - Returns `uc->uc_mcontext.__gregs[REG_PC]`.
- `host_signal_set_pc(host_sigcontext *uc, uintptr_t pc)`
  - Writes PC back into `__gregs[REG_PC]`.
- `host_signal_mask(host_sigcontext *uc)`
  - Returns pointer to `uc->uc_sigmask`.
- `host_signal_write(siginfo_t *info, host_sigcontext *uc)`
  - Decodes instruction at fault PC to classify write-like memory ops:
  - 16-bit compressed stores via `(insn & 0xe003)` patterns (`c.sw`, `c.sd`, `c.fsd`, stack-pointer forms, etc.).
  - 32-bit major opcodes via `(insn & 0x7f)` for `store`, `store-fp`, `amo`.
  - AMO special case: reads next 16 bits and treats `LR` as non-write; others write/RMW.
- Header guard: `RISCV_HOST_SIGNAL_H`.

### Dependencies
- Host libc/kernel signal ABI types: `ucontext_t`, `siginfo_t`.
- Register naming/layout: `uc_mcontext.__gregs`, `REG_PC`.
- Scalar types/macros likely from surrounding QEMU headers: `uintptr_t`, `uint16_t`, `bool`.

### Integration Role
Used by linux-user signal handling paths to:
- Inspect and possibly adjust host PC after traps/signals.
- Distinguish read vs write fault behavior (important for page-fault handling and emulation-side memory access semantics).

### Risks / Edge Cases
- ABI fragility: direct use of `__gregs[REG_PC]` is libc/arch-layout specific.
- Instruction fetch from fault PC can be sensitive if PC mapping/access is problematic.
- `host_signal_write` uses only first 16 bits initially; correctness depends on RISC-V encoding assumptions for opcode discrimination.
- AMO detection relies on halfword read of upper bits; malformed/odd contexts could misclassify.
- `info` parameter is currently unused, so classification is purely instruction-based.

### Study Notes
- Cross-check with RISC-V compressed (`C`) and AMO encodings to validate masks/constants.
- Compare with other host-arch `host-signal.h` files to understand portability pattern.
- Verify where `host_signal_write` is consumed to see how misclassification impacts behavior.

