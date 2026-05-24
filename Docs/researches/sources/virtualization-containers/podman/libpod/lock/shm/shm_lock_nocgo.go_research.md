# Research: sources/virtualization-containers/podman/libpod/lock/shm/shm_lock_nocgo.go

Source group: `group-034653-4238da1f128c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/libpod/lock/shm/shm_lock.c`
- **Purpose:** Core POSIX shared-memory lock allocator/manager for libpod, implemented in C for cross-process locking with pthread mutexes.
- **Important symbols/configuration:** `compute_shm_size`, `take_mutex`/`release_mutex` (robust mutex handling with `EOWNERDEAD`), lifecycle (`setup_lock_shm`, `open_lock_shm`, `close_lock_shm`), allocation APIs (`allocate_semaphore`, `allocate_given_semaphore`, `deallocate_*`), lock APIs (`lock_semaphore`, `unlock_semaphore`, `try_lock`), stats (`available_locks`).
- **Dependencies:** `shm_open`, `ftruncate`, `mmap/munmap`, `shm_unlink`, `pthread_mutex_*` with `PTHREAD_PROCESS_SHARED` + `PTHREAD_MUTEX_ROBUST`.
- **Integration role:** Low-level implementation behind Go cgo wrapper; manages bitmap allocation metadata plus per-lock mutex array inside one shared segment.
- **Risks:** Path format constraints are documented but not validated in code; uses hardcoded `0xFFFFFFFF` for full bitmap (assumes 32-bit `bitmap_t`); cleanup on mid-initialization failure unmaps/unlinks without per-mutex destroy; lock count is rounded up to bitmap boundary (extra allocatable slots beyond requested count by design).
- **Study notes:** Error convention is negative errno from C-facing APIs; robust mutex consistency recovery is central for crash resilience.

### FILE: `sources/virtualization-containers/podman/libpod/lock/shm/shm_lock.go`
- **Purpose:** Go-facing API over C SHM lock manager (`SHMLocks`) with idiomatic errors and container/pod lock operations.
- **Important symbols/configuration:** `BitmapSize` from C `BITMAP_SIZE`; `SHMLocks{lockStruct,maxLocks,valid}`; creation/opening (`CreateSHMLock`, `OpenSHMLock`); allocation/deallocation/lock/unlock/free-count/introspection methods.
- **Dependencies:** cgo (`-lrt -lpthread`), `syscall`, `runtime` (thread pinning), `unsafe`, `logrus`.
- **Integration role:** Primary lock backend for cgo-enabled Linux/FreeBSD builds; bridges libpod higher-level lock indices to SHM mutex primitives.
- **Risks:** `sem > locks.maxLocks` checks appear off-by-one (`>=` would match index bounds); `OpenSHMLock` sets `maxLocks=numLocks` instead of SHM `num_locks` (rounded count mismatch risk); `runtime.LockOSThread()` in `LockSemaphore` can remain pinned on error return paths (same concern if `UnlockSemaphore` fails before `UnlockOSThread`).
- **Study notes:** ENOSPC is remapped to clearer “exceeded num_locks” messaging; `GetTakenLocks` probes with `try_lock` rather than reading bitmap directly.

### FILE: `sources/virtualization-containers/podman/libpod/lock/shm/shm_lock.h`
- **Purpose:** C ABI contract for SHM lock data layout and exported functions.
- **Important symbols/configuration:** `MAGIC`, `bitmap_t` (`uint32_t`), `BITMAP_SIZE`, `lock_group_t` (bitmap + mutex array), `shm_struct_t` (header + flexible array `locks[]`).
- **Dependencies:** `pthread.h`, `stdint.h`.
- **Integration role:** Shared schema between C implementation and Go cgo binding; layout compatibility is critical for mmap’d memory correctness.
- **Risks:** ABI/layout changes can break compatibility across binaries; `unused` is reserved/version placeholder but no explicit versioning mechanism yet.
- **Study notes:** `num_locks` represents rounded capacity, not necessarily caller-requested raw count.

### FILE: `sources/virtualization-containers/podman/libpod/lock/shm/shm_lock_nocgo.go`
- **Purpose:** Non-cgo Linux fallback stub to keep builds compiling.
- **Important symbols/configuration:** Empty `SHMLocks` type; all methods log “Locks are not supported without cgo” and mostly return zero/nil.
- **Dependencies:** `logrus`.
- **Integration role:** Build-tagged replacement when cgo is disabled (`linux && !cgo`).
- **Risks:** Silent functional degradation: operations report no real locking and often no error, so callers may proceed without synchronization guarantees.
- **Study notes:** This is compatibility scaffolding, not a safe lock implementation.

### FILE: `sources/virtualization-containers/podman/libpod/lock/shm/shm_lock_test.go`
- **Purpose:** Unit/integration-style tests for lifecycle, allocation, lock behavior, and thread-pinning assumptions in cgo backend.
- **Important symbols/configuration:** `TestMain` SHM setup/teardown, `runLockTest` harness, tests for rounding, ENOSPC-like exhaustion behavior, lock/unlock correctness, and two-lock thread affinity case.
- **Dependencies:** `testing`, `runtime`, `time`, `os`, `testify/assert`, `testify/require`.
- **Integration role:** Regression coverage for expected API semantics from Go layer over C SHM backend.
- **Risks:** Single-process only (does not truly validate multiprocess guarantees); timing/sleep-based locking test can be flaky; teardown path removes `/dev/shm/libpod_lock` while test lock path is `/libpod_test` (cleanup mismatch risk).
- **Study notes:** Tests document intended behavior clearly (rounded capacity, deallocation errors, lock blocking), but leave crash-recovery/owner-death paths largely untested.

