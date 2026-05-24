# Research: sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_lookup_linux.go

Source group: `group-028843-9f8fab92f213`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [procfs_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_linux.go)

- **Purpose**: Builds a hardened `/proc` access layer for Linux, centered on a verified `Handle` to procfs and safe helpers (`OpenRoot`, `OpenSelf`, `OpenThreadSelf`, `Readlink`, `ReopenFd`).
- **Important symbols/config**:
  - `verifyProcHandle` / `verifyProcRoot`: enforce procfs type (`PROC_SUPER_MAGIC`) and root inode (`1`).
  - `privateProcRoot`, `newPrivateProcMount`, `clonePrivateProcMount`: prefer detached/private proc mounts via new mount API, fallback to cloning `/proc`.
  - `Handle{Inner, isSubset}`: stores proc root fd and whether `subset=pid` behavior is detected.
  - `getCachedProcRoot`: caches only verified `subset=pid` handles; wraps fd with `NopCloser` to avoid accidental global close.
  - `procfsBase` + `prefix`: resolves `ProcRoot`, `ProcSelf`, `ProcThreadSelf` (with kernel/version fallbacks).
  - `open` thread behavior: `ProcThreadSelf` path locks OS thread and returns mandatory unlock callback.
  - `checkSubpathOvermount`: mount-ID comparison to detect overmount masking.
  - Hooks (`hookForce*`): test-only fault injection for fallback paths.
- **Dependencies**:
  - `golang.org/x/sys/unix` for mount/openat/syscalls.
  - internal helpers: `fd` (fd wrappers + mount ID + openat2-style ops), `linux` (feature probes), `gocompat` (once-value/error wrap), `assert`, `internal` (error constants).
- **Integration role**:
  - Provides the runtime procfs trust boundary used by higher-level path resolution and fd validation/reopen logic in `pathrs-lite`.
  - Enables safe proc lookups even when host `/proc` may be overmounted or partially untrusted.
- **Risks / edge cases**:
  - Security degrades on fallback to host `/proc` (`unsafeHostProcRoot`) when private mount APIs unavailable/fail.
  - `CheckProcSelfFdPath` is explicitly racy; only best-effort consistency check.
  - `OpenThreadSelf` requires caller to invoke returned closer; misuse can pin goroutine to OS thread.
  - Subset detection via `/proc/uptime` nonexistence is heuristic tied to current procfs behavior.
- **Study notes**:
  - Read this file first for control-flow and threat model, then pair with lookup implementation (`procfs_lookup_linux.go`) to see path-walk enforcement details.
  - Focus on where code distinguishes “safe private procfs” vs “unsafe fallback,” since that drives guarantees.

### FILE: [procfs_lookup_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_lookup_linux.go)

- **Purpose**: Implements minimal secure lookup within an already-verified procfs root (`procfsLookupInRoot`), tuned for `O_PATH|O_NOFOLLOW` semantics and procfs-specific attack surface.
- **Important symbols/config**:
  - `procfsLookupInRoot(procRoot, unsafePath)`: single entry point.
  - Fast path with `openat2` (`RESOLVE_BENEATH | RESOLVE_NO_XDEV | RESOLVE_NO_MAGICLINKS`) when available.
  - Manual fallback walker:
    - rejects absolute paths and `..`;
    - resolves component-by-component with `Openat(O_PATH|O_NOFOLLOW)`;
    - checks each hop with `verifyProcHandle` and `checkSubpathOvermount`;
    - follows only non-trailing symlinks; rejects absolute symlink targets (magiclink-like breakout);
    - enforces `consts.MaxSymlinkLimit` (`ELOOP` on overflow).
- **Dependencies**:
  - `unix` for open flags/resolve flags.
  - `fd` for low-level fd operations.
  - `linux.HasOpenat2` feature gate.
  - `internal.ErrPossibleBreakout`, `errUnsafeProcfs` for security-signaling errors.
  - `gocompat.WrapBaseError` for backward-compatible error wrapping.
- **Integration role**:
  - Core resolver used by `Handle.lookup` in `procfs_linux.go`; all higher-level `Open*` helpers depend on this for path confinement and anti-overmount checks.
- **Risks / edge cases**:
  - Fallback path is more complex than `openat2`; correctness relies on repeated invariants at each component.
  - No `..` support by design; callers must not rely on shell-like relative traversal.
  - Absolute/magic-link-heavy procfs patterns are intentionally blocked, which may surprise consumers expecting generic filesystem behavior.
- **Study notes**:
  - Compare guarantees between `openat2` mode and manual walk; they aim for equivalent safety but differ operationally.
  - The most security-critical checks are repeated procfs-type verification and mount-ID anti-overmount checks at each step.

