# Research: sources/base-system/glibc/sysdeps/arc/nptl/pthreaddef.h

Source group: `group-002649-5bd0a2edfe98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/arc/nptl/pthreaddef.h`

- **Purpose:** ARC-specific NPTL thread parameter constants for stack sizing/alignment and current-frame access used by pthread setup/runtime checks.
- **Important symbols/configuration:**
  - `ARCH_STACK_DEFAULT_SIZE` = `2 * 1024 * 1024` (default per-thread stack).
  - `ARCH_MIN_GUARD_SIZE` = `0` (no mandatory minimum guard from this arch layer).
  - `STACK_ALIGN` = `4` (required initial stack-pointer alignment).
  - `MINIMAL_REST_STACK` = `2048` (minimum remaining usable stack after descriptor/guard allocation).
  - `CURRENT_STACK_FRAME` = `__builtin_frame_address(0)` (current frame location macro).
- **Dependencies:** Compiler builtins (`__builtin_frame_address`); consumed by glibc/NPTL internals that compute or validate thread stack layouts.
- **Integration role:** Defines ARC ABI/runtime expectations that higher pthread allocation/startup code relies on when creating threads and validating stack resources.
- **Risks:**
  - `ARCH_MIN_GUARD_SIZE=0` reduces guaranteed overflow-detection margin unless higher layers/user attrs add guards.
  - `STACK_ALIGN=4` is architecture-specific; any mismatch with calling convention/toolchain assumptions can break unwinding or function prologues.
  - Small `MINIMAL_REST_STACK` can be fragile for deep call chains if upstream allocation logic is tight.
- **Study notes:** Compare with other arch `pthreaddef.h` files to see how ABI constraints change defaults; trace where each macro is consumed in NPTL thread creation paths.

## `sources/base-system/glibc/sysdeps/arc/nptl/tls.h`

- **Purpose:** ARC NPTL TLS/TCB contract: layout around thread pointer, DTV installation/access, and thread-self/global-scope synchronization helpers.
- **Important symbols/configuration:**
  - Layout flags: `TLS_DTV_AT_TP=1`, `TLS_TCB_AT_TP=0` (TLS blocks after TCB, TP points to TLS area convention used here).
  - `tcbhead_t` fields: `dtv_t *dtv`, `uintptr_t pointer_guard`.
  - Size macros: `TLS_INIT_TCB_SIZE`, `TLS_TCB_SIZE`, `TLS_PRE_TCB_SIZE`.
  - DTV macros: `INSTALL_DTV`, `INSTALL_NEW_DTV`, `GET_DTV`, `THREAD_DTV`.
  - Thread pointer/self:
    - `TLS_INIT_TP(tcbp)` uses `__builtin_set_thread_pointer` plus `INTERNAL_SYSCALL_CALL(arc_settls, tcbp)`.
    - `THREAD_SELF` = `((struct pthread *)__builtin_thread_pointer() - 1)`.
    - `TLS_DEFINE_INIT_TP(tp,pd)` for `clone` init argument.
    - `DB_THREAD_SELF` exposes thread-self recipe to `libthread_db`.
  - GSCOPE flags and helpers:
    - `THREAD_GSCOPE_FLAG_{UNUSED,USED,WAIT}`.
    - `THREAD_GSCOPE_RESET_FLAG()` uses `atomic_exchange_release` and `lll_futex_wake`.
    - `THREAD_GSCOPE_SET_FLAG()` sets flag and issues `atomic_write_barrier`.
- **Dependencies:** `dl-sysdep.h`, `dl-dtv.h`, `sysdep.h`, `nptl/descr.h`, `tcb-access.h`; atomic/futex low-level locking primitives; ARC compiler builtins for TP access.
- **Integration role:** Core ABI glue between loader (`dtv`), pthread descriptor placement, kernel TLS setup syscall, and debugger thread-introspection (`libthread_db`), enabling correct TLS access in all threads.
- **Risks:**
  - Pointer arithmetic (`THREAD_SELF` subtracting 1) is layout-sensitive; any struct/placement drift is catastrophic.
  - TLS init relies on both compiler builtin and `arc_settls` syscall success path; mismatch across kernel/toolchain can break thread-local access early.
  - Memory-order correctness in GSCOPE macros is critical; incorrect barriers can cause rare loader/thread synchronization bugs.
- **Study notes:** Follow call sites of `TLS_INIT_TP` and `INSTALL_DTV` in startup/thread-creation code; verify ARC kernel `arc_settls` expectations and how `struct pthread` is physically placed relative to TP in this port.

