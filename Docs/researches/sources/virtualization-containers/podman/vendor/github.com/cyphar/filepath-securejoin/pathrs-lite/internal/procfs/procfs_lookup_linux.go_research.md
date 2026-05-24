# Research: sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_lookup_linux.go

Source group: `group-035208-0023808ae572`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_linux.go`

**Purpose**
- Provides Linux-specific safe `/proc` handle management for `pathrs-lite`.
- Builds a `Handle` abstraction that prefers private procfs mounts and defends against overmount/magic-link race patterns.
- Exposes higher-level helpers (`OpenSelf`, `OpenThreadSelf`, `Readlink`, `ReopenFd`) used by other secure path/FD operations.

**Important symbols / configuration**
- `verifyProcHandle`, `verifyProcRoot`: core trust checks (`f_type == PROC_SUPER_MAGIC`, root inode `== 1`).
- `procfsFeatures` + `getProcfsFeatures`: runtime capability detection for `subset=pid` via new mount API (`fsopen/fsconfig`).
- `newPrivateProcMount`, `clonePrivateProcMount`, `privateProcRoot`, `unsafeHostProcRoot`: layered acquisition strategy for proc root handle.
- `Handle{Inner, isSubset}`: wrapper around fd with subset awareness.
- `getCachedProcRoot`: caches only verified `subset=pid` handle and wraps with `fd.NopCloser` to avoid accidental global close.
- `procfsBase` enum (`ProcRoot`, `ProcSelf`, `ProcThreadSelf`) + `prefix` fallback logic for older kernels / namespace mismatch.
- `open` for base-relative opening; `ProcThreadSelf` path pins thread via `runtime.LockOSThread` and returns required closer.
- `checkSubpathOvermount`: mount-id equality check to detect obscuring mounts.
- `Readlink`, `ProcSelfFdReadlink`, `CheckProcSelfFdPath`, `ReopenFd`: security-sensitive helpers around proc magic-links and FD reopening.
- Test hooks (`hookForce...`) intentionally allow forced fallback paths during tests.

**Dependencies**
- Linux syscalls via `golang.org/x/sys/unix`: `fsopen/fsconfig/fsmount/open_tree/openat/readlinkat/access`.
- Internal wrappers/utilities: `fd` (fd ops + mount-id helpers), `linux` (feature probes), `gocompat` (once/wrapping), `assert`, `internal` (error types).
- Go runtime dependency for thread pinning correctness in `ProcThreadSelf`.

**Integration role**
- Acts as trusted procfs substrate for securejoin/pathrs operations that need robust `/proc` traversal and fd-based introspection.
- Bridges kernel feature variability: modern mount API and `openat2`-compatible behavior elsewhere in package, with controlled fallback when unavailable.

**Risks / edge cases**
- Fallback to host `/proc` (`unsafeHostProcRoot`) is explicitly weaker against dynamic overmount changes after checks.
- `CheckProcSelfFdPath` is documented racy; should not be treated as a strict security oracle.
- `ProcThreadSelf` caller must invoke returned closer; misuse can leak locked OS threads.
- `subset=pid` heuristics rely on `/proc/uptime` absence; practical but indirect capability inference.
- Security assumptions depend on kernel semantics (notably mount namespace isolation improvements around Linux 5.12+).

**Study notes**
- Read this file first for threat model and fallback design.
- Track where `OpenProcRoot` vs `OpenUnsafeProcRoot` is used by callers; that determines security posture.
- Follow mount-id checks (`checkSubpathOvermount`) into call sites (`Readlink`, `ReopenFd`) to understand anti-overmount guarantees.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_lookup_linux.go`

**Purpose**
- Implements constrained resolver `procfsLookupInRoot` for paths under a verified procfs root.
- Emulates secure `O_PATH|O_NOFOLLOW` lookup semantics tailored for procfs and mount-attack resistance.

**Important symbols / configuration**
- `procfsLookupInRoot(procRoot, unsafePath)` is the only exported behavior in this file (package-internal).
- Fast path when `linux.HasOpenat2()`:
- Uses `openat2` with `RESOLVE_BENEATH | RESOLVE_NO_XDEV | RESOLVE_NO_MAGICLINKS`, plus `O_PATH|O_NOFOLLOW|O_CLOEXEC`.
- Slow path without `openat2`:
- Rejects absolute input and `..`.
- Walks components manually with `fd.Openat`.
- Verifies each step remains on procfs (`verifyProcHandle`) and not overmounted (`checkSubpathOvermount`).
- Traverses non-final symlinks only; rejects absolute symlink destinations (possible magic-link breakout).
- Enforces symlink walk cap via `consts.MaxSymlinkLimit` (`ELOOP` behavior).

**Dependencies**
- Internal: `fd`, `linux`, `gocompat`, `internal` error type, and shared checks from `procfs_linux.go`.
- External syscall layer: `golang.org/x/sys/unix`.
- Imports `github.com/cyphar/filepath-securejoin/internal/consts` for symlink limit constant.

**Integration role**
- Core safe-lookup primitive used by `Handle.lookup` in `procfs_linux.go`.
- Supplies the path-resolution security boundary before callers perform higher-level proc operations.

**Risks / edge cases**
- Intentional feature limits: no `..`, no partial lookup stack, no absolute symlink resolution.
- Behavior depends on kernel support; fallback walker is more complex and easier to regress than `openat2` path.
- Overmount checks are point-in-time; strongest guarantees rely on private proc mount context from caller side.
- Error wrapping in `openat2` path uses compatibility helper; ensure callers preserve base error semantics.

**Study notes**
- Security-critical invariant: `verifyProcRoot(procRoot)` must succeed before any walk.
- Compare fast/slow paths for semantic parity when auditing regressions.
- Review symlink handling carefully; final-component `O_NOFOLLOW` behavior is deliberate and central to correctness.

