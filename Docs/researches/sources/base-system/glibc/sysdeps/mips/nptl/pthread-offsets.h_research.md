# Research: sources/base-system/glibc/sysdeps/mips/nptl/pthread-offsets.h

Source group: `group-002836-07708733f262`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/mips/nptl/pthread-offsets.h`

**Purpose**
Defines ABI/endianness-specific constant offsets used by NPTL low-level code to access fields inside pthread sync objects without relying on C struct field access at runtime.

**Important symbols / configuration**
- `__PTHREAD_MUTEX_KIND_OFFSET`
  - `16` on `_ABI64`
  - `12` otherwise
- `__PTHREAD_RWLOCK_FLAGS_OFFSET`
  - `48` on `_ABI64`
  - non-ABI64: `27` on big-endian, `24` on little-endian
- Build-time selectors: `_MIPS_SIM`, `_ABI64`, `__BYTE_ORDER`, `__BIG_ENDIAN`.

**Dependencies**
- Depends on MIPS ABI and byte-order macros being correctly defined by toolchain/headers.

**Integration role**
Used by architecture-specific pthread/rwlock internals (likely asm/low-level atomics/futex paths) that require stable byte offsets across object layouts.

**Risks**
- Any drift between these constants and actual struct layouts causes silent corruption or synchronization bugs.
- Endianness split (`27` vs `24`) is a high-fragility point for cross-builds.

**Study notes**
- Verify against current `pthread_mutex_t` / `pthread_rwlock_t` internal layout definitions for MIPS.
- Check where these macros are consumed (asm vs C) to understand failure modes.

---

### `sources/base-system/glibc/sysdeps/mips/nptl/pthreaddef.h`

**Purpose**
Provides MIPS NPTL thread runtime defaults and stack-related architecture constants.

**Important symbols / configuration**
- `ARCH_STACK_DEFAULT_SIZE` = `2 MiB`
- `ARCH_MIN_GUARD_SIZE` = `0`
- `STACK_ALIGN` = `16`
- `MINIMAL_REST_STACK` = `2048`
- `CURRENT_STACK_FRAME` = `__builtin_frame_address(0)`

**Dependencies**
- GCC/compatible compiler support for `__builtin_frame_address`.
- Consumed by generic NPTL thread creation and stack setup logic.

**Integration role**
Sets platform policy for default thread stack sizing/alignment and minimum remaining stack budget after control structures/guard handling.

**Risks**
- `ARCH_MIN_GUARD_SIZE 0` can reduce overflow detection if higher layers do not enforce guard pages.
- Mis-tuned defaults can impact deep recursion, signal handling headroom, or memory footprint.

**Study notes**
- Compare with other arch `pthreaddef.h` values to understand MIPS-specific tradeoffs.
- Trace use sites in NPTL stack allocator and thread attribute defaults.

---

### `sources/base-system/glibc/sysdeps/mips/nptl/tls.h`

**Purpose**
Defines MIPS NPTL TLS model: thread pointer access, TCB/pthread layout contract, DTV access, and thread-scope synchronization flags.

**Important symbols / configuration**
- Thread-pointer read:
  - `READ_THREAD_POINTER()` via `__builtin_thread_pointer()` on `__mips16`
  - otherwise inline asm `rdhwr ..., $29` (with mips32r2 mode fallback for older ISA macro conditions)
- TLS layout:
  - `TLS_DTV_AT_TP = 1`, `TLS_TCB_AT_TP = 0`
  - `TLS_PRE_TCB_SIZE` includes `struct pthread` + aligned `tcbhead_t`
  - `TLS_TCB_OFFSET = 0x7000`
- Types/macros:
  - `tcbhead_t { dtv_t *dtv; void *private; }`
  - `THREAD_DTV()`, `THREAD_SELF`, `DB_THREAD_SELF`
  - `INSTALL_DTV`, `INSTALL_NEW_DTV`, `GET_DTV`
  - `TLS_INIT_TP(...)` uses `INTERNAL_SYSCALL_CALL(set_thread_area, ...)`
  - `TLS_DEFINE_INIT_TP(tp, pd)` for clone-time TP init
- TLS sentinel:
  - `NO_TLS_OFFSET = -1` (because `0` is valid on MIPS)
- Global-scope flag helpers:
  - `THREAD_GSCOPE_*` constants and reset/set macros with atomic ops + futex wake.

**Dependencies**
- `dl-sysdep.h`, `dl-dtv.h`, `sysdep.h`, `nptl/descr.h`, `tcb-access.h`.
- Atomic primitives (`atomic_exchange_release`, `atomic_write_barrier`) and futex helper (`lll_futex_wake`).
- Kernel support for `set_thread_area` semantics and TP register setup.

**Integration role**
Core architecture binding between glibc pthread runtime, dynamic loader TLS DTV management, clone/thread startup, and debugger/libthread_db thread-self discovery.

**Risks**
- Hard-coded `TLS_TCB_OFFSET` and pre-TCB arithmetic are brittle; mismatch with kernel/ABI expectations breaks TLS/pthread identity.
- Inline asm constraints (`=v`, required `$v1` convention) are ABI-sensitive.
- Any ordering bug in `THREAD_GSCOPE_*` macros can cause loader/thread synchronization races.

**Study notes**
- Map this file against MIPS kernel TLS ABI docs and `set_thread_area` implementation.
- Trace `THREAD_SELF`/`THREAD_DTV` usage in loader and NPTL hot paths.
- Check debug integration via `DB_THREAD_SELF` with `libthread_db` expectations.

