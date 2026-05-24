# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock_windows.go

Source group: `group-035749-03b90078d10e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/podman/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock.go)
- **Purpose:** Cross-platform public surface for raw file locking primitives (open, lock, unlock/close) with explicit warnings that this is not goroutine-safe lock orchestration.
- **Important symbols/config:**
  - `LockType` enum: `ReadLock`, `WriteLock`.
  - `OpenLock(path, readOnly)` builds flags from `os.O_CREATE` + `os.O_RDONLY` or `os.O_RDWR`.
  - `TryLockFile` and `LockFile` differ only by nonblocking flag passed to platform `lockHandle`.
  - `UnlockAndCloseHandle` is the normal release path.
  - `CloseHandle` is explicitly “error-path only” due to lock-release side effects on close (especially Unix).
- **Dependencies:** `os` plus platform-specific helpers (`openHandle`, `lockHandle`, `unlockAndCloseHandle`, `closeHandle`) from per-OS files.
- **Integration role:** Thin API boundary used by higher-level lockfile layers; this package intentionally exposes OS lock semantics with minimal policy.
- **Risks:**
  - Shared `FileHandle` across goroutines can cause unintended unlocks when one close happens.
  - `OpenLock` wraps open errors into `*os.PathError`, but lock errors pass through raw from backend.
- **Study notes:** Treat this package as a primitive only; lifecycle discipline (who owns close/unlock) is the key correctness boundary.

### [sources/virtualization-containers/podman/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock_unix.go)
- **Purpose:** Unix implementation using `fcntl` advisory byte-range locks over the full file.
- **Important symbols/config:**
  - Build tag `//go:build !windows`.
  - `fileHandle` is `uintptr` (raw fd-like value).
  - `openHandle`: adds `unix.O_CLOEXEC`, opens with mode `0644`.
  - `lockHandle`: uses `unix.Flock_t{Start:0, Len:0}` (whole-file lock), `F_RDLCK`/`F_WRLCK`, and `F_SETLK` (nonblocking) vs `F_SETLKW` (blocking).
  - Blocking path loops with `10ms` sleeps after errors.
  - `unlockAndCloseHandle`/`closeHandle` both call `unix.Close`; explicit unlock syscall is not used.
- **Dependencies:** `golang.org/x/sys/unix`, `time`.
- **Integration role:** Supplies Unix lock/open/close semantics behind shared API.
- **Risks:**
  - Advisory locks require cooperating processes; they do not enforce mandatory locking.
  - Blocking loop retries on any error, which may mask non-retryable failures.
  - Close always releases lock on Unix, so “close without unlock” is not a real semantic option.
- **Study notes:** Full-file `fcntl` locking is process-associated behavior with fd lifecycle effects; compare carefully with flock-based or lockfile-based designs when debugging contention.

### [sources/virtualization-containers/podman/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock_windows.go)
- **Purpose:** Windows implementation using `LockFileEx`/`UnlockFileEx`.
- **Important symbols/config:**
  - Build tag `//go:build windows`.
  - `fileHandle` is `windows.Handle`.
  - `openHandle`: adds `windows.O_CLOEXEC`, uses `windows.Open(..., windows.S_IWRITE)`.
  - Lock range uses `allBytes = ^uint32(0)` for effectively whole-file locking.
  - Nonblocking sets `LOCKFILE_FAIL_IMMEDIATELY`; write lock sets `LOCKFILE_EXCLUSIVE_LOCK`.
  - Blocking failure path does `panic(err)` instead of returning error.
- **Dependencies:** `golang.org/x/sys/windows`.
- **Integration role:** Windows backend matching the same exported API contract as Unix.
- **Risks:**
  - `panic` on blocking lock failure is a major behavioral hazard versus Unix’s error-returning style.
  - `unlockAndCloseHandle` ignores unlock errors.
  - Lock/unlock behavior depends on Windows handle and overlap semantics; misuse can produce hard-to-diagnose process-level lock issues.
- **Study notes:** Windows path is not symmetry-equivalent to Unix due to panic behavior and explicit unlock call; cross-platform callers should assume divergent failure modes unless wrapped upstream.

