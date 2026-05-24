# Research: sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/openat2_linux.go

Source group: `group-037097-9bdfe1efd345`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/at_linux.go`

**Purpose**
- Linux `*at(2)`/`statx` helper layer over `golang.org/x/sys/unix` using `Fd` interface instead of raw `*os.File`.
- Standardizes error wrapping (`os.PathError`) and fd-lifetime handling (`runtime.KeepAlive`).

**Important symbols / configuration**
- `prepareAt(dir, path)`: converts `Fd` to dirfd; uses `-EBADF` when `dir == nil` to avoid implicit cwd-relative resolution; builds informational full path string.
- `Openat`, `Fstatat`, `Faccessat`, `Readlinkat`: wrappers with consistent error paths and `O_CLOEXEC` for open.
- `Readlinkat`: dynamic buffer growth from 4096 to avoid truncation.
- `wantStatxMntMask = _STATX_MNT_ID_UNIQUE | unix.STATX_MNT_ID`.
- `hasStatxMountID`: memoized feature probe via `gocompat.SyncOnceValue`.
- `GetMountID`: returns mount ID via `statx`; returns `0,nil` when feature unsupported.

**Dependencies**
- `golang.org/x/sys/unix` syscalls/constants.
- `internal/gocompat` (`SyncOnceValue`).
- Go stdlib: `os`, `filepath`, `runtime`, `fmt`.

**Integration role**
- Core syscall abstraction used by secure path-walk/open logic elsewhere in `pathrs-lite`, especially for fd-relative lookup and mount-boundary checks.

**Risks**
- `prepareAt` path string is informational only; misuse as authoritative path would be unsafe.
- `GetMountID` degrades silently to `0` on unsupported kernels; callers must treat `0` as “unknown/unavailable,” not a real mount identity.
- `statx` mask check treats missing returned bits as suspicious and wraps error; behavior depends on kernel specifics.

**Study notes**
- Key security posture: avoid cwd-relative fallback by default (`-EBADF`), propagate exact syscall errors, and preserve object liveness around raw fd use.
- Understand kernel behavior of `STATX_MNT_ID` vs `STATX_MNT_ID_UNIQUE` when reading mount identity logic.

---

## `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/fd.go`

**Purpose**
- Defines minimal file-descriptor interface abstraction (`Fd`) and a no-close wrapper.

**Important symbols / configuration**
- `type Fd interface { io.Closer; Name() string; Fd() uintptr }`.
- Compile-time checks: `*os.File` and `noClose` satisfy `Fd`.
- `NopCloser(f Fd) Fd`: wraps `Fd` so `Close()` is no-op.

**Dependencies**
- `io`, `os`.

**Integration role**
- Allows APIs in this package to accept wrapped descriptors (not only `*os.File`), enabling ownership/lifecycle control patterns across path-resolution code.

**Risks**
- `NopCloser` can leak descriptors if caller assumes close semantics changed globally.
- Comment notes GC/finalizer behavior for `*os.File`; caller must handle finalizer semantics explicitly when needed.

**Study notes**
- This abstraction is intentionally narrow: enough for syscall wrappers while allowing safe wrapper composition.

---

## `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/fd_linux.go`

**Purpose**
- Linux fd utility wrappers: dup, stat, filesystem stat, and “dead inode” detection.

**Important symbols / configuration**
- `DupWithName(fd, name)`: `fcntl(F_DUPFD_CLOEXEC)` duplicate with custom `os.File` name.
- `Dup(fd)`: duplicate preserving original name.
- `Fstat`, `Fstatfs`: `Fd`-based wrappers returning `os.PathError` on failure.
- `IsDeadInode(file)`: checks `stat.Nlink == 0`; returns `internal.ErrDeletedInode` or `internal.ErrInvalidDirectory` (for unlinked dirs).

**Dependencies**
- `golang.org/x/sys/unix`.
- `pathrs-lite/internal` for sentinel errors.
- stdlib `os`, `fmt`, `runtime`.

**Integration role**
- Supports secure traversal correctness checks (detecting raced-away/unlinked targets) and descriptor management.

**Risks**
- `Nlink==0` policy is conservative; may reject edge cases intentionally to avoid confused `/proc`/path states during attack/race.
- `DupWithName` renames display name only; does not affect kernel object identity (important for debugging assumptions).

**Study notes**
- Dead-inode handling is a security hardening path against TOCTOU-style directory deletion races.

---

## `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/mount_linux.go`

**Purpose**
- Linux mount API wrappers (`fsopen`, `fsmount`, `open_tree`) over `Fd`.

**Important symbols / configuration**
- `Fsopen(fsName, flags)`: forces `FSOPEN_CLOEXEC`.
- `Fsmount(ctx, flags, mountAttrs)`: forces `FSMOUNT_CLOEXEC`.
- `OpenTree(dir, path, flags)`: fd-relative open tree; forces `OPEN_TREE_CLOEXEC`; uses `prepareAt`.

**Dependencies**
- `golang.org/x/sys/unix`, `os`, `runtime`.

**Integration role**
- Enables mount-tree and fs-context operations needed by advanced container/filesystem handling without leaking descriptors.

**Risks**
- Requires kernel support for newer mount APIs; failures surface as syscall errors.
- As with other wrappers, returned names are informational and may not be canonicalized.

**Study notes**
- Consistent CLOEXEC enforcement across mount-related syscalls is a clear anti-leak design choice.

---

## `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/openat2_linux.go`

**Purpose**
- `openat2(2)` wrapper with bounded retry strategy for scoped path-resolution transient failures.

**Important symbols / configuration**
- `scopedLookupShouldRetry(how, err)`: retries only when `RESOLVE_IN_ROOT`/`RESOLVE_BENEATH` and error is `EAGAIN` or `EXDEV`.
- `scopedLookupMaxRetries = 128`: anti-infinite-loop bound.
- `var Openat2 = func(...)`: variable (not fixed function) to permit test injection/failure forcing.
- Wrapper always applies `O_CLOEXEC`.

**Dependencies**
- `golang.org/x/sys/unix`, `errors`, `os`, `runtime`.

**Integration role**
- Critical for secure scoped lookups in hostile/racy filesystem environments; encapsulates kernel-documented transient behavior.

**Risks**
- Retry loop can still add latency under active churn/attack (bounded by 128 attempts).
- Mutating `how.Flags` in place means caller-visible side effect (`O_CLOEXEC` added); relevant if `how` struct is reused.

**Study notes**
- `EAGAIN`/`EXDEV` handling here is a security/usability tradeoff: tolerate transient kernel race signals while preventing unbounded spin.

