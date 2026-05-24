# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/abiv2/____longjmp_chk.S

Source group: `group-003087-d802131637d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/abiv2/____longjmp_chk.S`
- **Purpose:** Fortified C-SKY ABIV2 `longjmp` entry (`____longjmp_chk`) that validates stack progression before jumping, to detect unsafe/uninitialized stack frame jumps.
- **Important symbols/config:**  
  - `CALL_FAIL` macro: PIC/non-PIC variants calling `__fortify_fail` with `longjmp_msg`.  
  - `CHECK_SP(reg)` macro: compares current `sp` vs target saved stack pointer, with `sigaltstack` probe path.  
  - `__NR_sigaltstack`, `HIDDEN_JUMPTARGET (__fortify_fail)`, and included shared tail `#__include <__longjmp.S>`.
- **Dependencies:** Linux syscall ABI (`trap 0`), C-SKY register conventions, glibc fortify fail path, alt-stack semantics (`stack_t` layout/flags).
- **Integration role:** Hardening wrapper layered around common `__longjmp` implementation for this architecture.
- **Risks / study notes:** Very sensitive to register clobbering and stack scratch usage (`subi sp, 12`); correctness depends on exact kernel `sigaltstack` behavior and `stack_t` field offsets.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/abiv2/clone.S`
- **Purpose:** C-SKY ABIV2 `clone` wrapper that sets up child stack with function+arg trampoline and handles parent/child split.
- **Important symbols/config:**  
  - `ENTRY(__clone)`, `ENTRY(__thread_start)`, `weak_alias (__clone, clone)`.  
  - Argument sanity checks (`fn` and `child_stack` non-null) -> `-EINVAL`.  
  - Syscall via `__NR_clone`; child path dispatches to `__thread_start`, which calls function then `__NR_exit`.
  - PIC error path resolves `__syscall_error@PLT`.
- **Dependencies:** Kernel clone calling convention, glibc syscall-error helper, stack contract for thread start trampoline.
- **Integration role:** Core low-level primitive backing thread/process creation mechanics in glibc on C-SKY.
- **Risks / study notes:** Manual stack/register shuffling is brittle; wrong slot mapping can corrupt child startup. Error handling assumes negative return encoded via sign-bit test.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/abiv2/getcontext.S`
- **Purpose:** Save current user context (`ucontext_t`) including GPRs and signal mask.
- **Important symbols/config:**  
  - Uses offsets from `ucontext_i.h` (`MCONTEXT_CSKY_*`, `UCONTEXT_SIGMASK`).  
  - Saves `r4-r13`, `r16-r31`, `sp`, `lr`, and stores return PC from `lr`.  
  - Calls `__sigprocmask(SIG_BLOCK, NULL, &uc_sigmask)` to snapshot mask.
- **Dependencies:** `ucontext` layout constants, `__sigprocmask`, PIC/non-PIC call sequences.
- **Integration role:** One side of classic `getcontext/setcontext/swapcontext` control-transfer API.
- **Risks / study notes:** Explicitly does not save `r2-r7` or `a0-a3` (by design/comments); consumers must match that ABI expectation.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/abiv2/setcontext.S`
- **Purpose:** Restore execution state from a saved `ucontext_t`, including signal mask and registers.
- **Important symbols/config:**  
  - `__setcontext` restores mask via `__sigprocmask(SIG_SETMASK, ...)`, then loads `r0-r11`, `sp`, `lr`, jumps to saved `PC`.  
  - `__startcontext` helper: uses `r9` (set by `makecontext`) to continue with `__setcontext` or `_exit`.
- **Dependencies:** `ucontext_i.h` offsets, `__sigprocmask`, optional GOT/PLT resolution under `__PIC__`.
- **Integration role:** Restore half of user-context API; `__startcontext` provides continuation glue for `makecontext` flows.
- **Risks / study notes:** Register restore order is critical; asynchronous signal-mask change before control transfer can expose subtle race/behavior differences.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/abiv2/swapcontext.S`
- **Purpose:** Save current context into `oucp` and activate `ucp` in one operation.
- **Important symbols/config:**  
  - Saves args/lr on stack, calls `__getcontext`, checks return.  
  - On first return, patches saved `oucp` `SP/LR/PC`, then tail-jumps to `__setcontext(ucp)`.  
  - On nonzero return from resumed context, exits via `jmp r15`.
- **Dependencies:** `__getcontext`, `__setcontext`, `ucontext_i.h` offsets, PIC/non-PIC resolution.
- **Integration role:** Context-switch primitive used by cooperative user-level schedulers/coroutines.
- **Risks / study notes:** Correctness hinges on dual-return semantics of `getcontext`; LR/PC fixup is architecture-specific and easy to break.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/abiv2/syscall.S`
- **Purpose:** Variadic raw `syscall()` entry for C-SKY ABIV2, mapping C arguments to kernel register ABI.
- **Important symbols/config:**  
  - Moves syscall number to `r7`, shifts args, loads extra args from stack, executes `trap 0`.  
  - Preserves/restores `r4`, `r5`, `r7`.  
  - Error detection via `a0 >= 0xfffff000`, then calls `__syscall_error`.
- **Dependencies:** Linux C-SKY syscall ABI, `__syscall_error`, PIC/non-PIC PLT/GOT handling.
- **Integration role:** Generic backend for libc syscall wrappers that route through `syscall(2)`.
- **Risks / study notes:** Stack-offset assumptions after local pushes are delicate; threshold-based error check must match kernel ABI exactly.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/abiv2/sysdep.S`
- **Purpose:** Central syscall error handler (`__syscall_error`) converting negative kernel returns into `errno` + `-1` convention.
- **Important symbols/config:**  
  - Negates `a0` into positive errno (`rsub`).  
  - Non-rtld path writes TLS `errno` via `errno@gottpoff` and `tls` base.  
  - RTLD private errno fallback path guarded by `RTLD_PRIVATE_ERRNO`; compile-time `#error` for unsupported non-TLS mode.
- **Dependencies:** TLS model, rtld build configuration macros, ABI return register conventions.
- **Integration role:** Shared target for many syscall stubs (`clone`, `syscall`, etc.) on this arch.
- **Risks / study notes:** Loader/libc split paths are config-sensitive; incorrect TLS relocation handling would silently break errno behavior.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/abiv2/ucontext_i.sym`
- **Purpose:** Symbol-offset definition file generating constants for assembly access to `ucontext_t`/`mcontext_t` fields.
- **Important symbols/config:**  
  - Exposes `SIG_BLOCK`, `SIG_SETMASK`.  
  - Defines `UCONTEXT_*` and `MCONTEXT_CSKY_*` offsets via `offsetof(...)`.  
  - Maps architecture register fields (`__pc`, `__usp`, `__lr`, `__a0`, `__regs`, `__exregs`, FP regs).
- **Dependencies:** C headers `<sys/ucontext.h>`, `<signal.h>`, layout of C-SKY-specific context structs.
- **Integration role:** Single source of truth for offsets used by `getcontext.S`, `setcontext.S`, `swapcontext.S`.
- **Risks / study notes:** Any kernel/libc struct layout change requires regenerated symbols; stale offsets would cause catastrophic state corruption.

