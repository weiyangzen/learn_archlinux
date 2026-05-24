# Research: sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_lookup_linux.go

Source group: `group-027672-e68e3f44473a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_linux.go`

**Purpose**
Implements Linux-specific safe `/proc` handle management and operations for `pathrs-lite`: obtaining trustworthy procfs roots, safely opening `/proc` subpaths (`root/self/thread-self`), readlinking magic links, and fd re-open flows while minimizing mount/symlink race and overmount attacks.

**Important symbols / configuration**
- `verifyProcHandle`, `verifyProcRoot`: enforce procfs identity via `f_type == PROC_SUPER_MAGIC` and root inode `1`.
- `procfsFeatures` + `getProcfsFeatures()`: probes new mount API capability, especially `subset=pid`.
- `newPrivateProcMount`, `clonePrivateProcMount`, `privateProcRoot`, `unsafeHostProcRoot`: layered strategy to get safest proc root possible, then fallback.
- `Handle{Inner, isSubset}`: wrapper around proc root fd; tracks whether mount appears `subset=pid` (checked via missing `uptime`).
- `getCachedProcRoot`: caches only verified `subset=pid` handle; wraps with `fd.NopCloser` to avoid accidental close.
- `procfsBase` (`ProcRoot`, `ProcSelf`, `ProcThreadSelf`) + `prefix`: path base abstraction with old-kernel fallback logic.
- `open(...)`: central safe open; for `ProcThreadSelf` locks OS thread and returns required unlock callback.
- `checkSubpathOvermount`: compares mount IDs (`fd.GetMountID`) to detect obscuring overmounts.
- `Readlink`, `ProcSelfFdReadlink`, `CheckProcSelfFdPath`, `ReopenFd`: high-level safe procfs helpers.
- Test hooks: `hookForce*` variables allow forcing fallback paths in tests.

**Dependencies**
- Syscalls/flags from `golang.org/x/sys/unix` (fsopen/fsconfig/fsmount/open_tree/openat/etc.).
- Internal packages: `fd` (fd/syscall wrappers), `linux` (feature checks), `gocompat` (once/wrapping), `assert`, `internal` (error types).

**Integration role**
Acts as the procfs safety boundary used by higher-level secure path resolution and fd validation/reopen logic. It centralizes kernel-feature detection and fallback behavior so callers can use stable APIs (`OpenProcRoot`, `OpenThreadSelf`, `Readlink`, `ReopenFd`) without duplicating attack-surface handling.

**Risks / caveats**
- If private proc mount creation fails, fallback to host `/proc` is less strong; comments explicitly note residual race windows.
- `CheckProcSelfFdPath` is documented as inherently racy.
- `OpenThreadSelf` requires caller to invoke returned closer correctly; misuse can leave thread locked.
- Behavior differs across kernel versions (`thread-self`, new mount API, mount propagation fixes).
- Security checks depend on mount ID comparisons and procfs invariants; hostile environments may still exploit post-check changes in unsafe fallback mode.

**Study notes**
- Read this file with `procfs_lookup_linux.go` together: this file secures root handle acquisition and operation lifecycle; lookup file secures path traversal semantics.
- Pay attention to where errors are intentionally ignored (best-effort hardening vs hard failure).
- Test hooks indicate critical fallback branches worth reviewing in tests for threat-model coverage.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_lookup_linux.go`

**Purpose**
Provides minimal, procfs-focused secure path lookup (`procfsLookupInRoot`) under a trusted proc root fd, preserving `O_PATH|O_NOFOLLOW` semantics and preventing common `/proc` breakout vectors.

**Important symbols / configuration**
- `procfsLookupInRoot(procRoot, unsafePath)`: sole core resolver.
- Fast path when `linux.HasOpenat2()`:
  - Uses `fd.Openat2` with `RESOLVE_BENEATH | RESOLVE_NO_XDEV | RESOLVE_NO_MAGICLINKS` and `O_PATH|O_NOFOLLOW|O_CLOEXEC`.
- Manual fallback path (no `openat2`):
  - Rejects absolute paths and `..`.
  - Iteratively opens components via `fd.Openat`.
  - Verifies each step remains procfs (`verifyProcHandle`) and not overmounted (`checkSubpathOvermount`).
  - Traverses non-final symlinks only; rejects absolute symlink targets; enforces `consts.MaxSymlinkLimit`.
- Final sanity checks repeat procfs/overmount validation before returning handle.

**Dependencies**
- `unix` flags/errors; `fd` wrappers for open/readlink/dup.
- `internal.ErrPossibleBreakout` for security-policy violations.
- `consts.MaxSymlinkLimit` for loop protection.
- `linux.HasOpenat2` and `gocompat.WrapBaseError`.

**Integration role**
This is the low-level resolver called by `Handle.lookup` in `procfs_linux.go`, backing `OpenRoot/OpenSelf/OpenThreadSelf` behavior. It is the path-walk enforcement engine that ensures a proc handle can’t be tricked into mount-crossing or unsafe magic-link traversal.

**Risks / caveats**
- Fallback resolver intentionally omits full generic path features (`..`, partial lookups, absolute symlinks), so callers must align expectations.
- Security strength is best with `openat2`; fallback is more complex and easier to regress.
- Symlink handling is conservative; legitimate unusual procfs layouts could be rejected.
- Relies on proc root trust assumption; function re-validates root to reduce misuse risk.

**Study notes**
- Compare restrictions list in header comments with implementation branches to understand deliberate scope cuts.
- `openat2` branch effectively defines desired policy; fallback emulates it approximately.
- Useful audit points: mount ID checks, symlink traversal boundaries, and error wrapping to distinguish unsafe procfs vs generic syscall failures.

