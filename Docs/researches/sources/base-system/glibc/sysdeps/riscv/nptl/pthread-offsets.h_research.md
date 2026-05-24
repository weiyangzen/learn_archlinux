# Research: sources/base-system/glibc/sysdeps/riscv/nptl/pthread-offsets.h

Source group: `group-002988-f7e21252d515`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/riscv/nptl/pthread-offsets.h`

- **Purpose**: Defines architecture-specific byte offsets used to reach internal fields in pthread sync objects on RISC-V.
- **Important symbols/config**:
  - `__PTHREAD_MUTEX_KIND_OFFSET`: `16` on 64-bit, `12` on 32-bit.
  - `__PTHREAD_RWLOCK_FLAGS_OFFSET`: `48` on 64-bit; on 32-bit it is endianness-dependent (`27` big-endian, `24` little-endian).
  - Controlled by `__WORDSIZE` and `__BYTE_ORDER`.
- **Dependencies**: Relies on compile-time ABI/layout macros from glibc/toolchain headers.
- **Integration role**: Part of NPTL low-level ABI contract; used where code must read/write specific lock metadata without C field access.
- **Risks**:
  - Any struct layout drift in pthread internals can silently break these constants.
  - 32-bit big-endian special case (`27`) is easy to regress if not tested.
- **Study notes**:
  - Treat as ABI-sensitive constants, not tunables.
  - Cross-check against actual struct definitions when auditing lock bugs.

## `sources/base-system/glibc/sysdeps/riscv/nptl/pthreaddef.h`

- **Purpose**: Declares RISC-V pthread machine parameters for stack sizing/alignment and stack-frame access.
- **Important symbols/config**:
  - `ARCH_STACK_DEFAULT_SIZE`: `2 MiB`.
  - `ARCH_MIN_GUARD_SIZE`: `0`.
  - `STACK_ALIGN`: `16`.
  - `MINIMAL_REST_STACK`: `2048`.
  - `CURRENT_STACK_FRAME`: `__builtin_frame_address(0)`.
- **Dependencies**: Consumed by generic NPTL thread creation/stack management logic.
- **Integration role**: Supplies per-arch defaults and constraints that shape thread memory layout and runtime stack checks.
- **Risks**:
  - Guard size `0` means hardening depends on higher-level/default runtime policies.
  - Misaligned assumptions would cause ABI/call-frame breakage on context setup.
- **Study notes**:
  - Useful baseline when debugging thread stack exhaustion or guard-page behavior on RISC-V.
  - Compare with other arches to understand portability differences.

## `sources/base-system/glibc/sysdeps/riscv/nptl/tls.h`

- **Purpose**: Core RISC-V NPTL TLS/TCB contract; defines how thread pointer (`tp`) maps to `struct pthread`, DTV, and TLS initialization/update paths.
- **Important symbols/config**:
  - Thread pointer register binding: `register void *__thread_self asm("tp")`; `READ_THREAD_POINTER()`.
  - TLS model flags: `TLS_DTV_AT_TP=1`, `TLS_TCB_AT_TP=0`.
  - `tcbhead_t` with `dtv` and `private`.
  - Size/layout macros: `TLS_INIT_TCB_SIZE=0`, `TLS_TCB_SIZE=0`, `TLS_PRE_TCB_SIZE`, `TLS_TCB_OFFSET=0`.
  - Access/install macros: `INSTALL_DTV`, `INSTALL_NEW_DTV`, `GET_DTV`, `THREAD_DTV`, `THREAD_SELF`.
  - Clone-init handoff: `TLS_DEFINE_INIT_TP(tp, pd)`.
  - Debugger contract: `DB_THREAD_SELF` uses register 4 (`tp`).
  - Gscope synchronization flags and ops: `THREAD_GSCOPE_*`, with atomic exchange/write barrier + futex wake.
  - `NO_TLS_OFFSET=-1` sentinel.
- **Dependencies**:
  - `<dl-sysdep.h>`, `<dl-dtv.h>`, `<sysdep.h>`, `<nptl/descr.h>`, `<tcb-access.h>`.
  - Atomic and futex primitives (`atomic_exchange_release`, `atomic_write_barrier`, `lll_futex_wake`).
- **Integration role**:
  - Bridges loader/runtime TLS management with pthread internals on RISC-V.
  - Defines exact pointer arithmetic all NPTL fast paths rely on for current-thread and TLS variable resolution.
  - Exposes invariants required by `libthread_db` for debugging.
- **Risks**:
  - Extremely layout-coupled: wrong `TLS_PRE_TCB_SIZE`/offset math breaks `THREAD_SELF` and TLS lookup.
  - Register assumption (`tp`/reg 4) must stay consistent with ABI, toolchain, and debugger expectations.
  - Memory-ordering mistakes in gscope macros could cause visibility/wakeup races.
- **Study notes**:
  - Read alongside `nptl/descr.h` to validate object adjacency assumptions.
  - Track clone startup path to see where `TLS_DEFINE_INIT_TP` value is consumed.
  - For TLS bugs, inspect DTV pointer transitions via `INSTALL_*` and `THREAD_DTV()`.

