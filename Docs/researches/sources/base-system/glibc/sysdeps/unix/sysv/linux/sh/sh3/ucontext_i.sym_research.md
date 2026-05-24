# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh3/ucontext_i.sym

Source group: `group-003186-be0bbe069b78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh3/getcontext.S`
- **Purpose**: Implements `__getcontext(ucontext_t *uc)` for SH3 Linux: snapshots current CPU context into `uc` and records current signal mask.
- **Important symbols/configuration**:
  - Entry/exit macros: `ENTRY`, `PSEUDO_END`, `weak_alias(__getcontext, getcontext)`.
  - Layout offsets/macros from `ucontext_i.h`: `oR*`, `oPC`, `oPR`, `oSR`, `oGBR`, `oMACH`, `oMACL`, `oSIGMASK`.
  - Syscall path: `trapa #0x13` with `SYS_ify(sigprocmask)`, `SIG_BLOCK`, args `(SIG_BLOCK, NULL, &uc->uc_sigmask)`.
- **Dependencies**: `sysdep.h` (syscall/error macros), generated `ucontext_i.h` (offset constants), Linux SH syscall ABI.
- **Integration role**: Base primitive for user-space context capture used by ucontext APIs and coroutine-like control transfer.
- **Risks/edge points**:
  - Manual save order must match `ucontext_t` SH register layout exactly.
  - Error detection is Linux-specific (`-1..-4095`) via bit-shift/not/test sequence; portability outside this ABI is not intended.
  - Only state explicitly saved here is GPR/control fields in this file; no extra architectural extensions are handled in this snippet.
- **Study notes**:
  - `movt r1` captures T flag and stores into saved `sr` slot pattern.
  - `pr` is saved twice: once as `PR`, once as restart `PC` (return point semantics).

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh3/setcontext.S`
- **Purpose**: Implements `__setcontext(const ucontext_t *uc)` for SH3 Linux: installs saved signal mask and restores machine context, then jumps to saved PC.
- **Important symbols/configuration**:
  - Uses `r8` as persistent base pointer to `uc`.
  - Syscall: `sigprocmask(SIG_SETMASK, &uc->uc_sigmask, NULL)` before register restore.
  - Restore flow: loads saved `PC` to `r2`, `PR`, T-bit (`shlr r1`), skips `GBR`, restores `MACH/MACL`, GPRs, then jumps.
  - Alias/export: `weak_alias(__setcontext, setcontext)`.
- **Dependencies**: same as above (`sysdep.h`, `ucontext_i.h`, SH3 calling convention and trap ABI).
- **Integration role**: Counterpart to `getcontext`; resumes execution from a previously captured/modified `ucontext_t`.
- **Risks/edge points**:
  - Correctness depends on exact restore ordering and stack juggling around final `jmp`.
  - Comment says “Restore T frag.” (typo for flag) but code intent is clear.
  - `GBR` intentionally not restored (“used for thread pointer”), so context restoration is not fully raw-machine for that register.
- **Study notes**:
  - Final control transfer uses saved `PC` pushed to stack and `jmp @r0`; saved `R0` becomes return value in resumed context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh3/swapcontext.S`
- **Purpose**: Implements `__swapcontext(ucontext_t *ouc, const ucontext_t *uc)`: save current context into `ouc`, atomically switch signal mask, then restore/jump into `uc`.
- **Important symbols/configuration**:
  - First half mirrors `getcontext` save sequence into `ouc` (`r4`).
  - Second half mirrors `setcontext` restore sequence from `uc` (`r5` moved to `r8`).
  - Syscall: `sigprocmask(SIG_SETMASK, &uc->uc_sigmask, &ouc->uc_sigmask)`.
  - Alias/export: `weak_alias(__swapcontext, swapcontext)`.
- **Dependencies**: same SH3/Linux ABI dependencies plus consistency with both get/set implementations.
- **Integration role**: Core context-switch primitive for cooperative threading/coroutines in legacy ucontext API.
- **Risks/edge points**:
  - Must keep save layout and restore layout perfectly aligned across two distinct `ucontext_t` objects.
  - Signal-mask handoff is part of semantic correctness; syscall failure exits via `SYSCALL_ERROR_HANDLER`.
- **Study notes**:
  - Structurally combines get+set patterns, making it useful as the canonical reference for full switch behavior.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh3/ucontext_i.sym`
- **Purpose**: Symbol-offset specification used to generate assembler-visible constants (`ucontext_i.h`) for SH3 ucontext field access.
- **Important symbols/configuration**:
  - Exposes constants for `SIG_BLOCK`, `SIG_SETMASK`.
  - Defines offsets `oR0..oR15`, `oPC`, `oPR`, `oSR`, `oGBR`, `oMACH`, `oMACL`, `oSIGMASK`, plus stack/link offsets.
  - Uses `offsetof(ucontext_t, ...)` through helper macros `ucontext()` and `mcontext()`.
- **Dependencies**: C headers `<signal.h>`, `<sys/ucontext.h>`, architecture-specific register enums (`REG_R*`).
- **Integration role**: Single source of truth for assembly/C struct layout coupling; prevents hardcoded magic offsets in `.S` files.
- **Risks/edge points**:
  - Any ABI/layout drift in `ucontext_t` or register enum mappings must regenerate/revalidate these symbols.
- **Study notes**:
  - This file explains all `o*` names seen in the assembly and is the first place to inspect when auditing offset correctness.

