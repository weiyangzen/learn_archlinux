# Research: sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/fd/openat2_linux.go

Source group: `group-027667-d24f6927cf97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `at_linux.go`
**Purpose**
- Linux-specific `*at(2)` syscall wrappers that accept `fd.Fd` instead of raw `*os.File`.
- Centralizes path/error shaping (`prepareAt`) and adds safe defaults like `O_CLOEXEC`.

**Important symbols / configuration**
- `prepareAt(dir, path)`: maps `nil` dir to `-EBADF` (intentionally blocks cwd-relative fallback) and builds an informational path for errors.
- `Openat`, `Fstatat`, `Faccessat`, `Readlinkat`: thin wrappers returning `os.PathError` with contextual path.
- `Readlinkat` dynamically grows buffer from 4096 until non-truncated result.
- `GetMountID`: uses `statx` with `STATX_MNT_ID` + locally defined `_STATX_MNT_ID_UNIQUE` (`0x4000`).
- `hasStatxMountID`: cached capability probe via `gocompat.SyncOnceValue`.

**Dependencies**
- `golang.org/x/sys/unix` for syscalls/constants.
- `runtime.KeepAlive` to keep `dir` alive across syscall boundary.
- `path/filepath`, `os`, `fmt`.
- Internal: `gocompat.SyncOnceValue`.

**Integration role**
- Core syscall substrate for secure path resolution logic in `pathrs-lite`; provides uniform fd-relative operations and normalized error surfaces.

**Risks**
- `Openat2`/lookup callers must ensure lexical/path policy; wrappers do not enforce full security policy alone.
- `GetMountID` returns `0,nil` when unsupported, so callers must treat `0` as “unknown/unsupported,” not a real ID.
- `Readlinkat` loop could grow memory if link target changes adversarially while reading (bounded only by eventual success/failure).

**Study notes**
- Using `-EBADF` for nil dir is a deliberate security posture to avoid accidental cwd-relative operations.
- Informational `fullPath` is explicitly not for real FS operations.

---

## `fd.go`
**Purpose**
- Defines `Fd` interface as a minimal `*os.File`-compatible abstraction (`Close`, `Name`, `Fd`).
- Enables wrappers around descriptors without forcing ownership/close semantics.

**Important symbols / configuration**
- `type Fd interface { io.Closer; Name() string; Fd() uintptr }`
- `noClose` wrapper and `NopCloser(f Fd) Fd` to suppress close calls.
- Compile-time assertions: `*os.File` and `noClose` satisfy `Fd`.

**Dependencies**
- Standard library: `io`, `os`.

**Integration role**
- Foundation type used by all syscall wrapper files; allows composition (e.g., pass-through FDs, no-op closers) in higher-level securejoin code.

**Risks**
- `NopCloser` can hide lifecycle bugs/leaks if caller assumes close actually releases resources.
- Comment notes GC/finalizer behavior on `*os.File`; no-op close does not necessarily prevent underlying close without finalizer control.

**Study notes**
- Interface is intentionally tiny to maximize substitutability in syscall glue code.

---

## `fd_linux.go`
**Purpose**
- Linux fd utilities: duplicate descriptors and stat helpers, plus dead-inode detection for race/attack hardening.

**Important symbols / configuration**
- `DupWithName`, `Dup`: `fcntl(F_DUPFD_CLOEXEC)` duplication with explicit naming.
- `Fstat`, `Fstatfs`: `Fd`-based stat wrappers returning `os.PathError`.
- `IsDeadInode`: checks `stat.Nlink == 0`; maps to internal sentinel errors:
  - `internal.ErrDeletedInode`
  - `internal.ErrInvalidDirectory` when inode is a directory.

**Dependencies**
- `unix` syscall layer, `runtime.KeepAlive`, `os`, `fmt`.
- Internal package `internal` for semantic error values.

**Integration role**
- Supports robust traversal/validation flows by detecting deleted/unlinked objects mid-walk.

**Risks**
- `Nlink==0` heuristic is Linux-kernel semantic dependent; callers must treat as defensive signal, not universal filesystem truth.

**Study notes**
- Error wrapping preserves semantic sentinel (`%w`) while adding filename context.

---

## `mount_linux.go`
**Purpose**
- Wrappers for newer Linux mount API operations using `Fd` abstraction.

**Important symbols / configuration**
- `Fsopen(fsName, flags)`: forces `FSOPEN_CLOEXEC`.
- `Fsmount(ctx, flags, mountAttrs)`: forces `FSMOUNT_CLOEXEC`.
- `OpenTree(dir, path, flags)`: fd-relative tree open, forces `OPEN_TREE_CLOEXEC`.

**Dependencies**
- `unix` mount syscalls/constants, `os`, `runtime.KeepAlive`.

**Integration role**
- Enables fd-centric mount/context operations needed by container/runtime-safe filesystem handling.

**Risks**
- Kernel feature availability varies; wrappers surface raw syscall errors (caller must branch on `ENOSYS`/`EINVAL`-style failures).
- Naming (`fscontext:...`, `fsmount:...`) is informational only.

**Study notes**
- Consistent CLOEXEC enforcement reduces fd leak risk across exec boundaries.

---

## `openat2_linux.go`
**Purpose**
- `openat2(2)` wrapper with scoped-lookup retry logic for transient/racy resolution failures.

**Important symbols / configuration**
- `scopedLookupShouldRetry(how, err)`: retries only when `Resolve` includes `RESOLVE_IN_ROOT` or `RESOLVE_BENEATH` and error is `EAGAIN` or `EXDEV`.
- `scopedLookupMaxRetries = 128`: anti-infinite-loop bound under adversarial churn.
- `Openat2` is a package variable function (test-injectable), not a fixed function symbol.
- Forces `how.Flags |= O_CLOEXEC`.

**Dependencies**
- `unix.Openat2`, `errors.Is`, `runtime.KeepAlive`, `os`.

**Integration role**
- Critical for secure scoped path resolution under concurrent rename/mount activity; hides expected transient kernel behavior from higher layers.

**Risks**
- Mutates caller-provided `how` in place (`O_CLOEXEC` OR); shared struct reuse across calls could surprise callers.
- Retry loop may still return failure under sustained attack/churn; caller may need higher-level retry policy.

**Study notes**
- Treating `EXDEV` as retryable in scoped mode reflects kernel end-of-walk safety checks, not just cross-device semantics.

