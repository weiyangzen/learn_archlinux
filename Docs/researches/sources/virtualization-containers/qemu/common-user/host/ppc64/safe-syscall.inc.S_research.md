# Research: sources/virtualization-containers/qemu/common-user/host/ppc64/safe-syscall.inc.S

Source group: `group-036105-a433c6b835ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/common-user/host/ppc64/safe-syscall.inc.S`

### Purpose
Implements the ppc64 host-specific assembly core for QEMU user-mode “safe syscall” execution: perform a syscall only when no pending signal is flagged, and make the syscall region rewind-safe for signal interruption handling.

### Important symbols and configuration
- `safe_syscall_base`: exported entry point, varargs-like ABI expected by QEMU safe-syscall wrapper.
- `safe_syscall_start` / `safe_syscall_end`: exported bounds of the critical region used by signal-rewind logic (`rewind_if_safe_syscall_function()` mentioned in comments).
- `_CALL_ELF == 2` split:
  - ELFv2: normal function entry with `.localentry`.
  - non-ELFv2 (ELFv1): function descriptor emitted in `.opd` and real code label `.L.safe_syscall_base`.
- Register/ABI shuffle:
  - Input: `r3=&signal_pending`, `r4=syscall_nr`, `r5..r10=args`.
  - Linux `sc` needs: `r0=syscall_nr`, `r3..r8=args`.
  - `r14` is saved/restored (`std/ld 14,16(1)`) and used to hold `signal_pending` pointer.
- `QEMU_ERESTARTSYS`: returned when syscall is skipped due to pending signal.
- `safe_syscall_set_errno_tail`: tail branch target for errno/result normalization path.

### Dependencies
- Depends on ppc64 Linux syscall ABI (`sc`, `bso-` for error indication path).
- Coupled to higher-level safe-syscall machinery via:
  - rewind contract on `[safe_syscall_start, safe_syscall_end]`
  - shared errno tail handler symbol `safe_syscall_set_errno_tail`
  - `QEMU_ERESTARTSYS` macro/constant definition from included build context.

### Integration role
This fragment is included by `common-user/safe-syscall.S` and supplies architecture-specific execution semantics while the common layer handles cross-arch policy (signal-aware restart/error plumbing). The exact instruction ordering ensures rewinding to `safe_syscall_start` is safe and idempotent.

### Risks / correctness sensitivities
- Critical invariant: `sc` must remain the final instruction in the rewindable sequence; reordering can break restart safety.
- Any ABI/register-save changes can corrupt caller state (notably non-volatile `r14` handling).
- ELFv1/ELFv2 entry differences are easy to regress if refactoring symbol sizes/labels.
- Branch condition usage (`bne-`, `bso-`) is architecture-specific and subtle; misinterpretation would invert error behavior.

### Study notes
- Track control flow as two main paths:
  - pending signal -> skip syscall -> return `QEMU_ERESTARTSYS` via errno tail.
  - no pending signal -> execute `sc` -> if syscall error (`SO`) branch to errno tail, else return directly.
- For deeper validation, cross-read:
  - common `safe-syscall.S` wrapper and `safe_syscall_set_errno_tail`
  - signal rewind helper referenced in comments
  - ppc64 ABI docs for function descriptors and condition-code error signaling.

