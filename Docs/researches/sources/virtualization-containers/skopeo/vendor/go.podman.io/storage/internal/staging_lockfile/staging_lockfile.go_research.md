# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/staging_lockfile/staging_lockfile.go

Source group: `group-037558-5e98290944b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/staging_lockfile/staging_lockfile.go`

### Purpose
Implements a process-local + cross-process staging lock abstraction around filesystem lock files. It prevents duplicate lock ownership inside one process and uses OS-level file locks for inter-process coordination. Lifecycle is explicit: acquire via `CreateAndLock`/`TryLockPath`, then release via `UnlockAndDelete`.

### Important symbols and configuration
- `type StagingLockFile`
  - Fields: `file` (absolute lockfile path; empty means invalid/unlocked), `fd` (`rawfilelock.FileHandle`).
  - Invariant: instances are tracked in a global map only while lock is held by this process.
- `var stagingLockFiles map[string]*StagingLockFile`
  - Global registry keyed by absolute path to prevent same-process duplicate lock acquisition.
- `var stagingLockFileLock sync.Mutex`
  - Guards map and lock/unlock critical sections.
- `const maxRetries = 1000`
  - Retry ceiling in `CreateAndLock` when newly created temp file cannot be locked.
- `tryAcquireLockForFile(path string)`
  - Normalizes to absolute path, enforces in-process uniqueness, opens lockfile handle, tries write lock.
- `(*StagingLockFile).UnlockAndDelete()`
  - Panics on double unlock (`l.file == ""`), deletes lock file (ignoring not-exist), then unlocks/closes handle and invalidates object.
- `CreateAndLock(dir, pattern)`
  - Creates temp file then attempts lock; retries up to `maxRetries`.
- `TryLockPath(path)`
  - Direct path-based acquisition wrapper.

### Dependencies
- Standard library: `fmt`, `os`, `filepath`, `sync`.
- Internal dependency: `go.podman.io/storage/internal/rawfilelock` for `OpenLock`, `TryLockFile`, `UnlockAndCloseHandle`, `CloseHandle`, `WriteLock`.

### Integration role
Used by storage/staging workflows that need temporary lockfiles to serialize operations on staging resources. The returned lockfile name from `CreateAndLock` is intended as a derivation anchor for associated resource names. This is vendored under Skopeo’s Podman storage stack, so it supports container image/storage concurrency safety.

### Risks / edge cases
- `CreateAndLock` likely leaks temp files on failed lock attempts (`continue` path does not remove prior temp file).
- `file.Close()` return value is ignored.
- Double `UnlockAndDelete` panics; caller misuse can crash goroutine/process depending recovery strategy.
- Global mutex serializes all lock/unlock attempts in-process; simple and safe but may reduce concurrency under heavy contention.
- Error string “with other thread” is imprecise in Go (goroutine vs thread).

### Study notes
- Design intentionally separates:
  - in-process ownership tracking (`stagingLockFiles` + mutex),
  - cross-process exclusion (`rawfilelock` write lock).
- Defer ordering in `UnlockAndDelete` is deliberate: unlock/close happens while global mutex is still held, preserving stated invariant.
- Absolute-path normalization prevents duplicate registrations of equivalent relative paths.

