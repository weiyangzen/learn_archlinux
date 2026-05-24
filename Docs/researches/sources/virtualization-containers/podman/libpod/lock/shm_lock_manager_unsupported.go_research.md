# Research: sources/virtualization-containers/podman/libpod/lock/shm_lock_manager_unsupported.go

Source group: `group-034651-5d7937b62b3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/libpod/lock/file_lock_manager.go`
- **Purpose:** File-backed `Manager` implementation (`FileLockManager`) plus per-lock handle (`FileLock`), used as an alternative backend to SHM locks.
- **Important symbols/configuration:** `NewFileLockManager`, `OpenFileLockManager`, `AllocateLock`, `AllocateAndRetrieveLock`, `RetrieveLock`, `FreeAllLocks`, `AvailableLocks` (`nil` means effectively unbounded), `LocksHeld` (`ErrNotImplemented`).
- **Dependencies:** `libpod/lock/file` for concrete lock ops; `define.ErrNotImplemented`.
- **Integration role:** Satisfies `lock.Manager`/`lock.Locker` contracts so higher-level libpod components can allocate/recover lock IDs independent of backend.
- **Risks/quirks:** `Lock()`/`Unlock()` panic on backend error by design; `RetrieveLock` does not validate ID eagerly; `LocksHeld` unavailable; comment says “shared memory locks” though this file is file-lock backend (doc drift).
- **Study notes:** Backend favors compatibility over observability; lock availability is modeled as unlimited unlike fixed-size SHM/in-memory pools.

### `sources/virtualization-containers/podman/libpod/lock/in_memory_locks.go`
- **Purpose:** Test-only local-process lock manager (`InMemoryManager`) using `sync.Mutex`, not multiprocess-safe.
- **Important symbols/configuration:** `Mutex` (`id`, `allocated`, embedded `sync.Mutex`), `NewInMemoryManager(numLocks)`, allocation/retrieval APIs, `LocksHeld()` using `TryLock`.
- **Dependencies:** Go `sync`, `errors`, `fmt`; no external lock backends.
- **Integration role:** Lightweight backend for unit/integration tests exercising lock lifecycle APIs without SHM/file infrastructure.
- **Risks/quirks:** Not production-safe by design; `allocated` flips in `Free()`/`AllocateAndRetrieveLock()` are not guarded by `localLock` (possible races under concurrent tests); `LocksHeld()` checks mutex state only, not allocation state; `for i = range numLocks` requires modern Go integer-range support.
- **Study notes:** Useful for behavioral tests of manager semantics, but not a fidelity model for interprocess contention/failure modes.

### `sources/virtualization-containers/podman/libpod/lock/lock.go`
- **Purpose:** Core abstraction layer defining `Manager` and `Locker` contracts for libpod lock backends.
- **Important symbols/configuration:** `Manager` methods (`AllocateLock`, `RetrieveLock`, `AllocateAndRetrieveLock`, `FreeAllLocks`, `AvailableLocks`, `LocksHeld`); `Locker` methods (`ID`, `Lock`, `Unlock`, `Free`).
- **Dependencies:** None (interface-only file).
- **Integration role:** Decouples libpod state synchronization from backend implementation (SHM/file/in-memory), enabling restart recovery via stable lock IDs.
- **Risks/quirks:** `FreeAllLocks` explicitly dangerous and can induce cross-process inconsistency; comments still mention “UUID” while type is `uint32` ID (terminology drift).
- **Study notes:** This file is the behavioral spec; backend files should be checked against these semantics first when auditing correctness.

### `sources/virtualization-containers/podman/libpod/lock/shm_lock_manager_linux.go`
- **Purpose:** Linux-only shared-memory semaphore backend (`SHMLockManager`/`SHMLock`) for multiprocess locking.
- **Important symbols/configuration:** Build tag `//go:build linux`; constructors `NewSHMLockManager`/`OpenSHMLockManager`; ID bound checks via `GetMaxLocks`; availability via `GetFreeLocks`; held-lock introspection via `GetTakenLocks`.
- **Dependencies:** `libpod/lock/shm` (core semaphore ops), `syscall` (`EINVAL` wrapping), `fmt`.
- **Integration role:** Primary production-grade backend for cross-process lock coordination in libpod.
- **Risks/quirks:** `Lock`/`Unlock` panic on errors; deallocation APIs can be misused similarly to other backends (`FreeAllLocks` danger); configured `numLocks` may be rounded/adjusted by underlying SHM implementation.
- **Study notes:** Best source for intended production semantics, including restart recovery (`AllocateAndRetrieveLock`) and lock-state diagnostics (`LocksHeld`).

### `sources/virtualization-containers/podman/libpod/lock/shm_lock_manager_unsupported.go`
- **Purpose:** Non-Linux stub for SHM manager APIs; always returns `not supported`.
- **Important symbols/configuration:** Build tag `//go:build !linux`; placeholder `SHMLockManager` plus unsupported method stubs.
- **Dependencies:** `fmt` only.
- **Integration role:** Compile-time platform split so callers can link package on unsupported OSes while receiving runtime errors if SHM path is invoked.
- **Risks/quirks:** API drift appears present: `RetrieveLock(_ string)` signature conflicts with `Manager` (`uint32`), and `AllocateAndRetrieveLock` is missing entirely; this can break interface conformance expectations and suggests the file may be stale relative to `lock.Manager`.
- **Study notes:** High-priority audit target if non-Linux builds/tests are relevant; verify against current callers and CI matrix.

