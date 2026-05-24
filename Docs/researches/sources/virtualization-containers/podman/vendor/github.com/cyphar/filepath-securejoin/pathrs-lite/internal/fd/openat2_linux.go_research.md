# Research: sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/openat2_linux.go

Source group: `group-035203-7b90ccce3b72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/at_linux.go`
- **Purpose:** Linux-only wrappers for `*at(2)`-style syscalls (`openat`, `fstatat`, `faccessat`, `readlinkat`, `statx` mount-id query) using the package’s `Fd` abstraction.
- **Important symbols/configuration:**
  - `prepareAt(dir, path)` maps `Fd` to dirfd and builds an informational path string; uses `-EBADF` when `dir == nil` to avoid implicit cwd-relative operations.
  - `Openat`, `Fstatat`, `Faccessat`, `Readlinkat` wrap unix syscalls and normalize errors as `os.PathError`.
  - `Readlinkat` dynamically grows buffer until not truncated.
  - `_STATX_MNT_ID_UNIQUE`, `wantStatxMntMask`, `hasStatxMountID` gate optional mount-ID support.
  - `GetMountID` returns `0,nil` when unsupported; otherwise requires `STATX_MNT_ID*` bits present.
- **Dependencies:** `golang.org/x/sys/unix`, `runtime.KeepAlive`, `filepath`, `gocompat.SyncOnceValue`.
- **Integration role:** Core syscall boundary for secure path resolution logic elsewhere in `pathrs-lite`; provides fd-relative operations and mount identity retrieval used for confinement/cross-mount checks.
- **Risks:** Silent fallback `GetMountID -> 0` on unsupported kernels can reduce security signal; retries are not here (callers must handle transient failures except readlink sizing); informational `fullPath` is intentionally not safe for filesystem use.
- **Study notes:** Pay attention to `runtime.KeepAlive(dir)` placement (post-syscall lifetime correctness) and why `-EBADF` is intentionally used as a policy choice.

### `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/fd.go`
- **Purpose:** Defines minimal file-descriptor interface (`Fd`) and a no-op closer wrapper.
- **Important symbols/configuration:**
  - `type Fd interface { io.Closer; Name(); Fd() }`.
  - Compile-time assertions: `*os.File` and `noClose` satisfy `Fd`.
  - `NopCloser(f Fd) Fd` returns `noClose{inner:f}`; `Close()` is suppressed.
- **Dependencies:** `io`, `os`.
- **Integration role:** Enables functions in this package to accept real files or wrappers uniformly, including cases where caller must avoid closing shared descriptors.
- **Risks:** `NopCloser` does not prevent GC finalizer behavior on underlying `*os.File`; callers must manage finalizers if needed.
- **Study notes:** This is an abstraction seam: useful for testing/mocking and lifecycle control without changing syscall wrapper signatures.

### `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/fd_linux.go`
- **Purpose:** Linux fd utilities: duplication, stat wrappers, and deleted-inode detection.
- **Important symbols/configuration:**
  - `DupWithName` uses `fcntl(F_DUPFD_CLOEXEC)`; `Dup` preserves original name.
  - `Fstat`, `Fstatfs` wrap unix calls with `os.PathError`.
  - `IsDeadInode` checks `stat.Nlink==0`, returns `internal.ErrDeletedInode` or `internal.ErrInvalidDirectory` for dirs.
- **Dependencies:** `golang.org/x/sys/unix`, `runtime.KeepAlive`, internal error values from `pathrs-lite/internal`.
- **Integration role:** Supports safe descriptor handling and anti-race checks during secure directory/path walking.
- **Risks:** `Nlink==0` heuristic is kernel/filesystem dependent edge-case territory; error mapping affects higher-level security decisions.
- **Study notes:** `IsDeadInode` is security-relevant: it treats unlink races as attack/failure conditions rather than tolerating ambiguity.

### `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/mount_linux.go`
- **Purpose:** Linux mount API wrappers for fs context and mount tree descriptors.
- **Important symbols/configuration:**
  - `Fsopen` forces `FSOPEN_CLOEXEC`.
  - `Fsmount` forces `FSMOUNT_CLOEXEC`.
  - `OpenTree` uses `prepareAt`, forces `OPEN_TREE_CLOEXEC`, returns `os.PathError` on failure.
- **Dependencies:** `golang.org/x/sys/unix`, `runtime.KeepAlive`, `os`.
- **Integration role:** Bridges newer mount syscalls into the same `Fd`-based style, likely for secure mount-aware operations in higher layers.
- **Risks:** Kernel feature availability/permissions can vary widely; wrappers don’t add fallback behavior beyond raw errors.
- **Study notes:** Consistent CLOEXEC enforcement indicates strong fd-leak prevention policy across process exec boundaries.

### `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/openat2_linux.go`
- **Purpose:** `openat2(2)` wrapper with scoped-lookup retry behavior for known transient/attack-adjacent errors.
- **Important symbols/configuration:**
  - `scopedLookupShouldRetry` retries only when `Resolve` includes `RESOLVE_IN_ROOT`/`RESOLVE_BENEATH` and error is `EAGAIN` or `EXDEV`.
  - `scopedLookupMaxRetries = 128` caps loop to avoid infinite spinning.
  - `Openat2` is a package-level variable function (test override hook), always sets `O_CLOEXEC`.
- **Dependencies:** `golang.org/x/sys/unix`, `errors`, `runtime.KeepAlive`, `os`.
- **Integration role:** Critical secure-open primitive for path confinement; retry logic mitigates transient races during protected lookup.
- **Risks:** Fixed retry cap may still fail under sustained contention/attack; mutating `how.Flags` in-place can surprise callers reusing the same `OpenHow`.
- **Study notes:** The variable-function pattern is deliberate for fault injection in tests; confinement semantics depend heavily on `Resolve` bits passed by callers.

