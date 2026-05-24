# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock_windows.go

Source group: `group-037557-380de635fe68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock.go`

- **Purpose:** Cross-platform public surface for raw file locking primitives (`open`, `try lock`, `lock`, `unlock+close`, emergency `close`), delegating OS-specific behavior to per-platform files.
- **Important symbols/configuration:**  
  - `type LockType byte` with `ReadLock` and `WriteLock`.  
  - `type FileHandle = fileHandle` exposes opaque handle alias.  
  - `OpenLock(path, readOnly)` chooses `os.O_RDONLY` vs `os.O_RDWR`, always with `os.O_CREATE`.  
  - `TryLockFile` vs `LockFile` differ only in nonblocking flag passed to `lockHandle`.
- **Dependencies:** Go `os` plus platform-specific helpers (`openHandle`, `lockHandle`, `unlockAndCloseHandle`, `closeHandle`).
- **Integration role:** This is the low-level lock backend used by higher-level lock wrappers (explicitly referenced in comments: `internal/staging_lockfile` and `pkg/lockfile`).
- **Risks/behavioral caveats:**  
  - API is intentionally unsafe for concurrent goroutine reuse of the same lock handle/path.  
  - `CloseHandle` warning is critical: on Unix, closing releases lock anyway; “close without unlock” is not a true semantic separation.  
  - Errors from `openHandle` are wrapped as `*os.PathError` for consistent caller handling.
- **Study notes:** Treat this package as a portability shim plus policy warnings; correctness depends heavily on OS-specific files.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock_unix.go`

- **Purpose:** Unix implementation using `fcntl` advisory byte-range locks over the entire file.
- **Important symbols/configuration:**  
  - Build tag `//go:build !windows`.  
  - `type fileHandle uintptr` stores raw fd.  
  - `openHandle` adds `unix.O_CLOEXEC`, creates with mode `0o644`.  
  - `lockHandle` maps `ReadLock`→`F_RDLCK`, otherwise `F_WRLCK`; sets `Start=0, Len=0` (whole file).  
  - Uses `F_SETLK` for nonblocking and `F_SETLKW` for blocking.
- **Dependencies:** `golang.org/x/sys/unix`, `time`.
- **Integration role:** Supplies concrete fd lifecycle and lock syscalls for shared API in `rawfilelock.go`.
- **Risks/behavioral caveats:**  
  - Blocking path retries forever on any returned error with `10ms` sleep; could mask permanent errors (`EBADF`, etc.) and spin indefinitely.  
  - `unlockAndCloseHandle` and `closeHandle` are identical (`unix.Close`); unlock is implicit via close.  
  - No explicit `F_UNLCK` syscall; depends fully on close semantics.
- **Study notes:** Locking here is advisory `fcntl` style and process-scoped semantics apply; behavior can differ from `flock` expectations.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock_windows.go`

- **Purpose:** Windows implementation using `LockFileEx`/`UnlockFileEx` with handle-based locking.
- **Important symbols/configuration:**  
  - Build tag `//go:build windows`.  
  - `type fileHandle windows.Handle`.  
  - `openHandle` adds `windows.O_CLOEXEC`, opens with `windows.S_IWRITE`.  
  - Constants `allBytes = ^uint32(0)` and `reserved = 0` lock/unlock the full file range.  
  - `LOCKFILE_EXCLUSIVE_LOCK` used for write lock; `LOCKFILE_FAIL_IMMEDIATELY` for nonblocking.
- **Dependencies:** `golang.org/x/sys/windows`.
- **Integration role:** Windows backend for the same exported API contract.
- **Risks/behavioral caveats:**  
  - Blocking lock failure path calls `panic(err)` instead of returning error; this is a sharp edge for library consumers.  
  - `UnlockFileEx` and `Close` errors are ignored in teardown.  
  - Uses an `Overlapped` struct allocation each call; straightforward but minimal error hygiene.
- **Study notes:** Unlike Unix file-close implicit unlock semantics, Windows code explicitly unlocks before close in normal path, but still tolerates teardown errors silently.

