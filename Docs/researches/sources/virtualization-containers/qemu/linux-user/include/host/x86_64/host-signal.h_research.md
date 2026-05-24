# Research: sources/virtualization-containers/qemu/linux-user/include/host/x86_64/host-signal.h

Source group: `group-036500-27f01ff75214`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/linux-user/include/host/x86_64/host-signal.h`

### Purpose
Architecture-specific helper layer for Linux-user signal handling on x86_64 hosts. It normalizes access to host `ucontext_t` so higher-level QEMU signal code can read/update execution state and classify faults.

### Important symbols / configuration
- `typedef ucontext_t host_sigcontext;`
  - Declares the host signal-context type used by generic code.
- `host_signal_pc(host_sigcontext *uc)`
  - Reads current host PC from `uc_mcontext.gregs[REG_RIP]`.
- `host_signal_set_pc(host_sigcontext *uc, uintptr_t pc)`
  - Writes host PC (`REG_RIP`) for signal-return control flow adjustments.
- `host_signal_mask(host_sigcontext *uc)`
  - Returns pointer to `uc->uc_sigmask` for mask manipulation/inspection.
- `host_signal_write(siginfo_t *info, host_sigcontext *uc)`
  - Detects whether trap corresponds to a write fault:
    - `REG_TRAPNO == 0xe` (x86 page fault),
    - and error-code bit `0x2` set (write access).

### Dependencies
- POSIX/Linux types: `ucontext_t`, `siginfo_t`.
- Integer/bool types: `uintptr_t`, `bool`.
- x86_64 register index macros: `REG_RIP`, `REG_TRAPNO`, `REG_ERR`.
- Linux/x86 signal frame layout (`uc_mcontext.gregs[]`) contract.

### Integration role
Used by linux-user host-signal abstraction to bridge generic fault/signal handling logic with x86_64-specific register and trap metadata. Enables common code to:
- fetch/set PC,
- access signal masks,
- distinguish write faults for memory/emulation fault handling paths.

### Risks / caveats
- Strong ABI coupling to Linux x86_64 `ucontext_t`/`gregs` layout and `REG_*` definitions.
- Hardcoded trap number `0xe` and x86 error-bit semantics; non-portable by design.
- `info` parameter is unused here; callers may assume broader validation than this function actually performs.
- Any libc/kernel header drift affecting `ucontext_t` fields could break this silently at compile/runtime.

### Study notes
- Compare with other arch `host-signal.h` variants to see portability boundary and expected helper contract.
- Trace callers of `host_signal_write` to understand how write-vs-read fault classification affects QEMU memory fault recovery/emulation behavior.


