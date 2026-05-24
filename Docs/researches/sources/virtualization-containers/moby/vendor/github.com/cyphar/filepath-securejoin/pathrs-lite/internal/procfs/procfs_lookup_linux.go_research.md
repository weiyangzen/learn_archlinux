# Research: sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_lookup_linux.go

Source group: `group-033280-b0320cf551f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_linux.go`

- **Purpose**: Linux-only internal `/proc` access layer that tries to provide a verified, race-resistant procfs root handle and safe helpers for opening/readlinking proc paths, including thread-sensitive `/proc/thread-self`.
- **Important symbols/config**:
  - `verifyProcHandle`, `verifyProcRoot`: enforce procfs identity via `statfs.Type == PROC_SUPER_MAGIC` and root inode `== 1`.
  - `procfsFeatures` + `getProcfsFeatures()`: runtime probe for `subset=pid` support using `fsopen/fsconfig`.
  - `newPrivateProcMount`, `clonePrivateProcMount`, `privateProcRoot`: prefer detached/private proc mount via new mount API; fallback to cloned `/proc`.
  - `unsafeHostProcRoot`: last-resort direct `/proc` open with `O_PATH|O_NOFOLLOW|O_DIRECTORY`.
  - `Handle{Inner,isSubset}`: wrapper around proc root fd; `isSubset` inferred by checking missing `uptime`.
  - `OpenProcRoot`/`OpenUnsafeProcRoot`/`getProcRoot`: safe-by-default API, with cached subset handle path.
  - `procfsBase` (`ProcRoot`, `ProcSelf`, `ProcThreadSelf`) and `prefix()`: base selection logic including old-kernel fallback for `thread-self`.
  - `open`/`OpenThreadSelf`: locks OS thread for thread-self handles and returns mandatory closer (`runtime.UnlockOSThread`).
  - `checkSubpathOvermount`: compares mount IDs to detect overmount attacks.
  - `Readlink`, `ProcSelfFdReadlink`, `CheckProcSelfFdPath`, `ReopenFd`: safe-ish proc-based link resolution and fd re-open operations.
  - Test hooks (`hookForce...`): force fallback paths during tests.
- **Dependencies**:
  - Kernel/syscall layer: `golang.org/x/sys/unix` (`fsopen`, `fsconfig`, `fsmount`, `openat`, mount/open flags).
  - Internal wrappers/utilities: `internal/fd` (fd ops, mount-id, readlink/open helpers), `internal/linux` (feature gates), `internal/gocompat` (`SyncOnceValue`, error wrapping), `internal/assert`, `internal.ErrPossibleBreakout`.
  - Go runtime for thread pinning (`runtime.LockOSThread`).
- **Integration role**:
  - Serves as foundational proc handle provider used by higher securejoin/path resolution logic where proc-based fd introspection and safe reopening are needed.
  - Encapsulates kernel-version and mount API complexity so callers use simple methods (`OpenSelf`, `Readlink`, `ReopenFd`) with consistent safety checks.
- **Risks/edge cases**:
  - Safety degrades on fallback to `unsafeHostProcRoot`; comments explicitly note post-check mount races can remain.
  - `OpenThreadSelf` requires caller to invoke returned closer; leaks locked OS threads if mishandled.
  - `isSubset` detection via `/proc/uptime` absence is heuristic tied to `subset=pid` behavior.
  - Old kernels / namespace mismatches may force fallback from `thread-self` to `self`, potentially reducing per-thread precision.
- **Study notes**:
  - Read accompanying tests referenced in comments (`testing_mocks_linux_test.go`, `procfs_linux_test.go`) to understand expected fallback behavior.
  - Trace all call sites of `ReopenFd` and `CheckProcSelfFdPath` to assess practical breakout protections under unsafe fallback conditions.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs/procfs_lookup_linux.go`

- **Purpose**: Minimal procfs path resolver (`procfsLookupInRoot`) specialized for secure `/proc` lookups with `O_PATH|O_NOFOLLOW` semantics, adapted from libpathrs design.
- **Important symbols/config**:
  - `procfsLookupInRoot(procRoot, unsafePath)`: main resolver.
  - Fast path with `openat2` uses `RESOLVE_BENEATH | RESOLVE_NO_XDEV | RESOLVE_NO_MAGICLINKS` plus `O_PATH|O_NOFOLLOW|O_CLOEXEC`.
  - Fallback walker (no `openat2`) enforces:
    - no absolute input paths,
    - no `..`,
    - symlink traversal only for non-final components,
    - absolute symlink rejection (treated as possible magic-link breakout),
    - symlink loop cap via `consts.MaxSymlinkLimit`.
  - Repeated invariants: `verifyProcRoot`, `verifyProcHandle`, `checkSubpathOvermount`.
- **Dependencies**:
  - `internal/fd` for open/readlink/dup/openat2 wrappers.
  - `internal/linux` for `HasOpenat2`.
  - `internal/gocompat.WrapBaseError` for compatibility error wrapping.
  - `internal.ErrPossibleBreakout`, `consts.MaxSymlinkLimit`, and `unix` resolve/open flags.
- **Integration role**:
  - Core lookup primitive used by `Handle.lookup` in `procfs_linux.go`; all higher-level `OpenRoot/OpenSelf/OpenThreadSelf` operations rely on its guarantees.
  - Provides consistent procfs-constrained resolution whether modern (`openat2`) or legacy kernels.
- **Risks/edge cases**:
  - Legacy fallback is more complex and therefore higher-risk than `openat2` path.
  - Intentional restrictions (`..`, absolute symlinks, absolute paths) can reject paths some callers might expect to work.
  - Security assumptions depend on correct proc root verification and mount-id checks; when upstream proc handle is unsafe, residual races are still possible.
- **Study notes**:
  - Compare behavior parity between `openat2` and manual walker for tricky paths (empty components, symlink chains, trailing slashes).
  - Validate that callers never depend on unsupported semantics (partial lookups, absolute jumps, dotdot traversal).

