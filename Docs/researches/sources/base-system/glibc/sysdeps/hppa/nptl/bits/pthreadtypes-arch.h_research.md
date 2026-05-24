# Research: sources/base-system/glibc/sysdeps/hppa/nptl/bits/pthreadtypes-arch.h

Source group: `group-002701-03db6e64cbd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/hppa/nptl/bits/pthreadtypes-arch.h`
- **Purpose:** HPPA/NPTL ABI contract for pthread object sizes and required alignments.
- **Important symbols/config:** `__SIZEOF_PTHREAD_*` macros (attr/mutex/cond/rwlock/barrier variants), `__LOCK_ALIGNMENT` (`aligned(16)`), `__ONCE_ALIGNMENT` (empty).
- **Dependencies:** Used by higher-level pthread type headers (notably `bits/pthreadtypes.h`) to size opaque public pthread types correctly on HPPA.
- **Integration role:** Bridges legacy Linuxthreads layout expectations to current NPTL object sizes so binaries and static initializers remain ABI-compatible.
- **Risks:** Any size/alignment macro drift breaks ABI, static initializers, or memory layout assumptions across libc and user binaries.
- **Study notes:** Cross-check these constants against struct definitions in `struct_mutex.h` / `struct_rwlock.h` and any HPPA-specific cond/barrier structs.

### `sources/base-system/glibc/sysdeps/hppa/nptl/bits/struct_mutex.h`
- **Purpose:** Defines HPPA internal `__pthread_mutex_s` layout used under NPTL while preserving Linuxthreads-compatible field positions.
- **Important symbols/config:** Fixed-position `__kind`; compatibility area `__glibc_compat_padding[4]`; runtime fields (`__lock`, `__count`, `__owner`, `__nusers`, union of `__spins`/`__list`); `__glibc_reserved1/2`; `__PTHREAD_MUTEX_HAVE_PREV 0`; `__PTHREAD_MUTEX_INITIALIZER(__kind)` literal layout initializer.
- **Dependencies:** Relies on `__LOCK_ALIGNMENT` and `__pthread_slist_t` type definitions from surrounding pthread headers.
- **Integration role:** Concrete architecture struct backing `pthread_mutex_t`; initializer macro must map exactly to field order for static init correctness.
- **Risks:** Reordering/changing `__kind` offset or compat padding can silently break ABI and old initializer compatibility; union member interpretation must stay consistent with locking code paths.
- **Study notes:** Verify where `__PTHREAD_MUTEX_INITIALIZER` is consumed and how HPPA lock fastpaths use `__lock` alignment and `__nusers`.

### `sources/base-system/glibc/sysdeps/hppa/nptl/bits/struct_rwlock.h`
- **Purpose:** HPPA internal rwlock struct definition (`__pthread_rwlock_arch_t`) preserving Linuxthreads ABI landmarks while implementing NPTL state.
- **Important symbols/config:** `__compat_padding[4] aligned(16)` legacy slot; counters/futex words (`__readers`, `__writers`, `__wrphase_futex`, `__writers_futex`); ownership/state (`__cur_writer`, `__shared`, `__flags`); reserved fields for offset/size stability; `__PTHREAD_RWLOCK_INITIALIZER(__flags)`.
- **Dependencies:** Uses GCC attribute alignment and surrounding pthread headers for embedding in public `pthread_rwlock_t`.
- **Integration role:** Architecture-specific storage layout consumed by generic NPTL rwlock algorithms; preserves historic flag position for binary compatibility.
- **Risks:** Byte-field placement (`__shared`, `__flags`) is ABI-sensitive; changing reserved/padding fields can break old binaries or static initializer expectations.
- **Study notes:** Trace read/write lock implementation to map semantics of `__wrphase_futex`/`__writers_futex` and confirm how `__flags` values are interpreted.

