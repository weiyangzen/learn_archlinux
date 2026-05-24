# Research: sources/virtualization-containers/qemu/common-user/host/loongarch64/safe-syscall.inc.S

Source group: `group-036104-5c75fff5ddc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/common-user/host/loongarch64/safe-syscall.inc.S`

### Purpose
Host-specific LoongArch64 assembly fragment for QEMU linux-user “safe syscall” path.  
It wraps a syscall so asynchronous signal delivery can safely interrupt and retry/abort without executing a syscall after a pending-signal decision race.

### Important symbols and control points
- `safe_syscall_base`:
  - Entry with C varargs-like ABI:
    - `a0`: `int *signal_pending`
    - `a1`: syscall number
    - `a2..a7`: syscall args
  - Re-shuffles registers to LoongArch syscall ABI (`a7` syscall nr, `a0..a5` args).
- `safe_syscall_start` / `safe_syscall_end`:
  - Delimit the rewind-safe instruction window.
  - Sequence checks `*signal_pending`; if nonzero, skips syscall.
  - `syscall 0` is intentionally final in rewind window.
- Error handling:
  - Compares return in `a0` against Linux-style errno range threshold (`-4096` logic).
  - On error: negates errno code and branches to `safe_syscall_set_errno_tail`.
  - On skipped syscall: returns `QEMU_ERESTARTSYS` via same tail path.
- Exported globals: `safe_syscall_base`, `safe_syscall_start`, `safe_syscall_end` (consumed elsewhere for PC-range checks).

### Key configuration / ABI assumptions
- Assumes LoongArch syscall clobbers `t0`; preserves `signal_pending` pointer in `a6` (caller-clobbered but syscall-stable for this flow).
- Depends on Linux errno encoding convention (negative return values in specific range).
- Uses assembler constant `QEMU_ERESTARTSYS` and external label `safe_syscall_set_errno_tail`.

### Dependencies
- Tight coupling with:
  - Generic wrapper logic in `common-user/safe-syscall.S` (include site).
  - Signal rewind helper `rewind_if_safe_syscall_function()` (mentioned in comments; uses start/end labels).
  - Shared errno-tail routine `safe_syscall_set_errno_tail`.
- Relies on LoongArch instruction semantics: `ld.w`, `bnez`, `syscall`, unsigned compare branch (`bgtu`), etc.

### Integration role in QEMU
Part of QEMU user-mode emulation host glue that ensures host syscalls are made safely under signal-heavy execution.  
It enforces a restartable critical region so signal delivery does not produce inconsistent guest-visible host syscall behavior.

### Risks / fragility points
- Rewind window correctness is brittle: any instruction added/moved between `safe_syscall_start` and `syscall` can break restart safety.
- ABI/clobber assumptions (`a6` survival, syscall clobbers) are architecture-contract sensitive.
- Errno-range check depends on kernel/userspace calling convention stability.
- 32-bit load of `signal_pending` (`ld.w`) assumes flag layout/atomicity expectations are valid.

### Study notes
- Verify exact contract in `rewind_if_safe_syscall_function()` to confirm why syscall must be terminal in region.
- Compare with other host arch `safe-syscall.inc.S` variants to spot invariant patterns vs LoongArch-specific choices.
- Trace `safe_syscall_set_errno_tail` to confirm final C ABI return/errno side effects.
- Confirm `QEMU_ERESTARTSYS` mapping and how callers distinguish restart vs real syscall error.

