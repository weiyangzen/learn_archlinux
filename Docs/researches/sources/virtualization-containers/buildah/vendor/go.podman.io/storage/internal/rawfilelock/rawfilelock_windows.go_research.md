# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock_windows.go

Source group: `group-028020-c7f3fc316f50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock.go`

- **Purpose**
  - OS-agnostic public surface for low-level file locking primitives.
  - Exposes lock open/try-lock/block-lock/unlock-close/close operations while deferring implementation to platform files.

- **Important symbols / configuration**
  - `LockType` (`ReadLock`, `WriteLock`): maps shared vs exclusive semantics.
  - `type FileHandle = fileHandle`: re-exports platform-specific handle type behind one API.
  - `OpenLock(path, readOnly)`:
    - Uses `os.O_CREATE` plus `O_RDONLY` or `O_RDWR`.
    - Wraps open failures in `*os.PathError` (`Op: "open"`).
  - `TryLockFile` vs `LockFile`: both call `lockHandle`, toggling nonblocking behavior.
  - `UnlockAndCloseHandle` is the normal release path.
  - `CloseHandle` is explicitly “error-path only” due lock-release side effects (especially Unix).

- **Dependencies**
  - Standard `os` package plus platform glue (`openHandle`, `lockHandle`, etc.) from `rawfilelock_unix.go` / `rawfilelock_windows.go`.

- **Integration role**
  - Serves as the unsafe primitive layer for higher-level lock managers (explicitly referenced in comments: `internal/staging_lockfile`, `pkg/lockfile`).

- **Risks**
  - API warns that shared handle usage across goroutines is unsafe because closing the handle drops the lock.
  - `CloseHandle` can silently violate caller lock-state assumptions.

- **Study notes**
  - Treat this package as internal primitive only; verify all call sites use higher-level lock wrappers unless in tightly controlled code.

---

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock_unix.go`

- **Purpose**
  - Unix implementation (`//go:build !windows`) of file-handle open/lock/close.

- **Important symbols / configuration**
  - `type fileHandle uintptr`: raw fd carrier.
  - `openHandle`:
    - Adds `unix.O_CLOEXEC`.
    - Calls `unix.Open(path, mode, 0o644)`.
  - `lockHandle`:
    - Uses `unix.Flock_t` with whole-file range (`Start=0`, `Len=0`, `Whence=SEEK_SET`).
    - `ReadLock` -> `F_RDLCK`; otherwise `F_WRLCK`.
    - Nonblocking: `F_SETLK`; blocking: `F_SETLKW`.
    - Retries in a loop for blocking path with `time.Sleep(10ms)` on any non-nil error.
  - `unlockAndCloseHandle` and `closeHandle` both just `unix.Close(int(fd))` (no explicit unlock syscall).

- **Dependencies**
  - `golang.org/x/sys/unix`, `time`.

- **Integration role**
  - Provides POSIX/Unix lock semantics backing the common API.
  - Relies on fd-close behavior to release locks.

- **Risks**
  - Blocking loop retries on **all** errors, not just interrupt/retry-class errors; could spin forever on permanent errors (e.g., bad fd), with 10ms sleep.
  - No explicit unlock before close; behavior depends on Unix fd semantics (expected, but subtle for readers).

- **Study notes**
  - Check callers for fd lifecycle correctness; invalid-handle errors in `LockFile` may become hard-to-diagnose waits.
  - If auditing robustness, evaluate whether retry should gate on specific errno values.

---

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/internal/rawfilelock/rawfilelock_windows.go`

- **Purpose**
  - Windows implementation (`//go:build windows`) of open/lock/unlock/close primitives.

- **Important symbols / configuration**
  - `type fileHandle windows.Handle`.
  - Constants:
    - `allBytes = ^uint32(0)` locks/unlocks full file span via max range.
    - `reserved = 0` for API compatibility fields.
  - `openHandle`:
    - Adds `windows.O_CLOEXEC`.
    - Calls `windows.Open(path, mode, windows.S_IWRITE)`.
  - `lockHandle`:
    - Exclusive for write lock via `LOCKFILE_EXCLUSIVE_LOCK`.
    - Nonblocking adds `LOCKFILE_FAIL_IMMEDIATELY`.
    - Calls `windows.LockFileEx(...)` with `Overlapped`.
    - On error: returns error only in nonblocking mode; in blocking mode it `panic`s.
  - `unlockAndCloseHandle`:
    - Calls `UnlockFileEx` then `closeHandle`.
    - Ignores unlock error return.
  - `closeHandle`: `windows.Close`.

- **Dependencies**
  - `golang.org/x/sys/windows`.

- **Integration role**
  - Mirrors Unix API contract while adopting Windows lock APIs and handle model.

- **Risks**
  - Blocking lock path panics on failure instead of returning error; this is a sharp failure mode in library code.
  - Unlock errors are discarded in `unlockAndCloseHandle`, potentially hiding state issues.
  - Cross-platform behavior mismatch (Unix retries/returns vs Windows panic) can produce divergent failure handling.

- **Study notes**
  - When reviewing higher-level wrappers, confirm they never rely on uniform error semantics across OSes for blocking lock acquisition.

