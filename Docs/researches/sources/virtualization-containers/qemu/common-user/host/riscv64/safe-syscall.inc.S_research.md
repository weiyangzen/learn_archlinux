# Research: sources/virtualization-containers/qemu/common-user/host/riscv64/safe-syscall.inc.S

Source group: `group-036106-4a78d89df24c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/qemu/common-user/host/riscv64/safe-syscall.inc.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/common-user/host/riscv64/safe-syscall.inc.S)

- **Purpose**
  - RISC-V64 host assembly fragment for QEMU user-mode “safe syscall” path.
  - Protects syscall execution against races with signal delivery by coordinating with PC-rewind logic (`rewind_if_safe_syscall_function()`).

- **Important symbols and flow**
  - `safe_syscall_base`: entry point with C-varargs-like ABI:
    - `a0` = `int *signal_pending`
    - `a1` = syscall number
    - `a2..a7` = up to 6 syscall args
  - Argument shuffle converts C-call ABI into Linux RISC-V syscall ABI:
    - syscall nr moved to `a7`
    - args moved into `a0..a5`
  - `safe_syscall_start` → `safe_syscall_end`: critical rewind-safe window.
    - `lw t1, 0(t0)` checks `*signal_pending`
    - if nonzero: skip syscall, return `QEMU_ERESTARTSYS` via errno tail path
    - else execute `scall` (syscall instruction)
  - Post-syscall errno detection:
    - compares return value against `-4096` boundary to detect Linux-style `-errno` returns (`-1..-4095`)
    - on error: negate to positive errno and tail-call `safe_syscall_set_errno_tail`
    - on success: `ret`

- **Dependencies**
  - External helper symbol: `safe_syscall_set_errno_tail` (shared safe-syscall framework).
  - Constant/macro: `QEMU_ERESTARTSYS`.
  - Runtime contract with `rewind_if_safe_syscall_function()` that may reset interrupted PC to `safe_syscall_start`.

- **Integration role**
  - Host-arch-specific include consumed by common user-mode safe-syscall scaffolding.
  - Ensures syscall region is idempotent under signal interruption and restart handling.

- **Risks / edge cases**
  - Rewind contract is fragile: instruction ordering in `safe_syscall_start..end` must remain compatible; syscall must stay final in that sequence.
  - Uses `lw` for `signal_pending` (32-bit load); correct only if flag type/layout remains `int`.
  - Relies on Linux errno return convention and exact threshold logic; non-Linux host ABI changes would break behavior.
  - `scall` mnemonic compatibility depends on assembler support/aliasing.

- **Study notes**
  - This file is a minimal ABI bridge plus restart-safe syscall gate.
  - Key correctness points are not algorithmic complexity but strict ABI/register discipline and signal-rewind invariants.

