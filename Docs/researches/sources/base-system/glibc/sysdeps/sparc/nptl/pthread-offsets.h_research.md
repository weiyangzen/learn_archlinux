# Research: sources/base-system/glibc/sysdeps/sparc/nptl/pthread-offsets.h

Source group: `group-003029-fcd430fd0b3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/sparc/nptl/Makefile`
- **Purpose:** Adds SPARC/NPTL-specific constant-header generation during the `csu` subdir build.
- **Important symbols/config:** `gen-as-const-headers += tcb-offsets.sym` guarded by `ifeq ($(subdir),csu)`.
- **Dependencies:** Relies on glibc build-system rule support for `.sym` inputs and generated asm constant headers.
- **Integration role:** Ensures `tcb-offsets.sym` is converted into `tcb-offsets.h`, used by assembler paths in TLS/NPTL code.
- **Risks:** If this conditional is skipped/mis-scoped, assembler code can drift from C struct layout and break TLS/thread access.
- **Study notes:** Trace where `tcb-offsets.h` is consumed in SPARC asm to validate end-to-end ABI coupling.

---

### `sources/base-system/glibc/sysdeps/sparc/nptl/pthread-offsets.h`
- **Purpose:** Publishes hard-coded ABI offsets for pthread internals used by low-level/asm code.
- **Important symbols/config:**  
  - `__PTHREAD_MUTEX_KIND_OFFSET` = `16` (64-bit) / `12` (32-bit)  
  - `__PTHREAD_RWLOCK_FLAGS_OFFSET` = `48` (64-bit) / `27` (32-bit)
  - Controlled by `__WORDSIZE`.
- **Dependencies:** `<bits/wordsize.h>`; implicit dependency on exact `pthread_*` struct layout definitions elsewhere.
- **Integration role:** Bridges architecture-specific low-level operations with libc pthread object memory layout.
- **Risks:** Offsets are ABI-fragile; any struct layout change without synchronized updates causes silent memory corruption.
- **Study notes:** Verify these against current `pthread_mutex_t`/`pthread_rwlock_t` layouts for both SPARC ILP32 and LP64.

---

### `sources/base-system/glibc/sysdeps/sparc/nptl/sparc-nptl.h`
- **Purpose:** Defines SPARC-specific pthread/NPTL data representations for barriers and semaphores.
- **Important symbols/config:**  
  - `union sparc_pthread_barrier` with overlay struct fields (`curr_event`, `lock`, `left`, `init_count`, `left_lock`, `pshared`).  
  - `struct sparc_new_sem` includes `nwaiters` and padding.  
  - `struct sparc_old_sem` legacy smaller form.
- **Dependencies:** `struct pthread_barrier` must be available from included pthread/NPTL headers (not shown in snippet).
- **Integration role:** Supports ABI compatibility and transition handling (old vs new semaphore representations) on SPARC.
- **Risks:** In provided snippet, `#ifndef _SPARC_NPTL_H` has no visible matching `#define`; if not present elsewhere, guard is broken. Layout/packing assumptions are highly sensitive across ABIs.
- **Study notes:** Confirm full file for header-guard completeness and where old/new sem formats are selected at runtime.

---

### `sources/base-system/glibc/sysdeps/sparc/nptl/tcb-offsets.sym`
- **Purpose:** Declares generated constants for thread-control-block field offsets.
- **Important symbols/config:**  
  - `MULTIPLE_THREADS_OFFSET = offsetof(tcbhead_t, multiple_threads)`  
  - `POINTER_GUARD = offsetof(tcbhead_t, pointer_guard)`  
  - `TID = offsetof(struct pthread, tid)`
- **Dependencies:** `<sysdep.h>`, `<tls.h>`, and generated-header pipeline from the Makefile.
- **Integration role:** Feeds assembler-visible constants so SPARC low-level code can access TCB and thread descriptor fields safely.
- **Risks:** Any mismatch between generated constants and actual compiled structs can break threading, guard handling, or syscall identity access.
- **Study notes:** Map each symbol to asm call sites (`THREAD_SELF`, TLS accessors, syscall stubs) to understand criticality.

---

### `sources/base-system/glibc/sysdeps/sparc/nptl/tls.h`
- **Purpose:** Core SPARC NPTL TLS contract: defines TCB head layout, thread-pointer register usage, and macros for DTV/guards/gscope operations.
- **Important symbols/config:**  
  - `tcbhead_t` layout differs by `__WORDSIZE` (`gscope_flag` position changes).  
  - Thread register binding: `register struct pthread *__thread_self __asm__("%g7");`  
  - Size/placement: `TLS_INIT_TCB_SIZE`, `TLS_TCB_SIZE`, `TLS_TCB_AT_TP=1`, `TLS_DTV_AT_TP=0`.  
  - DTV macros: `INSTALL_DTV`, `INSTALL_NEW_DTV`, `GET_DTV`, `THREAD_DTV`.  
  - Self/DB hooks: `THREAD_SELF`, `DB_THREAD_SELF`.  
  - Guard macros: stack/pointer guard get/set/copy.  
  - Global-scope sync flags and state transitions (`THREAD_GSCOPE_*`).
- **Dependencies:** `dl-sysdep.h`, `dl-dtv.h`, `nptl/descr.h`, `tcb-access.h`, `sysdep.h`, atomics/futex helpers, generated `tcb-offsets.h` for assembler.
- **Integration role:** Central glue between loader, libc, libpthread, TLS runtime, and architecture register conventions on SPARC.
- **Risks:** Extremely ABI/concurrency sensitive; register assumptions (`%g7`), field ordering, and memory-order semantics must stay aligned with asm and loader code. Word-size bifurcation increases drift risk.
- **Study notes:** Treat as authoritative SPARC TLS ABI surface; cross-check with `struct pthread` definition and all asm consumers before modifying any field order or macro behavior.

