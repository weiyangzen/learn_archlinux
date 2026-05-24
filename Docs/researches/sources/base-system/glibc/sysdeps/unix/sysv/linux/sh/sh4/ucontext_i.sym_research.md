# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh4/ucontext_i.sym

Source group: `group-003187-434baa720b6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh4/getcontext.S](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh4/getcontext.S)
- Purpose: SH-4 `__getcontext` implementation; snapshots current CPU/FPU state plus signal mask into `ucontext_t`, returns `0` on success.
- Important symbols/config: `ENTRY/PSEUDO_END`, `SYSCALL_ERROR_HANDLER`, `SYS_ify(sigprocmask)`, offsets like `oR*`, `oPC`, `oSIGMASK` from `ucontext_i.h`; optional FPU path behind `__SH_FPU_ANY__`.
- Dependencies: SH Linux syscall ABI via `trapa #0x13`; glibc sysdep macros; generated layout constants from `ucontext_i.sym`.
- Integration role: producer side of ucontext lifecycle, paired with `setcontext`/`swapcontext`; saves PR as restart PC; captures T flag via `movt`.
- Risks: strict dependence on exact `ucontext_t/mcontext_t` offsets; only T-bit is explicitly handled from SR semantics; syscall error decoding logic is architecture-specific and subtle; FPU save/restore ordering must match restore code exactly.
- Study notes: saves `gbr` but restore-side code later skips restoring `gbr` (thread pointer preservation policy); offset math split into multiple `add` due SH immediate limits.

## FILE: [sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh4/setcontext.S](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh4/setcontext.S)
- Purpose: SH-4 `__setcontext`; installs a provided context and transfers control to saved PC (non-local jump semantics).
- Important symbols/config: syscall to `sigprocmask(SIG_SETMASK, &uc_sigmask, NULL)` first; restore path loads GPRs, PR, MACH/MACL, optional FPU banks (`frchg`), then `jmp` to saved PC.
- Dependencies: same macro/offset stack as `getcontext`; relies on `ucontext_i.h` constants and kernel syscall ABI.
- Integration role: consumer side of contexts from `getcontext`, signal frames, or `makecontext`; final control transfer is manual stack/register choreography.
- Risks: cannot safely “return” normally on success (control jumps); T-flag restore uses `shlr` trick and is easy to misread; intentionally skips restoring `gbr` (thread pointer coupling); ordering bugs here are catastrophic.
- Study notes: pushes saved R0 and target PC onto stack to stage final jump while restoring other registers; CFI directives support unwind/debug metadata in this hand-written assembly.

## FILE: [sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh4/swapcontext.S](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh4/swapcontext.S)
- Purpose: SH-4 `__swapcontext`; atomically saves current context to `ouc` and installs `uc`.
- Important symbols/config: first half mirrors `getcontext` save logic; then `sigprocmask(SIG_SETMASK, &uc->uc_sigmask, &ouc->uc_sigmask)`; second half mirrors `setcontext` restore/jump logic.
- Dependencies: same SH syscall/macro/offset machinery; uses `oSIGMASK` byte-sized add pattern (`extu.b`) in this file.
- Integration role: core primitive for cooperative user-level context switching (save current continuation, resume another).
- Risks: combines both save and restore complexity, so mismatch risk is higher; syscall failure returns through error handler before context switch; FPU state bank handling must remain symmetric with save format.
- Study notes: `r5` (new context ptr) is moved to `r8` before syscall to preserve it; resume path uses identical register-load/jump pattern to `setcontext`.

## FILE: [sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh4/sysdep.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh4/sysdep.h)
- Purpose: SH-4-specific sysdep override layer.
- Important symbols/config: defines `NEED_SYSCALL_INST_PAD` before including generic SH Linux `sysdep.h`.
- Dependencies: `sysdeps/unix/sysv/linux/sh/sysdep.h` consumes this macro to emit post-`trapa` instruction padding.
- Integration role: enforces silicon workaround globally for SH-4 syscall stubs.
- Risks: removing/misplacing this define can reintroduce hardware erratum behavior around syscall sequencing.
- Study notes: comment documents requirement: 4 non-cache/TLB-access instruction cycles after `trapa`.

## FILE: [sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh4/ucontext_i.sym](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/sh4/ucontext_i.sym)
- Purpose: symbol-definition file for generating assembly-visible constants (offsets and constants) from C types.
- Important symbols/config: `oR0..oR15`, `oPC`, `oPR`, `oSR`, `oGBR`, `oMACH`, `oMACL`, `oFR*`, `oXFR*`, `oFPSCR`, `oFPUL`, `oSIGMASK`, plus `SIG_BLOCK`/`SIG_SETMASK`.
- Dependencies: `<sys/ucontext.h>` layout, `<signal.h>`, `offsetof`; glibc build machinery that converts `.sym` into included asm constants.
- Integration role: ABI bridge preventing hardcoded struct offsets in assembly sources (`getcontext/setcontext/swapcontext`).
- Risks: any kernel/libc ABI layout drift must be reflected here; wrong offsets silently corrupt saved/restored execution state.
- Study notes: includes both FR and XFR banks, matching `frchg`-based dual-bank save/restore logic in SH-4 FPU paths.

