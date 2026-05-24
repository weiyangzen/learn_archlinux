# Research: sources/base-system/glibc/sysdeps/s390/nptl/pthread-offsets.h

Source group: `group-003010-914364f51e67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/s390/nptl/Makefile`
- **Purpose:** Adds s390/NPTL build-time generation of thread-control-block offset constants.
- **Important symbols/config:** `ifeq ($(subdir),csu)` and `gen-as-const-headers += tcb-offsets.sym`.
- **Dependencies:** Relies on glibc’s `gen-as-const-headers` pipeline and `tcb-offsets.sym` input file.
- **Integration role:** Ensures `tcb-offsets.h` is generated for early startup / assembly consumers in `csu` context.
- **Risks:** If this hook is removed or subdir condition changes, assembly-visible offsets can desync from C layout and break TLS/TCB access.
- **Study notes:** Track where generated `tcb-offsets.h` is installed and which asm paths include it.

## `sources/base-system/glibc/sysdeps/s390/nptl/pthread-offsets.h`
- **Purpose:** Publishes fixed offsets for internal pthread object fields used by low-level code.
- **Important symbols/config:** `__PTHREAD_MUTEX_KIND_OFFSET 16`, `__PTHREAD_RWLOCK_FLAGS_OFFSET 48`.
- **Dependencies:** Implicitly tied to `struct pthread_mutex` / `pthread_rwlock` layout definitions elsewhere in glibc.
- **Integration role:** Lets architecture-specific fast paths read/write lock metadata without full C type knowledge.
- **Risks:** Hardcoded constants are ABI-fragile; any structure layout change must update these values in lockstep.
- **Study notes:** Verify who includes this header and whether values are generated vs. manually maintained on s390.

## `sources/base-system/glibc/sysdeps/s390/nptl/pthreaddef.h`
- **Purpose:** Defines architecture pthread stack defaults/constraints for s390.
- **Important symbols/config:** `ARCH_STACK_DEFAULT_SIZE` (2 MiB), `ARCH_MIN_GUARD_SIZE` (0), `STACK_ALIGN` (16), `MINIMAL_REST_STACK` (2048), `CURRENT_STACK_FRAME`.
- **Dependencies:** Consumed by NPTL thread creation/validation logic; uses compiler builtin `__builtin_frame_address`.
- **Integration role:** Central policy point for per-arch thread stack sizing and alignment.
- **Risks:** Guard size `0` increases reliance on other overflow protections; small `MINIMAL_REST_STACK` may be tight for deep call paths.
- **Study notes:** Compare with other arches to understand why s390 keeps zero minimum guard and identical 16-byte alignment.

## `sources/base-system/glibc/sysdeps/s390/nptl/tcb-offsets.sym`
- **Purpose:** Declares offset symbols to be auto-generated into an asm-consumable header.
- **Important symbols/config:** `MULTIPLE_THREADS_OFFSET`, `STACK_GUARD`, `TID` via `offsetof(...)`.
- **Dependencies:** Includes `<sysdep.h>` and `<tls.h>`; depends on `tcbhead_t` and `struct pthread` field layout.
- **Integration role:** Bridges C struct layout to assembly-safe constants used in startup/thread code.
- **Risks:** Layout drift in `tcbhead_t`/`struct pthread` can silently break asm if regeneration is skipped or stale artifacts persist.
- **Study notes:** Follow generated output (`tcb-offsets.h`) and audit asm users for these exact symbols.

## `sources/base-system/glibc/sysdeps/s390/nptl/tls.h`
- **Purpose:** Core s390 NPTL TLS/TCB definition and access machinery for runtime, loader, and threading internals.
- **Important symbols/config:** `tcbhead_t`; `TLS_INIT_TCB_SIZE`; `TLS_TCB_SIZE`; `TLS_TCB_AT_TP=1`; `TLS_DTV_AT_TP=0`; `TLS_INIT_TP`; `THREAD_SELF`; `THREAD_DTV`; guard and gscope macros; `DB_THREAD_SELF`.
- **Dependencies:** `<dl-sysdep.h>`, `<dl-dtv.h>`, `<nptl/descr.h>`, `<sysdep.h>`, `<tcb-access.h>`, atomics/futex helpers, compiler builtins (`__builtin_thread_pointer`, `__builtin_set_thread_pointer`).
- **Integration role:** Defines thread-pointer contract and descriptor layout assumptions across libc, ld.so, libpthread, and debugger integration (`libthread_db` metadata).
- **Risks:** Extremely ABI-sensitive; any field reordering in `tcbhead_t`/`struct pthread` affects offsets, debugger formulas, and asm access. Pointer guard is aliased to stack guard on s390 (`THREAD_SET_POINTER_GUARD` is effectively no-op), which is a notable hardening limitation.
- **Study notes:** Key path to trace is `TLS_INIT_TP` during thread/bootstrap init; also review how `THREAD_GSCOPE_*` interacts with dynamic loader symbol resolution and futex wakeups.

