# Research: sources/virtualization-containers/qemu/common-user/host/aarch64/safe-syscall.inc.S

Source group: `group-036103-98b954147988`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/common-user/host/aarch64/safe-syscall.inc.S`

### Purpose
Host-specific AArch64 assembly fragment used by QEMU user-mode “safe syscall” machinery. It provides the syscall execution window that can be safely rewound if interrupted by a signal, so signal delivery and syscall restart/error behavior stay deterministic.

### Important symbols and configuration
- `safe_syscall_base`: callable entry point (C varargs-style ABI from caller).
- `safe_syscall_start` / `safe_syscall_end`: labels delimiting the rewindable critical region.
- Register reshuffle:
  - Input ABI: `x0=&signal_pending`, `x1=syscall_nr`, `x2..x7` + stack = syscall args.
  - Linux syscall ABI on AArch64: `x8=syscall_nr`, `x0..x6=args`.
- Signal gate:
  - `ldr w10, [x9]` + `cbnz`: if signal pending, skip syscall and synthesize restart-style error.
- OS-specific errno handling:
  - `__linux__`: negative return values (`-errno`) detected via `cmp x0, #-4096` / `b.hi`.
  - `__FreeBSD__`: checks carry flag (`b.cs`) for errno path.
  - `#error "unsupported os"` for others.
- Error tail branches to external `safe_syscall_set_errno_tail`.
- Uses `QEMU_ERESTARTSYS` when syscall is intentionally not executed.

### Dependencies
- Paired logic in higher-level signal rewind code (`rewind_if_safe_syscall_function()` mentioned in comments).
- External symbol/label: `safe_syscall_set_errno_tail`.
- Macro/constant: `QEMU_ERESTARTSYS`.
- Build-time OS defines: `__linux__`, `__FreeBSD__`.

### Integration role
This file is included by `common-user/safe-syscall.S` and supplies the host-arch implementation for the safe syscall fast path. It is the boundary where C-side varargs invocation, host syscall ABI, and signal-rewind policy are unified.

### Risks / fragile points
- Rewind safety depends on strict instruction ordering; `svc` must remain the last instruction in the protected sequence.
- ABI assumptions are hard-coded (register usage + one stack-loaded arg at `[sp]`); calling-convention drift would break behavior.
- OS errno semantics are branch-sensitive; wrong condition handling would misreport success/failure.
- Reliance on external tail handler means control-flow correctness spans multiple assembly units.

### Study notes
- Verify how `safe_syscall_set_errno_tail` sets thread-local `errno` and return value contract to caller.
- Cross-check with the rewind implementation to confirm exact PC range checks (`start <= PC < end` style).
- Compare with other host-arch `safe-syscall.inc.S` files to understand portability constraints and shared invariants.

