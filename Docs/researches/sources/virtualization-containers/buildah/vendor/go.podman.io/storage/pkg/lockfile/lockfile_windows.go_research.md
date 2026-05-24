# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/lockfile/lockfile_windows.go

Source group: `group-028041-5252204a8841`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/lockfile/lastwrite.go`

**Purpose**
Implements `LastWrite`, an opaque per-write marker stored in the lock file to detect whether protected state changed since a caller’s last observation.

**Important symbols / configuration**
- `type LastWrite { state []byte }`: value-semantic wrapper over serialized marker bytes.
- `newLastWrite()`: builds a 64-byte ID from timestamp (`UnixNano`), process-local atomic counter, PID, and cryptographic random bytes.
- `lastWriterIDSize = 64`: fixed wire size for compatibility with other versions.
- `serialize()`, `equals()`, `newLastWriteFromData()`: lifecycle/compare helpers with panic-on-misuse checks.

**Dependencies**
- `crypto/rand` for entropy.
- `encoding/binary` for deterministic byte layout.
- `sync/atomic`, `os`, `time`, `bytes`.

**Integration role**
Used by `LockFile.RecordWrite` (write new marker) and `LockFile.GetLastWrite`/`ModifiedSince` (read+compare marker). This is the change-detection primitive for consumers that cache lock-protected state.

**Risks**
- Panic-based API misuse handling (`nil` state, failed random read) can crash callers.
- `newLastWriteFromData` stores provided slice directly; aliasing/mutation by caller would violate opacity assumptions.
- Equality is bytewise; any cross-version format drift would break change detection (mitigated by fixed size/commented compatibility intent).

**Study notes**
- The ID design mixes determinism + randomness for cross-process uniqueness and backward-size stability.
- Treat `LastWrite` as immutable token; callers should only store/pass values returned by lock APIs.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/lockfile/lockfile.go`

**Purpose**
Core cross-platform lock manager: per-path `LockFile` instances, in-process reentrancy, read/write lock modes, and change-tracking hooks (`ModifiedSince`, `RecordWrite` via platform files).

**Important symbols / configuration**
- `LockFile` fields:
- Stable config: `file`, `ro`.
- Synchronization/state: `rwMutex`, `stateMutex`, `counter`, `lockType`, `locked`, `fd`, cached `lw`.
- Global registry: `lockFiles map[string]*LockFile` keyed by absolute path, guarded by `lockFilesLock`.
- Public constructors: `GetLockFile`, `GetROLockFile` (+ deprecated `Get*Lockfile`).
- Lock operations: `Lock`, `RLock`, `TryLock`, `TryRLock`, `Unlock`.
- Assertions: `AssertLocked`, `AssertLockedForWriting` (panic-only sanity checks).
- Change tracking: `ModifiedSince` (preferred), `Modified`/`Touch` (deprecated wrappers).
- `openLock`: opens lock path; auto-creates parent dir on `ENOENT` with mode `0700`.
- `createLockFileForPath`: validates openability, sets initial `lw = newLastWrite()` so first deprecated `Modified()` reports changed.

**Dependencies**
- `go.podman.io/storage/internal/rawfilelock`: actual OS-level lock/open/close primitives.
- `os`, `filepath`, `sync`, `time`, `fmt`.

**Integration role**
Acts as adapter between callers needing safe concurrent state access and OS/file-lock backend. Provides both inter-process lock behavior (via `rawfilelock`) and in-process correctness/reentrancy (mutexes + counter).

**Risks**
- Heavy use of panics for contract violations and some lock/open failures; unsuitable for untrusted callers unless recovered.
- `Unlock` assumes strict lock/unlock pairing; counter corruption triggers panic.
- `getLockfile` caches by abs path and lock mode; mode mismatch yields errors and may surprise callers sharing same path with different expectations.
- `openLock` recursion on repeated `ENOENT` can loop if parent creation races/fails repeatedly.
- `Modified` semantics are stateful on shared `*LockFile` object; deprecated because first-call behavior can be misleading.

**Study notes**
- Two-layer synchronization is key: `rwMutex` serializes lock mode acquisition locally, `stateMutex` protects internal bookkeeping.
- Syscall lock/unlock is optimized to transition points (`counter == 0` / `counter -> 0`) to avoid redundant kernel calls.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/lockfile/lockfile_unix.go`

**Purpose**
Unix-specific `LockFile` operations for persisting/readback of `LastWrite` and mtime-based touch checks.

**Important symbols / configuration**
- Build tag: `//go:build !windows`.
- `GetLastWrite()`: `unix.Pread(fd, ..., 0)` reads up to `lastWriterIDSize`; partial read allowed (empty/short file valid).
- `RecordWrite()`: `unix.Pwrite(fd, lockContents, 0)` writes full marker; short write mapped to `unix.ENOSPC`.
- `TouchedSince(when)`: uses `system.Fstat(fd).Mtim()` and compares against `when`.

**Dependencies**
- `golang.org/x/sys/unix` for positional I/O and errno.
- `go.podman.io/storage/pkg/system` for `Fstat`.
- `time`.

**Integration role**
Provides concrete backend for abstract lockfile change marker methods invoked from shared logic in `lockfile.go`.

**Risks**
- `TouchedSince` returns `true` on `Fstat` failure (fail-open “assume touched”), which can cause conservative invalidation/noise.
- Time comparison truncates to seconds (`time.Unix(mtim.Unix())`), potentially losing sub-second precision.
- Correctness depends on caller holding lock; enforced by assert panics.

**Study notes**
- Positional I/O avoids shared file offset races.
- Partial-read handling is intentional for freshly created zero-length lock files.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/lockfile/lockfile_windows.go`

**Purpose**
Windows-specific counterpart to Unix file marker read/write and touch-time checks.

**Important symbols / configuration**
- Build tag: `//go:build windows`.
- Constants: `reserved`, `allBytes` (defined but unused in this file; likely lock-range helpers elsewhere in package/platform code).
- `GetLastWrite()`: `windows.ReadFile` with `Overlapped`; tolerates `ERROR_HANDLE_EOF`; handles partial read.
- `RecordWrite()`: `windows.WriteFile`; short write mapped to `windows.ERROR_DISK_FULL`.
- `TouchedSince(when)`: checks `os.Stat(l.file).ModTime()`.

**Dependencies**
- `golang.org/x/sys/windows`.
- `os`, `time`.

**Integration role**
Platform implementation backing shared `LockFile` APIs; keeps marker semantics aligned with Unix behavior.

**Risks**
- Uses file path stat for touch checks (not fd stat), so behavior can be affected by path-level races/replacement scenarios.
- As on Unix, assert-based preconditions panic if caller violates lock ownership requirements.
- Conservative error behavior in `TouchedSince` (`true` on stat error) may trigger extra reloads.

**Study notes**
- API parity with Unix is deliberate: same `LastWrite` size/partial-read semantics, platform-specific error mapping for short writes.


