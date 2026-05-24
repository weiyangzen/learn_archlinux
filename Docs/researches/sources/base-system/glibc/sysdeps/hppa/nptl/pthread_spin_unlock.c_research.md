# Research: sources/base-system/glibc/sysdeps/hppa/nptl/pthread_spin_unlock.c

Source group: `group-002700-ab91eb1fd2ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/hppa/nptl/jmpbuf-unwind.h`
- **Purpose:** HPPA-specific unwind helpers that decide whether a target address/CFA is “above” a saved `jmp_buf` stack pointer, used during exception/unwind + `longjmp` interaction.
- **Important symbols/config:**
  - `_JMPBUF_CFA_UNWINDS_ADJ(_jmpbuf, _context, _adj)` uses `_Unwind_GetCFA`.
  - `_JMPBUF_UNWINDS_ADJ(_jmpbuf, _address, _adj)` compares adjusted address against `JB_SP` in saved jump buffer.
  - `__libc_unwind_longjmp` aliases to `__libc_longjmp` (no special unwind jump routine).
- **Dependencies:** `setjmp.h`, `jmpbuf-offsets.h` (`JB_SP`), `stdint.h`, `unwind.h`.
- **Integration role:** Plugs HPPA stack layout semantics into glibc/NPTL unwind decision macros shared by cancellation and unwinding paths.
- **Risks:** Correctness depends on exact `JB_SP` offset/type assumptions and signed/unsigned pointer arithmetic behavior; subtle ABI mismatch would break unwind boundary checks.
- **Study notes:** Compare with other arches’ `jmpbuf-unwind.h` to see how CFA-vs-SP checks vary by stack growth and ABI.

### `sources/base-system/glibc/sysdeps/hppa/nptl/pthread-offsets.h`
- **Purpose:** Provides constant byte offsets into pthread internal objects for HPPA.
- **Important symbols/config:**
  - `__PTHREAD_MUTEX_KIND_OFFSET 12`
  - `__PTHREAD_RWLOCK_FLAGS_OFFSET 51`
- **Dependencies:** Consumed by low-level code (often asm/sysdep paths) that cannot use C field names.
- **Integration role:** ABI glue between struct layout definitions and architecture-specific fast paths.
- **Risks:** Any struct layout drift without offset updates causes silent memory corruption/misreads.
- **Study notes:** Track where these constants are consumed (asm/macros) and tie to `struct __pthread_mutex_s` / rwlock layout versioning.

### `sources/base-system/glibc/sysdeps/hppa/nptl/pthread_spin_init.c`
- **Purpose:** HPPA implementation of `pthread_spin_init`.
- **Important symbols/config:**
  - `__pthread_spin_init(pthread_spinlock_t *lock, int pshared)` sets lock to `0`.
  - Uses `atomic_exchange_release(lock, 0)` intentionally (not plain store).
  - Symbol versioning: `versioned_symbol(..., GLIBC_2_34)` and compat export for `libpthread` `GLIBC_2_2`.
- **Dependencies:** `pthreadP.h` (atomics/internal pthread defs), `shlib-compat.h` (symbol versioning macros).
- **Integration role:** Initializes spinlock with HPPA-required memory-order semantics compatible with kernel CAS helper behavior.
- **Risks:** `pshared` is unused here; behavior depends on generic layers. Replacing atomic op with plain store would violate ordering guarantees on HPPA.
- **Study notes:** Read alongside `pthread_spin_lock` HPPA implementation to confirm documented acquire/release pairing.

### `sources/base-system/glibc/sysdeps/hppa/nptl/pthread_spin_unlock.c`
- **Purpose:** HPPA implementation of `pthread_spin_unlock`.
- **Important symbols/config:**
  - `__pthread_spin_unlock(pthread_spinlock_t *lock)` releases by writing `0`.
  - Uses `atomic_exchange_release(lock, 0)` for required synchronization semantics.
  - Same symbol-version/compat pattern as spin-init (`GLIBC_2_34`, compat `GLIBC_2_2`).
- **Dependencies:** `pthreadP.h`, `shlib-compat.h`.
- **Integration role:** Release side of HPPA spinlock protocol; must pair with lock acquire primitive and kernel CAS helper ordering model.
- **Risks:** Using non-atomic store would break happens-before on this architecture per in-file concurrency notes.
- **Study notes:** Validate lock/unlock protocol consistency with CAS helper details (`ldcw` path) in HPPA atomic backend.

### `sources/base-system/glibc/sysdeps/hppa/nptl/pthreaddef.h`
- **Purpose:** HPPA NPTL architecture constants for thread stack/TCB layout and current-frame access.
- **Important symbols/config:**
  - `ARCH_STACK_DEFAULT_SIZE (8 * 1024 * 1024)`
  - `ARCH_MIN_GUARD_SIZE 0`
  - `STACK_ALIGN 64`, `TCB_ALIGNMENT STACK_ALIGN`
  - `MINIMAL_REST_STACK 2048`
  - `CURRENT_STACK_FRAME stack_pointer` with `%r30` register binding.
- **Dependencies:** Included by pthread/NPTL setup code expecting per-arch sizing/alignment macros.
- **Integration role:** Governs default pthread stack sizing/alignment and how runtime obtains current stack frame on HPPA.
- **Risks:** Misconfigured alignment/minimums can cause ABI breakage, TLS/TCB misalignment, or stack overflow edge failures.
- **Study notes:** Cross-check with HPPA ABI docs and thread creation code that enforces these constants.

### `sources/base-system/glibc/sysdeps/hppa/nptl/tls.h`
- **Purpose:** Core HPPA TLS/NPTL definition header: TCB shape, TP semantics, DTV access, thread-self computation, and loader synchronization flags.
- **Important symbols/config:**
  - `TLS_DTV_AT_TP 1`, `TLS_TCB_AT_TP 0` (TP points to thread block start; TCB before `struct pthread`).
  - `tcbhead_t { dtv_t *dtv; void *private; }`
  - Size macros: `TLS_INIT_TCB_SIZE`, `TLS_TCB_SIZE`, `TLS_PRE_TCB_SIZE`.
  - Access/install macros: `INSTALL_DTV`, `INSTALL_NEW_DTV`, `GET_DTV`, `THREAD_DTV`, `THREAD_SELF`.
  - TP init/set: `TLS_INIT_TP`, `TLS_DEFINE_INIT_TP`.
  - Debugger contract: `DB_THREAD_SELF` register/offset encoding for `libthread_db` (mentions `cr27`).
  - Global-scope loader flags and ops: `THREAD_GSCOPE_*`, reset via `atomic_exchange_release` + `lll_futex_wake`, set with `atomic_write_barrier`.
- **Dependencies:** `dl-sysdep.h`, `dl-dtv.h`, `sysdep.h`, `nptl/descr.h`, `thread_pointer.h`, `tcb-access.h`, low-level atomics/futex helpers.
- **Integration role:** Central contract among runtime linker, libc thread runtime, and debugger tooling for HPPA thread-local state access and synchronization.
- **Risks:** High ABI sensitivity (TP-relative layout, `THREAD_SELF` arithmetic, debugger register offsets). Memory-order bugs in gscope flag handling can deadlock loader synchronization.
- **Study notes:** Map this against HPPA `__thread_pointer`/`__set_thread_pointer` implementations and dynamic loader TLS allocation paths.

### `sources/base-system/glibc/sysdeps/hppa/nptl/tst-oddstacklimit.c`
- **Purpose:** HPPA wrapper test variant for odd (non-page-multiple) stack resource limits in NPTL.
- **Important symbols/config:**
  - `#define ODD_STACK_LIMIT (8193 * 1024)` before including generic test body.
  - Includes shared implementation: `<sysdeps/../nptl/tst-oddstacklimit.c>`.
- **Dependencies:** Generic NPTL `tst-oddstacklimit.c` test logic; build/test harness infrastructure.
- **Integration role:** Architecture-specific parameterization of common regression test to validate stack-limit handling under HPPA defaults.
- **Risks:** If page-size/stack-limit assumptions change, this override may stop testing intended boundary behavior.
- **Study notes:** Review generic included test to see exact assertions and failure modes under odd RLIMIT_STACK values.

