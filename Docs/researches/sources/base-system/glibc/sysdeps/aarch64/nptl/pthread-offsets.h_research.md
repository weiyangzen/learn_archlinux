# Research: sources/base-system/glibc/sysdeps/aarch64/nptl/pthread-offsets.h

Source group: `group-002632-2837c8400073`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/aarch64/nptl/pthread-offsets.h`

**Purpose**
- Defines hard-coded field offsets used by low-level NPTL/aarch64 code paths (typically asm or lock fast paths) to access pthread object internals without C field lookup.

**Important symbols / configuration**
- `__PTHREAD_MUTEX_KIND_OFFSET 16`
- `__PTHREAD_RWLOCK_FLAGS_OFFSET 48`

**Dependencies**
- Implicitly coupled to actual layout of glibc pthread mutex/rwlock internal structs.
- Consumed by architecture-specific code that requires constant offsets.

**Integration role**
- Acts as ABI-layout glue between C struct definitions and architecture-specific runtime code.

**Risks**
- High fragility: if struct layout changes and offsets are not regenerated/updated, lock behavior can silently corrupt state.
- Cross-version mismatch risk when mixing headers/runtime components.

**Study notes**
- Trace where these macros are consumed in aarch64 NPTL asm/C fast paths.
- Verify offset provenance (usually generated from struct definitions in build machinery).


### `sources/base-system/glibc/sysdeps/aarch64/nptl/pthreaddef.h`

**Purpose**
- Provides aarch64 defaults/constants for pthread stack and frame handling in NPTL.

**Important symbols / configuration**
- `ARCH_STACK_DEFAULT_SIZE (2 * 1024 * 1024)` (2 MiB default thread stack)
- `ARCH_MIN_GUARD_SIZE (64 * 1024)` (64 KiB guard)
- `STACK_ALIGN 16` (AArch64 ABI alignment)
- `MINIMAL_REST_STACK 2048` (minimum usable post-metadata stack)
- `CURRENT_STACK_FRAME __builtin_frame_address(0)`

**Dependencies**
- Used by generic NPTL thread creation/stack allocation logic.
- Relies on compiler builtin for frame address.

**Integration role**
- Supplies arch-tuned policy constants to generic pthread implementation.

**Risks**
- Stack defaults may be too small/large for workload; affects recursion-heavy or TLS-heavy threads.
- Guard size tradeoff: safety vs memory overhead.
- `__builtin_frame_address` can be optimization-sensitive in some contexts.

**Study notes**
- Compare with other arch `pthreaddef.h` to understand tuning rationale.
- Check how these constants interact with `pthread_attr_*` overrides and RLIMIT_STACK handling.


### `sources/base-system/glibc/sysdeps/aarch64/nptl/tls.h`

**Purpose**
- Defines AArch64 TLS/TCB model and core macros for thread pointer setup, DTV access, and current-thread resolution in glibc NPTL.

**Important symbols / configuration**
- TLS model flags: `TLS_DTV_AT_TP 1`, `TLS_TCB_AT_TP 0` (TP points at thread block head, pthread desc located before TP).
- `tcbhead_t { dtv_t *dtv; void *private; }`
- Size macros: `TLS_INIT_TCB_SIZE`, `TLS_TCB_SIZE`, `TLS_PRE_TCB_SIZE`
- DTV macros: `INSTALL_DTV`, `INSTALL_NEW_DTV`, `GET_DTV`, `THREAD_DTV`
- TP init: `TLS_INIT_TP` uses `msr tpidr_el0, <tcbp>`
- Clone init helper: `TLS_DEFINE_INIT_TP(tp, pd) void *tp = (pd) + 1`
- Current thread: `THREAD_SELF ((struct pthread *)__builtin_thread_pointer() - 1)`
- Debugger hook: `DB_THREAD_SELF CONST_THREAD_AREA(64, sizeof(struct pthread))`
- gscope coordination flags/macros:
  - `THREAD_GSCOPE_FLAG_UNUSED/USED/WAIT`
  - `THREAD_GSCOPE_RESET_FLAG()` with `atomic_exchange_release` + `lll_futex_wake`
  - `THREAD_GSCOPE_SET_FLAG()` with `atomic_write_barrier`

**Dependencies**
- Includes: `dl-sysdep.h`, `dl-dtv.h`, `sysdep.h`, `nptl/descr.h`, `tcb-access.h`
- Uses atomic ops and futex wake helpers (`lll_futex_wake`), plus compiler builtins/thread pointer intrinsics.
- Depends on Linux AArch64 system register `tpidr_el0`.

**Integration role**
- Central contract for:
  - dynamic loader TLS bookkeeping (DTV),
  - pthread runtime thread identity,
  - thread-local variable resolution,
  - thread-debugger (`libthread_db`) interoperability.

**Risks**
- Extremely ABI-sensitive pointer arithmetic (`THREAD_SELF = TP - 1`) must match exact memory layout.
- Incorrect TP init (`tpidr_el0`) breaks all TLS and thread-local state.
- Memory-ordering in gscope macros is concurrency-critical; regressions can deadlock or miss wakeups.
- `DB_THREAD_SELF` constant coupling can break debugging tools if layout assumptions drift.

**Study notes**
- Map this file against `nptl/descr.h` to verify exact memory layout around TP/TCB/pthread.
- Follow callsites of `THREAD_GSCOPE_*` to understand loader-thread synchronization semantics.
- Confirm how clone setup passes `tp` into kernel thread creation for AArch64.

