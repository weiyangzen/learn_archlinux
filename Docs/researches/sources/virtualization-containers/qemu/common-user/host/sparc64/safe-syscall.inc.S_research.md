# Research: sources/virtualization-containers/qemu/common-user/host/sparc64/safe-syscall.inc.S

Source group: `group-036108-c2d3c19eab6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/common-user/host/sparc64/safe-syscall.inc.S`

### Purpose
SPARC64 host-specific assembly for QEMU linux-user “safe syscall” path. It wraps a syscall so signal delivery races can be handled by rewinding PC and retry logic in higher-level signal machinery (`rewind_if_safe_syscall_function()`).

### Important symbols / configuration
- `safe_syscall_base`: entrypoint using C varargs-style call ABI.
- `safe_syscall_start` / `safe_syscall_end`: labeled critical range used for PC-rewind detection.
- `STACK_BIAS = 2047`, `WINDOW_SIZE = 16*8`, `PARAM(N)`: SPARC64 stack/register-window argument addressing for arg6/arg7 loads.
- Scratch globals declared: `%g2`, `%g3`.
- Syscall trap: `ta 0x6d` (SPARC Linux syscall trap).
- `QEMU_ERESTARTSYS`: returned when `signal_pending` is already set before trap.

### Dependencies
- External logic: `rewind_if_safe_syscall_function()` must recognize `[safe_syscall_start, safe_syscall_end)` and rewind safely.
- External tail helper: `safe_syscall_set_errno_tail` for errno mapping / return normalization.
- ABI assumptions: SPARC64 calling convention, stack bias, `%g1` as syscall number, `%o0-%o5` args, carry (`bcs`) for error path.

### Integration role
This file is included by common `safe-syscall.S` and provides host backend behavior for SPARC64. It bridges:
1. QEMU internal safe-syscall C-facing interface (`int *signal_pending`, syscall no, args),
2. real SPARC syscall ABI,
3. QEMU’s uniform errno/restart handling tail path.

### Risks / fragile points
- The instruction sequence between `safe_syscall_start` and `safe_syscall_end` is contract-sensitive; syscall must remain final in that rewind-safe block.
- ABI-sensitive arg shuffling and stack offsets are easy to break if calling convention assumptions change.
- Reliance on condition codes (`bcs %xcc`) and trap number correctness is architecture-kernel specific.
- Uses global scratch regs (`%g2/%g3`); unexpected clobber assumptions elsewhere would be problematic.

### Study notes
- Key pattern: pre-check `*signal_pending`; skip syscall and synthesize restart error if set.
- On successful trap: return directly via `retl`.
- On syscall error or skipped syscall: funnel into `safe_syscall_set_errno_tail`, preserving `%o7` around `call`.
- Good cross-reference targets: `common-user/safe-syscall.S`, signal rewind helper, and other arch `safe-syscall.inc.S` variants for design invariants.

