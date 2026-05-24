# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/preallocate_unsupported.go

Source group: `group-034098-ea91f0b60c4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/dir_unix.go`
- Purpose: Unix-side directory helpers for sync-related operations.
- Important symbols/config: `PrivateDirMode = 0o700`; `OpenDir(path)` uses `os.Open`.
- Dependencies: Go `os`; build tag `!windows`.
- Integration role: Shared permission/open abstraction so higher layers can open dirs portably before fsync-like flows.
- Risks: `os.Open` is read-only; behavior differs from Windows write-capable open path.
- Study notes: Compare with `dir_windows.go` to understand why directory sync requires OS-specific flags.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/dir_windows.go`
- Purpose: Windows-specific directory open path compatible with syncing.
- Important symbols/config: `PrivateDirMode = 0o777`; `OpenDir`; internal `openDir` uses `CreateFile` + `FILE_FLAG_BACKUP_SEMANTICS`.
- Dependencies: `os`, `syscall`; build tag `windows`.
- Integration role: Ensures dir handles can be acquired on Windows where plain `os.Open` semantics differ.
- Risks: Permission mode is broad (`0777`) and semantics are ACL-driven anyway; empty path returns `ERROR_FILE_NOT_FOUND`.
- Study notes: Windows directory handles need backup semantics and explicit read/write access.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/doc.go`
- Purpose: Package-level documentation anchor.
- Important symbols/config: Declares `package fileutil` intent.
- Dependencies: None beyond Go doc conventions.
- Integration role: Signals this package as shared filesystem utility layer.
- Risks: None functionally.
- Study notes: Useful orientation file only.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/filereader.go`
- Purpose: Reader wrappers that preserve file metadata access.
- Important symbols/config: `FileReader` interface (`io.Reader` + `FileInfo()`), `NewFileReader`, `FileBufReader`, `NewFileBufReader`.
- Dependencies: `bufio`, `io`, `io/fs`, `os`.
- Integration role: Lets buffered readers carry cached file info for callers needing both stream and metadata.
- Risks: `NewFileBufReader` panics if `FileInfo()` fails (“should never happen”), so caller contracts matter.
- Study notes: `FileBufReader` snapshots `FileInfo` once; later file changes are not reflected.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/fileutil.go`
- Purpose: Core file/dir utilities (existence, permissions, writable checks, cleanup helpers, zeroing tail).
- Important symbols/config: `PrivateFileMode = 0o600`; `IsDirWriteable`, `TouchDirAll`, `CreateDirAll`, `ZeroToEnd`, `CheckDirPermission`, `RemoveMatchFile`, `ListFiles`.
- Dependencies: stdlib fs/path/io; `go.uber.org/zap`; `go.etcd.io/etcd/client/pkg/v3/verify`; package funcs like `ReadDir`, `Preallocate`.
- Integration role: Foundational safety and housekeeping functions used by higher-level persistence code.
- Risks: `TouchDirAll` logs permission mismatch but does not fail; `ListFiles` ignores walk callback `err`; `CheckDirPermission` error text says “empty” when non-existent.
- Study notes: `ZeroToEnd` truncates then preallocates to preserve allocation behavior.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/lock.go`
- Purpose: Shared lock primitives/types.
- Important symbols/config: `ErrLocked`; `LockedFile` wrapper around `*os.File`.
- Dependencies: `errors`, `os`.
- Integration role: Normalizes “already locked” signal across OS-specific implementations.
- Risks: Minimal; behavior defined mostly in platform files.
- Study notes: `LockedFile` is a typed marker for lock ownership + file handle lifecycle.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/lock_flock.go`
- Purpose: Flock-based lock implementation for non-Windows/non-Plan9/non-Solaris targets.
- Important symbols/config: `flockTryLockFile` (`LOCK_EX|LOCK_NB`), `flockLockFile` (`LOCK_EX`).
- Dependencies: `os`, `syscall`, `errors`; build tag `!windows && !plan9 && !solaris`.
- Integration role: Default Unix locking backend (and Linux fallback).
- Risks: Flock behavior can vary on network filesystems; maps `EWOULDBLOCK` only.
- Study notes: Closes file on lock failure to avoid descriptor leaks.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/lock_linux.go`
- Purpose: Linux lock strategy with runtime switch to OFD locks when supported.
- Important symbols/config: `init()` probes `F_OFD_GETLK`; `TryLockFile`/`LockFile` dispatch to `linuxTryLockFile`/`linuxLockFile`; `ofdTryLockFile`, `ofdLockFile`.
- Dependencies: `syscall`, `golang.org/x/sys/unix`, stdlib.
- Integration role: Improves Linux lock correctness (especially NFS/process-reentrant edge cases) versus plain flock.
- Risks: Runtime capability probe on fd `0` may depend on environment; mixed lock styles across kernels can complicate expectations.
- Study notes: OFD locks are open-file-description scoped, avoiding some classic fcntl lock pitfalls.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/lock_plan9.go`
- Purpose: Plan9 lock emulation via exclusive mode bit and retry loop.
- Important symbols/config: `TryLockFile` uses `os.Chmod(...DMEXCL|PrivateFileMode)`; `LockFile` loops with `10ms` sleep.
- Dependencies: `os`, `syscall`, `time`.
- Integration role: Keeps lock API parity on Plan9.
- Risks: Busy-wait loop can spin indefinitely; changing mode bits as lock primitive is coarse.
- Study notes: Plan9 lacks the same file-lock primitives as Unix/Windows, so semantics are approximate.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/lock_solaris.go`
- Purpose: Solaris locking via `fcntl` record locks.
- Important symbols/config: `TryLockFile` with `F_SETLK`; `LockFile` with `F_SETLKW`; `F_WRLCK` whole-file lock (`Len=0`).
- Dependencies: `os`, `syscall`; build tag `solaris`.
- Integration role: Solaris-specific backend behind common lock API.
- Risks: Error mapping only translates `EAGAIN` to `ErrLocked`; other lock-contention variants may surface raw.
- Study notes: Uses advisory record locking rather than flock.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/lock_unix.go`
- Purpose: Generic Unix shim routing to flock backend for non-Linux Unix.
- Important symbols/config: `TryLockFile`/`LockFile` delegate to `flock*`.
- Dependencies: `os`; build tag `!windows && !plan9 && !solaris && !linux`.
- Integration role: Keeps exported API stable while selecting OS backend via build tags.
- Risks: Inherits flock limitations.
- Study notes: Pure dispatch layer; no independent lock logic.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/lock_windows.go`
- Purpose: Windows file locking using `LockFileEx`.
- Important symbols/config: `TryLockFile`, `LockFile`, `open`, `lockFile`; local `errLocked` string-matching helper.
- Dependencies: `os`, `syscall`, `golang.org/x/sys/windows`, `errors`, `fmt`.
- Integration role: Windows backend for shared lock contract (`ErrLocked`).
- Risks: `open` supports only a narrow flag set and may panic on unsupported flags; one branch treats non-`ERROR_LOCK_VIOLATION` errors specially, potentially masking lock states.
- Study notes: Uses shared read/write/delete open sharing to avoid over-restrictive handle conflicts.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/preallocate.go`
- Purpose: OS-abstracted preallocation entry points and generic truncate-based extender.
- Important symbols/config: `Preallocate(f,size,extendFile)`; `preallocExtendTrunc`.
- Dependencies: `io`, `os`; platform-specific `preallocExtend`/`preallocFixed`.
- Integration role: Lets storage code reserve disk space with graceful degradation by platform/filesystem.
- Risks: `preallocExtendTrunc` temporarily changes file size and seek positions; concurrent writers could observe transitions.
- Study notes: Zero-size requests are explicitly no-op to avoid `EINVAL`.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/preallocate_darwin.go`
- Purpose: Darwin preallocation via `F_PREALLOCATE` and fallback checks.
- Important symbols/config: `preallocFixed` uses `unix.Fstore_t`; `preallocExtend` then `preallocExtendTrunc`.
- Dependencies: `golang.org/x/sys/unix`, `syscall`, `os`, `errors`; build tag `darwin`.
- Integration role: Provides stronger allocation on APFS/HFS while tolerating unsupported cases.
- Risks: Fallback logic depends on stat block accounting heuristics; ignores `Fstat` errors in snippet path.
- Study notes: Treats `ENOTSUP` as non-fatal to preserve portability.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/preallocate_unix.go`
- Purpose: Linux fallocate-based preallocation.
- Important symbols/config: `preallocExtend` mode `0`; `preallocFixed` mode `1` (`KEEP_SIZE`); ENOTSUP/EINTR handling.
- Dependencies: `syscall`, `errors`, `os`; build tag `linux`.
- Integration role: Fast-path for Linux filesystems with syscall support.
- Risks: `EINTR` on extend silently falls back to truncate strategy; fixed prealloc ignores unsupported FS by design.
- Study notes: Clear split between “extend visible size” and “reserve blocks without size growth.”

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/preallocate_unsupported.go`
- Purpose: Fallback implementation for non-Linux/non-Darwin platforms.
- Important symbols/config: `preallocExtend` delegates to truncate strategy; `preallocFixed` no-op.
- Dependencies: `os`; build tag `!linux && !darwin`.
- Integration role: Keeps API behavior predictable where preallocation syscalls are absent.
- Risks: No true fixed-size reservation; can reduce durability/perf guarantees expected by callers.
- Study notes: Intentional graceful degradation.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/purge.go`
- Purpose: Periodic background purging of oldest files matching suffix, with optional lock use and done notification.
- Important symbols/config: `PurgeFile`, `PurgeFileWithDoneNotify`, `PurgeFileWithoutFlock`, internal `purgeFile`, `readDirWithSuffix`.
- Dependencies: `os`, `filepath`, `strings`, `time`, `zap`; package `ReadDir`, `TryLockFile`, `PrivateFileMode`.
- Integration role: Retention control utility for rolling files (logs/WAL-like artifacts) in long-running processes.
- Risks: Uses lexicographic filename ordering as age proxy; can block purging when first lock attempt fails; goroutine lifetime tied to `stop` channel discipline.
- Study notes: Emits errors via buffered `errC` and exits on first hard error.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/read_dir.go`
- Purpose: Sorted directory listing with optional extension filter.
- Important symbols/config: `ReadDirOp`, `ReadDirOption`, `WithExt`, `ReadDir`.
- Dependencies: `os`, `sort`, `filepath`.
- Integration role: Common primitive used by purge/dir-empty/create checks and other file scans.
- Risks: Reads all names into memory (`Readdirnames(-1)`); filtering allocates new slice.
- Study notes: Option pattern is minimal and extensible for future filters.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/sync.go`
- Purpose: Default sync wrappers for platforms other than Linux/Darwin.
- Important symbols/config: `Fsync` and `Fdatasync` both call `f.Sync()`.
- Dependencies: `os`; build tag `!linux && !darwin`.
- Integration role: Cross-platform API surface with conservative behavior.
- Risks: No metadata/data-only distinction; may be slower than native fdatasync equivalents.
- Study notes: This is the portability baseline.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/sync_darwin.go`
- Purpose: Darwin durability sync using `F_FULLFSYNC`.
- Important symbols/config: `Fsync` calls `unix.FcntlInt(...F_FULLFSYNC...)`; `Fdatasync` aliases `Fsync`.
- Dependencies: `os`, `golang.org/x/sys/unix`; build tag `darwin`.
- Integration role: Enforces stronger persistence semantics than plain `fsync` on macOS.
- Risks: Higher latency due to full hardware flush semantics.
- Study notes: Explicitly designed to avoid reordered/pending drive-cache writes.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/fileutil/sync_linux.go`
- Purpose: Linux sync wrappers using native fdatasync optimization.
- Important symbols/config: `Fsync` -> `f.Sync()`; `Fdatasync` -> `syscall.Fdatasync`.
- Dependencies: `os`, `syscall`; build tag `linux`.
- Integration role: Lets callers choose full vs data-only flush paths for performance/durability tradeoffs.
- Risks: `syscall` package is low-level; behavior depends on filesystem/journal mode.
- Study notes: Distinguishing `Fdatasync` is important for WAL-heavy workloads.

