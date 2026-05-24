# Research: sources/virtualization-containers/qemu/common-user/host/x86_64/safe-syscall.inc.S

Source group: `group-036109-572efc8d73da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/common-user/host/x86_64/safe-syscall.inc.S`

**Purpose**
Implements the x86_64 host-specific core of QEMU user-mode “safe syscall” execution: it performs a syscall only when no signal is pending, and is structured so signal handlers can safely rewind the interrupted PC to retry from a known point.

**Important symbols and configuration**
- `safe_syscall_base`: exported function entry for varargs-style syscall wrapper.
- `safe_syscall_start` / `safe_syscall_end`: exported labels that define the rewind-safe critical region.
- `QEMU_ERESTARTSYS`: synthetic restart/error code used when syscall is skipped due to pending signal.
- `safe_syscall_set_errno_tail`: external tail path that sets `errno` and returns `-1` semantics.
- OS conditionals:
  - `__linux__`: kernel negative errno-in-`rax` handling (`-4095` threshold, then `neg %eax`).
  - `__FreeBSD__`: carry-flag-based errno indication (`jc`).
  - otherwise hard compile error (`#error "unsupported os"`).

**Dependencies**
- Requires x86_64 SysV ABI register/stack conventions and Linux/FreeBSD syscall ABI specifics.
- Depends on external C/asm logic that rewinds PC when interrupt occurs in `[safe_syscall_start, safe_syscall_end]` (comment references `rewind_if_safe_syscall_function()`).
- Depends on assembly/CFI unwinding metadata consumers (debugger/unwinder correctness).
- Linked with code that defines `safe_syscall_set_errno_tail` and `QEMU_ERESTARTSYS`.

**Integration role**
This file is an include fragment consumed by `common-user/safe-syscall.S` to provide host-arch behavior. It bridges C-call ABI to raw `syscall` ABI, gates execution on `signal_pending`, and normalizes error paths into shared errno-setting tail logic used by higher-level QEMU user emulation syscall wrappers.

**Risks and edge cases**
- Rewind safety is fragile: only works if `syscall` remains the final instruction in the marked sequence and register setup remains idempotent under re-entry.
- ABI drift risk if calling convention assumptions or stack argument offsets (`16(%rsp)`, `24(%rsp)`) are changed upstream.
- OS-specific errno rules are hardcoded; extending to other OSes requires precise semantic handling.
- Subtle correctness depends on signal race timing and external rewind logic, making regressions hard to detect without targeted tests.

**Study notes**
- Pay attention to register shuffle: C varargs input (`rdi,rsi,rdx,rcx,r8,r9,+stack`) to syscall input (`rax,rdi,rsi,rdx,r10,r8,r9`).
- Verify why frame setup uses `%rbp` as saved `signal_pending` pointer and how CFI directives preserve unwindability.
- Cross-read with `common-user/safe-syscall.S` and rewind handler implementation to understand full restart contract.


