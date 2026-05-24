# Research: sources/virtualization-containers/qemu/linux-user/include/host/aarch64/host-signal.h

Source group: `group-036494-509968b0ff9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/linux-user/include/host/aarch64/host-signal.h`

**Purpose**
- AArch64 host-specific signal-context helpers for QEMU linux-user mode.
- Normalizes access to `ucontext_t`/`siginfo_t` details and determines whether a faulting memory access was a write.

**Important symbols / configuration**
- `typedef ucontext_t host_sigcontext`: host-agnostic alias used by linux-user signal code.
- Fallback compatibility block for old kernel headers:
  - `ESR_MAGIC` and `struct esr_context` defined if missing (pre-3.16 headers).
- Context walking helpers:
  - `first_ctx(host_sigcontext *uc)` gets first AArch64 extra context record from `uc_mcontext.__reserved`.
  - `next_ctx(struct _aarch64_ctx *hdr)` advances by variable record size.
- PC helpers:
  - `host_signal_pc`, `host_signal_set_pc`.
- Signal mask accessor:
  - `host_signal_mask` returns address of `uc_sigmask`.
- Core logic:
  - `host_signal_write(siginfo_t *info, host_sigcontext *uc)` determines write-vs-read fault.
  - Preferred path: parse `esr_context` and inspect ESR fields (`EC` and `WnR` bits via `extract32`).
  - Fallback path: decode instruction word at faulting PC against AArch64 store encodings.

**Dependencies**
- AArch64 Linux signal ABI types: `_aarch64_ctx`, `ucontext_t`, `siginfo_t`, `uc_mcontext`, `__reserved`.
- Bit extraction helper `extract32` (from QEMU utility headers).
- Assumes instruction fetch at `pc` is valid/aligned when fallback decode is used.

**Integration role**
- Used by linux-user signal/emulation fault handling to classify memory faults and drive correct emulation behavior (especially for write-protection/COW-style handling).
- Provides a host-arch shim so higher-level linux-user code can stay architecture-neutral.

**Risks / edge cases**
- Fallback instruction parsing is heuristic and only intended for very old kernels; risk of misclassification for unsupported encodings.
- Direct dereference of `host_signal_pc(uc)` may fault or be unsafe if PC is invalid in rare signal states.
- Relies on correctness of kernel-provided context chain (`hdr->size`, termination via `magic == 0`); malformed data could cause bad traversal.

**Study notes**
- Verify ESR interpretation: `EC` check `extract32(esr, 27, 5) == 0x12` corresponds to data abort class used here.
- Compare this file with other host arch `host-signal.h` variants to understand common abstraction contract.
- If debugging write/read mis-detection, instrument both ESR path and fallback decode path to see which one executes on target kernels.

