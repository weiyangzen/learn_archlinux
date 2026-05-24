# Research: sources/virtualization-containers/qemu/common-user/host/s390x/safe-syscall.inc.S

Source group: `group-036107-90896d069bf8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/common-user/host/s390x/safe-syscall.inc.S`

- **Purpose**
  - s390x host-specific assembly fragment for QEMU user-mode “safe syscall” execution under asynchronous signals.
  - Provides a syscall entry sequence that can be safely rewound if interrupted in a specific PC window.

- **Key symbols and control points**
  - `safe_syscall_base`: main entry, C-varargs ABI to kernel syscall ABI adapter.
  - `safe_syscall_start` / `safe_syscall_end`: protected PC interval used by signal-rewind logic.
  - External tail target: `safe_syscall_set_errno_tail` (errno-setting/return handling).
  - Error/restart constants/logic:
  - Linux-style error detection via compare against `-4095`.
  - On “did not execute syscall” path, returns `QEMU_ERESTARTSYS`.

- **Important mechanics**
  - Saves/restores call-saved registers and frame chain (`stmg/lmg`, back-chain handling).
  - Re-maps arguments:
  - Input C ABI: `r2=&signal_pending`, `r3=sysno`, `r4+...=args`.
  - Syscall ABI: `r1=sysno`, `r2..r7=args`.
  - Before `svc 0`, checks `*signal_pending`; if non-zero, skips syscall and returns restart errno.
  - `svc 0` is intentionally the last instruction in rewind-sensitive sequence.

- **Dependencies**
  - Included by `common-user/safe-syscall.S` (not standalone).
  - Coupled with `rewind_if_safe_syscall_function()` logic that rewinds interrupted PC into `safe_syscall_start`.
  - Depends on s390x Linux syscall ABI and register conventions.
  - Depends on shared errno-tail routine (`safe_syscall_set_errno_tail`) and `QEMU_ERESTARTSYS` definition.

- **Integration role**
  - Bridges QEMU’s signal-aware syscall wrapper with host kernel syscalls on s390x.
  - Ensures either:
  - syscall executes and returns with proper errno normalization, or
  - syscall is skipped cleanly when signal is pending/interleaving requires restart semantics.

- **Risks / fragile points**
  - Rewind-window correctness is critical; modifying instruction order around `safe_syscall_start/end` can break restart safety.
  - Stack/frame offsets (e.g., `320(%r15)` for extra args) are ABI- and prologue-size-sensitive.
  - Errno range logic assumes Linux negative errno convention; portability outside expected environment is limited.
  - Tight coupling to unwinder metadata (`.cfi_*`) means prologue/epilogue edits must preserve unwind correctness.

- **Study notes**
  - Read alongside generic `safe-syscall.S` and signal rewind helper for full control flow.
  - Verify restart behavior by tracing both paths:
  - `signal_pending == 0` => `svc` path => error normalization.
  - `signal_pending != 0` => immediate `QEMU_ERESTARTSYS` path.
  - Treat labels `safe_syscall_start/end` as API contracts with signal machinery, not local-only markers.

