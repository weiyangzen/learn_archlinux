# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/lockfile/lockfile_windows.go

Source group: `group-037578-7fd73f8e01a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/lockfile/lastwrite.go`

- **Purpose:** Defines `LastWrite`, an opaque, value-like token representing the lock file’s current “last writer” state, so callers can detect state changes across lock holders/processes.
- **Important symbols/config:**
  - `type LastWrite { state []byte }` stores serialized lock-file bytes.
  - `const lastWriterIDSize = 64` fixes token length for compatibility.
  - `newLastWrite()` builds token from `UnixNano`, PID, atomic counter, and cryptographic random bytes.
  - `serialize()`, `equals()`, `newLastWriteFromData()` are internal conversion/compare helpers.
- **Dependencies:** `crypto/rand`, `encoding/binary`, `sync/atomic`, `time`, `os`, `bytes`.
- **Integration role:** Token format is the shared contract used by platform-specific `GetLastWrite`/`RecordWrite` and by `ModifiedSince` comparisons in `LockFile`.
- **Risks:**
  - Heavy panic behavior for misuse (`nil` state, RNG failure).
  - `state` slices are not defensively copied; aliasing/mutation by internal callers could corrupt comparison semantics.
- **Study notes:** Treat `LastWrite` as immutable capability data only from lockfile APIs; do not construct or alter manually.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/lockfile/lockfile.go`

- **Purpose:** Core cross-platform lock manager (`LockFile`) with reentrant in-process coordination plus underlying OS file-lock integration via `rawfilelock`.
- **Important symbols/config:**
  - `LockFile` fields: immutable identity (`file`, `ro`) + mutable state (`counter`, `lockType`, `locked`, `fd`, cached `lw`).
  - Global singleton map `lockFiles` keyed by absolute path enforces one `*LockFile` per process/path.
  - `GetLockFile`/`GetROLockFile` constructors; deprecated `Locker` compatibility interface remains.
  - `Lock`/`RLock`/`TryLock`/`TryRLock` and `Unlock` implement reentrant semantics with `counter`.
  - `ModifiedSince(previous LastWrite)` and `RecordWrite`-based flow are the preferred change-detection path.
- **Dependencies:** `go.podman.io/storage/internal/rawfilelock`, plus stdlib `sync`, `filepath`, `os`, `time`, `fmt`.
- **Integration role:** Central API used by higher storage layers to serialize read/write operations and invalidate/reload cached state when lock metadata changes.
- **Risks:**
  - API misuse is fail-fast via panics (unlock imbalance, wrong lock mode, lockless assertions).
  - Process-global map has no eviction; long-lived processes with many unique lock paths may accumulate entries.
  - `openLock` recurses on missing directories; practically bounded, but still recursive retry logic.
  - `Try*` methods return generic “resource temporarily unavailable” for local mutex contention and lock contention alike.
- **Study notes:** The two-level locking (`rwMutex` + `stateMutex`) separates goroutine coordination from lock-state mutation; `counter==0` gates expensive OS lock syscalls.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/lockfile/lockfile_unix.go`

- **Purpose:** Unix implementation of lock metadata I/O and mtime-based touch checks.
- **Important symbols/config:**
  - Build tag `//go:build !windows`.
  - `GetLastWrite()` uses `unix.Pread(fd, ..., 0)` to read token at offset 0 (handles short/zero-length reads).
  - `RecordWrite()` uses `unix.Pwrite(fd, ..., 0)` and validates full write.
  - `TouchedSince()` uses `system.Fstat(fd).Mtim()` for timestamp comparison.
- **Dependencies:** `golang.org/x/sys/unix`, `go.podman.io/storage/pkg/system`, `time`.
- **Integration role:** Supplies platform-specific implementations called by generic `LockFile` logic (`ModifiedSince`, `Touch`/`RecordWrite` workflows).
- **Risks:**
  - Any read/write/fstat error propagates (or yields conservative `true` in `TouchedSince`), potentially forcing reload/failure paths.
  - Full-write check maps short write to `ENOSPC`; callers must handle as indeterminate last-write state.
- **Study notes:** Offset-0 pread/pwrite avoids dependence on mutable file cursor state and is robust for shared descriptors.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/lockfile/lockfile_windows.go`

- **Purpose:** Windows implementation of lock metadata I/O and touch detection.
- **Important symbols/config:**
  - Build tag `//go:build windows`.
  - `GetLastWrite()` uses `windows.ReadFile` with `Overlapped`; accepts `ERROR_HANDLE_EOF` as valid empty-state read.
  - `RecordWrite()` uses `windows.WriteFile` and checks full-byte count.
  - `TouchedSince()` uses `os.Stat(l.file).ModTime()`.
  - Constants `reserved`, `allBytes` are defined here but not used in this file.
- **Dependencies:** `golang.org/x/sys/windows`, `os`, `time`.
- **Integration role:** Windows counterpart to Unix lock metadata handling, preserving the same `LastWrite` contract and caller behavior.
- **Risks:**
  - Conservative `TouchedSince` behavior (`true` on stat error) can trigger extra reloads.
  - Write/read failures leave caller in “indeterminate token” path per API contract.
  - Unused constants may indicate leftover or shared-pattern scaffolding; worth checking for drift.
- **Study notes:** Platform split is clean: higher-level synchronization logic stays in `lockfile.go`, while OS-specific byte I/O semantics are isolated here.

