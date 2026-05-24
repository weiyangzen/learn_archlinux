# Research: sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/openat2_linux.go

Source group: `group-033275-9b0446e07a55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/at_linux.go`

- **Purpose**: Linux-only `*at(2)` helpers wrapping `unix.Openat/Fstatat/Faccessat/Readlinkat/Statx` behind the local `Fd` interface, with safer defaults and consistent Go-style errors.
- **Important symbols/configuration**:
  - `prepareAt(dir, path)`: uses `-EBADF` when `dir == nil` to avoid implicit cwd-relative resolution; builds an informational path string for errors only.
  - `Openat`: force-adds `O_CLOEXEC`; returns `*os.File` named with cleaned informational path.
  - `Readlinkat`: dynamic buffer growth loop to avoid truncation.
  - `hasStatxMountID`: lazily cached probe (`gocompat.SyncOnceValue`) for `STATX_MNT_ID{,_UNIQUE}` support.
  - `GetMountID`: returns mount ID via `statx`, or `0,nil` when kernel lacks mount-id support.
- **Dependencies**: `golang.org/x/sys/unix`, `runtime.KeepAlive`, `filepath`, `gocompat.SyncOnceValue`, `os.PathError`.
- **Integration role**: Core syscall boundary for path-safe resolution logic elsewhere in `pathrs-lite`; normalizes fd-based operations and capability checks.
- **Risks**:
  - `GetMountID` fallback `0,nil` can hide missing kernel feature unless caller treats `0` as “unsupported.”
  - Retry/feature logic depends on kernel behavior; subtle differences across kernel versions may affect expectations.
  - Informational `fullPath` is explicitly not safe for real FS ops; misuse by callers would be dangerous.
- **Study notes**: Key security posture is “no implicit cwd traversal” plus fd-relative operations; `KeepAlive` prevents premature finalization around syscalls.

---

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/fd.go`

- **Purpose**: Defines minimal `Fd` abstraction compatible with most `*os.File` use, enabling wrappers (notably no-op close wrappers).
- **Important symbols/configuration**:
  - `type Fd interface { io.Closer; Name() string; Fd() uintptr }`
  - `noClose` wrapper and `NopCloser(f Fd) Fd`.
  - Compile-time assertions for `*os.File` and `noClose`.
- **Dependencies**: standard `io`, `os`.
- **Integration role**: Shared contract used by all syscall wrapper files; allows passing wrapped descriptors without forcing ownership semantics.
- **Risks**:
  - `NopCloser` only suppresses explicit `Close`; GC finalizers on underlying `*os.File` can still close unless caller manages finalizer behavior.
- **Study notes**: This interface is intentionally tiny to maximize substitutability while preserving raw fd access.

---

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/fd_linux.go`

- **Purpose**: Linux fd utilities for duplication and stat operations, plus deleted-inode safety checks.
- **Important symbols/configuration**:
  - `DupWithName`/`Dup`: use `fcntl(F_DUPFD_CLOEXEC)` to duplicate descriptor safely.
  - `Fstat`, `Fstatfs`: fd-based wrappers returning `os.PathError` with fd name context.
  - `IsDeadInode`: rejects `Nlink == 0` (deleted inode), mapping directories to `internal.ErrInvalidDirectory`, others to `internal.ErrDeletedInode`.
- **Dependencies**: `unix`, `runtime.KeepAlive`, internal error constants package.
- **Integration role**: Supports race/TOCTOU hardening by detecting filesystem objects removed during traversal.
- **Risks**:
  - Assumes `Nlink==0` is always unsafe for this workflow (appropriate for secure traversal, but strict).
- **Study notes**: Error wrapping includes file name for diagnosability while preserving syscall error chain.

---

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/mount_linux.go`

- **Purpose**: Linux mount API wrappers (`fsopen`, `fsmount`, `open_tree`) using `Fd` and safer defaults.
- **Important symbols/configuration**:
  - `Fsopen`: always sets `FSOPEN_CLOEXEC`.
  - `Fsmount`: always sets `FSMOUNT_CLOEXEC`.
  - `OpenTree`: resolves dir/path via `prepareAt`, always sets `OPEN_TREE_CLOEXEC`.
- **Dependencies**: `unix`, `runtime.KeepAlive`, `prepareAt`.
- **Integration role**: Exposes newer mount-fd workflows to higher-level code without leaking low-level syscall details.
- **Risks**:
  - Kernel support for these newer syscalls varies; callers must handle syscall errors robustly.
- **Study notes**: Consistent close-on-exec enforcement reduces fd-leak risk across exec boundaries.

---

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/openat2_linux.go`

- **Purpose**: `openat2(2)` wrapper with bounded retry logic for known scoped-lookup transient failures.
- **Important symbols/configuration**:
  - `scopedLookupShouldRetry`: retries only when `Resolve` has `RESOLVE_IN_ROOT` or `RESOLVE_BENEATH` and error is `EAGAIN`/`EXDEV`.
  - `scopedLookupMaxRetries = 128`: hard cap against attacker-induced infinite retry.
  - `Openat2`: force-adds `O_CLOEXEC`; retries loop then returns `os.PathError` on final failure.
- **Dependencies**: `unix.OpenHow`, `errors.Is`, `runtime.KeepAlive`, `prepareAt`.
- **Integration role**: Critical for secure path resolution under concurrent rename/mount churn; smooths kernel transient behavior for callers.
- **Risks**:
  - Retrying can add latency under contention/attack.
  - After cap is hit, caller sees failure and must decide whether to escalate retries.
- **Study notes**: This file encodes kernel-specific security/race semantics around scoped lookup; understanding `RESOLVE_*` flags is central.

