# Research: sources/base-system/glibc/sysdeps/i386/nptl/pthread_spin_trylock.S

Source group: `group-002724-c2c24de28287`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/i386/nptl/Makefile`

- **Purpose:** Adds i386/NPTL-specific build-time generation of constant-offset headers when building `csu`.
- **Important symbols/config:** `ifeq ($(subdir),csu)` gates behavior; `gen-as-const-headers += tcb-offsets.sym` requests conversion of `.sym` definitions into an assembler-consumable header.
- **Dependencies:** Relies on glibc’s `gen-as-const-headers` build machinery and `tcb-offsets.sym`.
- **Integration role:** Ensures low-level startup/assembly code gets authoritative struct offsets for thread/TCB fields.
- **Risks:** If gating or symbol file mapping breaks, assembly/TLS code can silently desync from C struct layouts.
- **Study notes:** Track where generated `tcb-offsets.h` is included by assembler paths to understand ABI coupling.

## `sources/base-system/glibc/sysdeps/i386/nptl/pthread-offsets.h`

- **Purpose:** Hard-codes offsets for selected pthread internal fields on i386.
- **Important symbols/config:** `__PTHREAD_MUTEX_KIND_OFFSET 12`, `__PTHREAD_RWLOCK_FLAGS_OFFSET 24`.
- **Dependencies:** Assumes specific `pthread_mutex_t` / `pthread_rwlock_t` layout for this ABI.
- **Integration role:** Used by low-level code paths that need direct field access without C type machinery.
- **Risks:** Layout drift can cause wrong-field access if constants are not updated with struct changes.
- **Study notes:** Compare with canonical type definitions in `nptl` headers to confirm offset stability guarantees.

## `sources/base-system/glibc/sysdeps/i386/nptl/pthread_spin_init.c`

- **Purpose:** Placeholder source; no standalone implementation body.
- **Important symbols/config:** File comment states `pthread_spin_init` is aliased to `pthread_spin_unlock`.
- **Dependencies:** Symbol aliasing/versioning is provided in assembly (`pthread_spin_unlock.S`), not here.
- **Integration role:** Keeps source tree structure while deferring implementation to shared alias target.
- **Risks:** Easy to miss when tracing behavior; implementation lookup must include symbol-version map.
- **Study notes:** Treat this file as declarative documentation of aliasing intent.

## `sources/base-system/glibc/sysdeps/i386/nptl/pthread_spin_lock.S`

- **Purpose:** i386 assembly implementation of blocking `pthread_spin_lock`.
- **Important symbols/config:** `ENTRY(__pthread_spin_lock)`, `LOCK decl`, spin loop with `rep nop`, `versioned_symbol(... GLIBC_2_34)`, legacy `compat_symbol(... GLIBC_2_2)`.
- **Dependencies:** `sysdep.h` macro framework, `shlib-compat.h` for ABI symbol versioning.
- **Integration role:** Provides lock acquisition primitive used by POSIX spinlock API in libc/libpthread ABI transition era.
- **Risks:** Busy-wait semantics can burn CPU; correctness depends on lock value convention and x86 atomic/ordering behavior.
- **Study notes:** The decrement-based protocol implies lock initialized to `1`; non-positive indicates contention/held state.

## `sources/base-system/glibc/sysdeps/i386/nptl/pthread_spin_trylock.S`

- **Purpose:** Non-blocking i386 assembly `pthread_spin_trylock`.
- **Important symbols/config:** `lock cmpxchgl` from expected `1` to `0`; returns `0` on success else `EBUSY`; optional `cmovel` fast path under `HAVE_CMOV`; versioned/compat symbols.
- **Dependencies:** `errno.h` (`EBUSY`), `sysdep.h`, `shlib-compat.h`.
- **Integration role:** Fast-path API for conditional acquisition in user synchronization logic.
- **Risks:** Tied to exact integer lock-state encoding (`1` free, `0` acquired); divergence with other code would break semantics.
- **Study notes:** Useful contrast with `pthread_spin_lock.S`: same state model, different retry policy.

## `sources/base-system/glibc/sysdeps/i386/nptl/pthread_spin_unlock.S`

- **Purpose:** i386 assembly unlock path, also reused as spin-init implementation.
- **Important symbols/config:** Stores `1` to lock word, returns `0`; exports `pthread_spin_unlock` and `pthread_spin_init` via `versioned_symbol`; legacy compat symbols for both names.
- **Dependencies:** `sysdep.h`, `shlib-compat.h`.
- **Integration role:** Centralizes two APIs on one machine instruction sequence.
- **Risks:** No ownership/error checks here; behavioral validation must happen at higher layers/spec compliance tests.
- **Study notes:** Alias confirms initialization for this lock flavor is equivalent to setting unlocked state.

## `sources/base-system/glibc/sysdeps/i386/nptl/rseq-access.h`

- **Purpose:** i386 macros for direct access to Restartable Sequences per-thread area via `%gs`-relative pointer.
- **Important symbols/config:** `RSEQ_GETMEM`, `RSEQ_GETMEM_ONCE`, `RSEQ_SETMEM`, `RSEQ_SETMEM_ONCE`; `_Static_assert` size checks; `volatile` variants enforce single-copy atomicity constraints.
- **Dependencies:** Requires `struct rseq_area` and `__rseq_offset` definitions from surrounding rseq infrastructure; depends on `__seg_gs` addressing extension.
- **Integration role:** Provides zero-call-overhead field access for rseq fast paths.
- **Risks:** On x86-32, 64-bit atomicity is not guaranteed, explicitly blocked in `_ONCE` macros; misuse can introduce torn accesses.
- **Study notes:** Distinguish plain vs `_ONCE` macros: `_ONCE` is about compiler/memory access semantics and atomic width restrictions.

## `sources/base-system/glibc/sysdeps/i386/nptl/tcb-access.h`

- **Purpose:** i386 `%gs`-based macros for thread descriptor (TCB) field load/store.
- **Important symbols/config:** `THREAD_GETMEM`, `THREAD_GETMEM_VOLATILE`, `THREAD_GETMEM_NC`, `THREAD_SETMEM`, `THREAD_SETMEM_NC`; `_Static_assert` on allowed element sizes.
- **Dependencies:** Requires descriptors with fields reachable from TLS base, and compiler support for `__seg_gs`.
- **Integration role:** Core primitive layer used throughout NPTL for fast current-thread data access.
- **Risks:** Type/size assumptions are strict; unsupported field sizes need alternate handling. Non-constant index macros can be harder to audit.
- **Study notes:** This header is foundational for understanding most `THREAD_*` operations in `tls.h` and related code.

## `sources/base-system/glibc/sysdeps/i386/nptl/tcb-offsets.sym`

- **Purpose:** Defines symbolic offsets extracted from C structs for assembler and low-level code generation.
- **Important symbols/config:** Offsets for `struct pthread` (`result`, `tid`, `cancelhandling`, etc.), `tcbhead_t` (`multiple_threads`, `sysinfo`, guards, feature bits, shadow-stack base), mutex futex word.
- **Dependencies:** Includes `tls.h`, `sysdep.h`, `kernel-features.h`; consumed by build tooling referenced in `Makefile`.
- **Integration role:** Prevents duplicated manual constants between C and assembly.
- **Risks:** Missing or stale regeneration causes ABI-critical offset mismatch.
- **Study notes:** Map each exported name to concrete call sites in assembly to see runtime dependence on these constants.

## `sources/base-system/glibc/sysdeps/i386/nptl/tls.h`

- **Purpose:** Main i386 NPTL TLS/TCB definition and access/control macros for thread-local runtime state.
- **Important symbols/config:** `tcbhead_t` layout, `_Static_assert` for `__private_ss` offset (`0x30`), `TLS_*` sizing/placement macros, `TLS_INIT_TP`, `THREAD_SELF`, `THREAD_DTV`, guard setters/copy helpers, `THREAD_GSCOPE_*`, `DB_THREAD_SELF`.
- **Dependencies:** Broad: loader/sysdep headers (`dl-sysdep.h`, `kernel-features.h`, `dl-dtv.h`), `nptl/descr.h`, futex helpers, syscall interface (`set_thread_area`), segment-register helpers (`TLS_GET_GS`/`TLS_SET_GS`), generated `tcb-offsets.h` in assembler mode.
- **Integration role:** Central contract between kernel TLS setup, dynamic loader, libc, NPTL, debugger (`libthread_db`), and architecture-specific assembly.
- **Risks:** Extremely ABI-sensitive; field reordering or offset changes can break libc/libgcc/debugger/kernel interactions. TLS init failures occur before normal `errno` assumptions, so error handling constraints are tight.
- **Study notes:** Study in layers: `tcbhead_t` ABI, TLS install path (`TLS_INIT_TP`), thread-self addressing model, then synchronization helpers (`gscope` futex wake path).

