# Research: sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/openat2_linux.go

Source group: `group-037279-272352f5939a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/at_linux.go`
- **Purpose:** Linux `*at(2)` helpers around `openat`, `fstatat`, `faccessat`, `readlinkat`, and `statx` mount-ID lookup, all adapted to the package’s `Fd` interface.
- **Important symbols/configuration:** `prepareAt` (maps `Fd`+path to `dirfd` plus informational path), `Openat`, `Fstatat`, `Faccessat`, `Readlinkat`, `GetMountID`; `_STATX_MNT_ID_UNIQUE`, `wantStatxMntMask`, `hasStatxMountID` (`SyncOnceValue` feature probe); Linux-only build tag.
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `filepath`, `runtime`, `fmt`, internal `gocompat`.
- **Integration role:** Core syscall bridge for secure path-walk logic in `pathrs-lite`; enforces `O_CLOEXEC`, wraps errors as `os.PathError`, and avoids cwd-relative behavior by using invalid `dirfd` (`-EBADF`) when no base dir is provided.
- **Risks:** `GetMountID` returns `0,nil` when unsupported (callers must treat as “unknown” not “same mount”); retry-free wrappers can surface transient kernel errors directly; informational path is not safe for real FS ops by design.
- **Study notes:** `runtime.KeepAlive(dir)` is used consistently to prevent premature finalization during syscall use; `Readlinkat` grows buffer until non-truncated result.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/fd.go`
- **Purpose:** Defines a minimal file-descriptor abstraction (`Fd`) compatible with `*os.File`, plus a no-op closer wrapper.
- **Important symbols/configuration:** `type Fd interface { Close(); Name(); Fd() }`, `noClose`, `NopCloser`; compile-time assertions for `*os.File` and `noClose`.
- **Dependencies:** `io`, `os`.
- **Integration role:** Lets higher-level secure-join code accept wrapped descriptors (including wrappers that suppress close behavior) without hard-coding `*os.File`.
- **Risks:** `NopCloser` only masks explicit `Close`; comment notes GC/finalizer behavior may still close underlying files unless caller handles finalizers.
- **Study notes:** Interface intentionally mirrors only the subset needed by internal syscall wrappers.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/fd_linux.go`
- **Purpose:** Linux fd utilities for duplication and stat-style inspection, including dead-inode detection.
- **Important symbols/configuration:** `DupWithName`, `Dup`, `Fstat`, `Fstatfs`, `IsDeadInode`; uses `F_DUPFD_CLOEXEC`.
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `runtime`, `fmt`, internal error package `internal`.
- **Integration role:** Supplies safer fd lifecycle/metadata helpers used by secure path traversal and integrity checks.
- **Risks:** `IsDeadInode` treats `Nlink==0` as hostile/racy state and errors; behavior depends on kernel link-count semantics and can fail on unusual filesystems.
- **Study notes:** Error typing distinguishes deleted inode vs invalid directory (`internal.ErrDeletedInode` / `internal.ErrInvalidDirectory`).

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/mount_linux.go`
- **Purpose:** Linux mount API wrappers for `fsopen`, `fsmount`, and `open_tree`.
- **Important symbols/configuration:** `Fsopen`, `Fsmount`, `OpenTree`; always ORs `*_CLOEXEC` flags.
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `runtime`.
- **Integration role:** Provides fd-centric access to newer mount syscalls, likely supporting mount-safe path resolution and mount topology operations in surrounding code.
- **Risks:** Kernel feature availability varies; wrappers propagate syscall errors directly, so callers must handle `ENOSYS`/`EINVAL`/permission failures.
- **Study notes:** `OpenTree` reuses `prepareAt`, so relative path semantics match other `*at` wrappers.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/openat2_linux.go`
- **Purpose:** `openat2` wrapper with bounded retry logic for scoped resolution races.
- **Important symbols/configuration:** `scopedLookupShouldRetry`, `scopedLookupMaxRetries=128`, `Openat2` (variable function for test injection), retry on `EAGAIN`/`EXDEV` only when `RESOLVE_IN_ROOT` or `RESOLVE_BENEATH` is set; enforces `O_CLOEXEC`.
- **Dependencies:** `golang.org/x/sys/unix`, `errors`, `os`, `runtime`.
- **Integration role:** Critical secure-open path entrypoint when using `openat2` resolution constraints; hardens against transient rename/mount race outcomes.
- **Risks:** Possible repeated retries under attack/race pressure (bounded but non-trivial); mutates `how.Flags` in place (callers reusing struct should be aware).
- **Study notes:** Returning `os.PathError` keeps failure reporting aligned with other fd wrappers; making `Openat2` a variable enables deterministic failure-path testing.

