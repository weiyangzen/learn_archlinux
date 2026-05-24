# Research: sources/base-system/glibc/sysdeps/or1k/nptl/pthreaddef.h

Source group: `group-002846-e5cb9d0d2f7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/or1k/nptl/pthreaddef.h`

- **Purpose:** Defines OpenRISC (`or1k`) NPTL thread/stack ABI constants used by glibc pthread internals.
- **Important symbols/config:**
  - `ARCH_STACK_DEFAULT_SIZE` = 2 MiB default pthread stack.
  - `ARCH_MIN_GUARD_SIZE` = 0 (no mandatory guard pages at arch layer).
  - `STACK_ALIGN` = 4-byte required initial SP alignment.
  - `MINIMAL_REST_STACK` = 2048 bytes minimum remaining usable stack after metadata/guard.
  - `TCB_ALIGNMENT` = 32-byte TCB alignment (must be `>= STACK_ALIGN`).
  - `CURRENT_STACK_FRAME` = `__builtin_frame_address(0)` for current frame location.
- **Dependencies:** Consumed by NPTL/glibc threading code; relies on compiler builtin for frame address.
- **Integration role:** Supplies per-architecture constants that constrain thread creation, TLS/TCB placement assumptions, and minimum viable stack budgeting.
- **Risks/edge concerns:** `ARCH_MIN_GUARD_SIZE=0` can reduce overflow detection hardening if higher layers do not add guards; small `STACK_ALIGN` is ABI-correct for or1k but easy to mis-assume when porting generic code.
- **Study notes:** Compare these values with generic NPTL defaults and other arch ports to understand what is ABI-required vs policy choice.

## `sources/base-system/glibc/sysdeps/or1k/nptl/tls.h`

- **Purpose:** Implements OpenRISC TLS/TCB model for NPTL: thread pointer register usage, TCB/DTV layout, and thread-descriptor access macros.
- **Important symbols/config:**
  - `tcbhead_t` stores `dtv` plus padding; TP register binding is `register tcbhead_t *__thread_self __asm__("r10")`.
  - TLS model flags: `TLS_DTV_AT_TP=1`, `TLS_TCB_AT_TP=0`.
  - Size/layout contracts: `TLS_INIT_TCB_SIZE`, `TLS_TCB_SIZE`, `TLS_PRE_TCB_SIZE` (`struct pthread` placed before TLS block).
  - Core macros: `INSTALL_DTV`, `INSTALL_NEW_DTV`, `GET_DTV`, `THREAD_DTV`, `THREAD_SELF`.
  - TP init and clone handoff: `TLS_INIT_TP(tcbp)` sets `__thread_self = (tcbp + 1)`; `TLS_DEFINE_INIT_TP(tp,pd)` computes clone TP argument.
  - Debugger contract: `DB_THREAD_SELF` encodes how `libthread_db` reconstructs `THREAD_SELF`.
  - GSCOPE synchronization macros use atomics and `lll_futex_wake`.
- **Dependencies:** `dl-dtv.h`, `nptl/descr.h` (`struct pthread`), `sysdep.h`, `tcb-access.h`, atomic ops, futex low-level lock layer.
- **Integration role:** Central ABI glue between dynamic loader TLS setup (`_dl_allocate_tls_storage`, `__libc_setup_tls`), thread startup (`clone` TP value), runtime TLS variable resolution, and debugger thread introspection.
- **Risks/edge concerns:** Highly ABI-fragile: changing `tcbhead_t`/`TLS_PRE_TCB_SIZE`/register assumptions can break runtime or `libthread_db`; offset arithmetic around `__thread_self-1` and pre-TCB region is easy to mis-handle; comments note two DTV pointer conventions (length vs generation base), so caller contract mistakes are dangerous.
- **Study notes:** Trace end-to-end with loader/thread creation paths and verify all users of `THREAD_SELF`/`THREAD_DTV` honor the “TP points just after TCB” convention.

