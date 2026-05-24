# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/lockfile/lockfile_windows.go

Source group: `group-035770-78cbab40e972`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/lockfile/lastwrite.go`

- **Purpose**
  - Defines `LastWrite`, an opaque value used to detect whether lock-protected state changed since a prior observation.
  - Provides creation, serialization, equality, and deserialization helpers for this change token.

- **Important symbols / configuration**
  - `type LastWrite { state []byte }`: value-semantic wrapper over raw bytes.
  - `const lastWriterIDSize = 64`: fixed token size; compatibility-sensitive.
  - `newLastWrite()`: builds a 64-byte ID from `UnixNano`, process-local atomic counter, PID, and crypto-random padding.
  - `serialize()`, `equals()`, `newLastWriteFromData()`: all panic on uninitialized/nil misuse.

- **Dependencies**
  - Standard library: `crypto/rand`, `encoding/binary`, `sync/atomic`, `time`, `os`, `bytes`.

- **Integration role**
  - Serves as the cross-file “version marker” for `LockFile.GetLastWrite`, `ModifiedSince`, and `RecordWrite`.
  - Acts as the shared format persisted into the lock file content.

- **Risks / edge cases**
  - Panic-heavy API for programmer errors (nil/uninitialized `LastWrite`).
  - `newLastWrite()` panics if CSPRNG fails or short-reads.
  - Fixed-size contract (`64`) is explicitly compatibility-critical.

- **Study notes**
  - Equality is byte-for-byte; no semantic decoding is needed by callers.
  - Token includes multiple entropy/uniqueness sources to avoid collisions across process namespaces and concurrent goroutines.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/lockfile/lockfile.go`

- **Purpose**
  - Core lock manager API and process-local lock object lifecycle.
  - Supports read/write locking, re-entrant counting within process, and last-write-change detection flow.

- **Important symbols / configuration**
  - `type LockFile`: fields for path/RO mode + concurrency state (`rwMutex`, `stateMutex`, `counter`, `lockType`, `locked`, `fd`, cached `lw`).
  - Global registry: `lockFiles map[string]*LockFile` guarded by `lockFilesLock`, keyed by absolute path.
  - Constructors: `GetLockFile`, `GetROLockFile`, plus deprecated interface-returning variants.
  - Lock ops: `Lock`, `RLock`, `TryLock`, `TryRLock`, `Unlock`.
  - Change tracking: `ModifiedSince(previous LastWrite)`, deprecated `Modified()`, deprecated `Touch()` (delegates to `RecordWrite`).
  - Assertions: `AssertLocked`, `AssertLockedForWriting` intentionally panic-only sanity checks.
  - `openLock()` auto-creates parent directory (`0700`) on missing path.

- **Dependencies**
  - Standard lib: `fmt`, `os`, `path/filepath`, `sync`, `time`.
  - Internal: `go.podman.io/storage/internal/rawfilelock` for OS-level lock/open/close operations.

- **Integration role**
  - Central abstraction consumed by higher-level storage code to coordinate inter/intra-process access.
  - Bridges in-process mutex discipline with OS file locks through `rawfilelock`.

- **Risks / edge cases**
  - Many misuse paths intentionally panic (unlocking unlocked lock, write lock on RO lock, corrupted counter).
  - `Unlock` relies on balanced lock/unlock calls; counter underflow treated as fatal.
  - Potential semantic confusion from deprecated methods (`Modified`, `Touch`) versus modern `ModifiedSince`/`RecordWrite`.
  - `tryLock` may fail due to either process-local mutex contention or OS lock contention with same generic error text.

- **Study notes**
  - Two-layer synchronization: `rwMutex` (goroutine-level reader/writer serialization) + `stateMutex` (state mutation safety).
  - OS lock syscall is optimized to happen only on transition `counter: 0 -> 1`; nested acquisitions are in-process only.
  - `createLockFileForPath` seeds `lw` so first legacy `Modified()` reports change for compatibility.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/lockfile/lockfile_unix.go`

- **Purpose**
  - Unix implementation of lock-file state read/write and mtime check.

- **Important symbols / configuration**
  - `GetLastWrite()`: `unix.Pread(fd, ..., offset 0)` into `lastWriterIDSize` buffer, truncates to actual bytes read.
  - `RecordWrite()`: generates `newLastWrite()`, writes with `unix.Pwrite(..., offset 0)`, enforces full write.
  - `TouchedSince(when)`: checks `system.Fstat(fd).Mtim()` against input time.

- **Dependencies**
  - `golang.org/x/sys/unix`
  - `go.podman.io/storage/pkg/system` (`Fstat` wrapper)

- **Integration role**
  - Platform-specific backend for methods declared on `LockFile` in shared file.
  - Enables `ModifiedSince`/`RecordWrite` behavior on non-Windows builds.

- **Risks / edge cases**
  - Partial reads are expected (empty/new lock file) and treated as valid state.
  - Partial write returns `ENOSPC`, which may conflate true disk-full with other short-write causes.
  - `TouchedSince` returns `true` on stat failure (fail-open to “assume changed”).

- **Study notes**
  - Uses descriptor-based stat (`Fstat`) for touched checks, consistent with active opened lock handle.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/lockfile/lockfile_windows.go`

- **Purpose**
  - Windows implementation of lock-file state read/write and touched checks.

- **Important symbols / configuration**
  - `GetLastWrite()`: `windows.ReadFile` with `Overlapped`; accepts `ERROR_HANDLE_EOF` as valid empty/partial state.
  - `RecordWrite()`: `windows.WriteFile`; requires full-length write or returns `ERROR_DISK_FULL`.
  - `TouchedSince(when)`: compares `os.Stat(l.file).ModTime()`.

- **Dependencies**
  - `golang.org/x/sys/windows`
  - Standard `os`, `time`

- **Integration role**
  - Windows counterpart to unix backend; keeps `LockFile` API behavior aligned across platforms.

- **Risks / edge cases**
  - `TouchedSince` uses path stat rather than handle stat; behavior can diverge under races/renames versus fd-based unix path.
  - Like unix, stat failure is treated as touched (`true`), favoring safety over false negatives.
  - Full-write enforcement maps short write to disk-full error.

- **Study notes**
  - Build tags cleanly separate OS-specific implementations while preserving shared higher-level semantics.

