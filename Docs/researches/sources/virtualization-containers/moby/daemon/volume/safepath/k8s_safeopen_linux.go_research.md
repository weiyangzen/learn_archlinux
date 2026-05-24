# Research: sources/virtualization-containers/moby/daemon/volume/safepath/k8s_safeopen_linux.go

Source group: `group-032669-00f2641c4684`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/volume/safepath/common.go`
- **Purpose:** Core path-validation helpers. `evaluatePath` resolves symlinks for `base + subpath` and enforces that the final target stays under base; `isLocalTo` provides lexical containment checks.
- **Important symbols/config:** `evaluatePath`, `isLocalTo`, use of `filepath.EvalSymlinks`, `filepath.Rel`, `filepath.IsLocal`.
- **Dependencies:** Go stdlib (`os`, `filepath`) and `github.com/pkg/errors`.
- **Integration role:** Shared pre-validation layer used by OS-specific `Join` implementations before deeper locking/open operations.
- **Risks:** `isLocalTo` is lexical only (no FS/symlink awareness), so it is safe only as a supplemental check; correctness depends on call sites also doing handle-based or symlink-resolving checks.
- **Study notes:** The two-step resolve (`base`, then `base+subpath`) plus `Rel+IsLocal` is the main anti-escape contract; error mapping normalizes not-found into `ErrNotAccessible`.

### `sources/virtualization-containers/moby/daemon/volume/safepath/common_test.go`
- **Purpose:** Unit coverage for lexical containment behavior in `isLocalTo`.
- **Important symbols/config:** `TestIsLocalTo` table-driven cases for same path, descendants, absolute escape, backtracking, relative input, dotted filenames.
- **Dependencies:** `gotest.tools/v3/assert` and `assert/cmp`.
- **Integration role:** Guards expected normalization semantics of `filepath.Rel`/`filepath.IsLocal` in this package.
- **Risks:** Tests use Unix-style absolute paths (`/volume`) and do not explicitly branch for Windows path semantics.
- **Study notes:** Distinguishes harmless normalization (`/volume/sub/../`) from true escape (`/volume/../`).

### `sources/virtualization-containers/moby/daemon/volume/safepath/errors.go`
- **Purpose:** Defines package-level typed errors for policy violations and access failures.
- **Important symbols/config:** `ErrNotAccessible`, `ErrEscapesBase`, marker methods `NotFound()` and `InvalidParameter()`, `Unwrap()`.
- **Dependencies:** None outside std language features.
- **Integration role:** Gives callers and higher layers stable error categories instead of raw syscall/path errors.
- **Risks:** Error text is human-readable but not strongly structured; downstream code should rely on type checks/unwrapping.
- **Study notes:** Marker methods are compatibility hooks for broader daemon error classification patterns.

### `sources/virtualization-containers/moby/daemon/volume/safepath/join_linux.go`
- **Purpose:** Linux `Join` implementation that returns a stable safe path via bind-mounting an already-validated file descriptor onto a temp mountpoint.
- **Important symbols/config:** `Join`, `safeOpenFd`, `tempMountPoint`, `cleanupSafePath`; `openat2` with `RESOLVE_BENEATH|RESOLVE_NO_MAGICLINKS|RESOLVE_NO_SYMLINKS`; fallback to `kubernetesSafeOpen`; `runtime.LockOSThread`.
- **Dependencies:** `golang.org/x/sys/unix`, internal `unix_noeintr`, `containerd/log`, `pkg/errors`, stdlib.
- **Integration role:** Primary Linux defense against symlink traversal and TOCTOU path replacement in volume/subpath resolution.
- **Risks:** Requires mount/unmount privileges and `/proc/self/fd` bind mount behavior; temp mount cleanup failures can leak mounts/files; thread locking reflects namespace-sensitive operations.
- **Study notes:** Core design is “validate/open by fd, then expose via bind mount” so later filesystem mutations at original path do not retarget the safe handle.

### `sources/virtualization-containers/moby/daemon/volume/safepath/join_test.go`
- **Purpose:** Cross-platform behavioral tests for `Join` security and lifecycle guarantees.
- **Important symbols/config:** `TestJoinEscapingSymlink`, `TestJoinGoodSymlink`, `TestJoinWithSymlinkReplace`, `TestJoinCloseInvalidates`.
- **Dependencies:** stdlib + `gotest.tools`.
- **Integration role:** Verifies non-escape guarantees, legitimate symlink-in-base handling, inode pinning behavior, and object invalidation after close.
- **Risks:** Behavior differs by OS (explicit branches); coverage is strong for core flows but does not exhaust syscall error edge cases.
- **Study notes:** `TestJoinWithSymlinkReplace` is the key anti-TOCTOU proof: safe path continues to read original data after target replacement.

### `sources/virtualization-containers/moby/daemon/volume/safepath/join_windows.go`
- **Purpose:** Windows `Join` implementation that locks each path component handle-by-handle and verifies resolved path remains within base.
- **Important symbols/config:** `Join`, `lockFile`; per-segment lock via `CreateFile` (`FILE_FLAG_OPEN_REPARSE_POINT`, `FILE_FLAG_BACKUP_SEMANTICS`), re-eval with `EvalSymlinks`, reparse-point check via `GetFileInformationByHandle`.
- **Dependencies:** `golang.org/x/sys/windows`, internal `cleanups`, `containerd/log`, `pkg/errors`, stdlib.
- **Integration role:** Windows counterpart to Linux safe-open flow, using handle locking instead of bind mounts.
- **Risks:** Reparse-point branch returns `ErrNotAccessible` with `Cause: err` where `err` may be nil; cleanup closure captures `fullPath` from loop (can degrade path accuracy in close errors).
- **Study notes:** Strategy is incremental lock-and-verify of each segment to prevent path retargeting during traversal.

### `sources/virtualization-containers/moby/daemon/volume/safepath/k8s_safeopen_linux.go`
- **Purpose:** Linux fallback when `openat2` is unavailable; vendored/minimally modified Kubernetes safe open traversal.
- **Important symbols/config:** `kubernetesSafeOpen`, segment-wise `openat` with `O_NOFOLLOW|O_PATH`, per-step `isLocalTo`, `fstat` symlink guard, automount trigger via `fstatat(seg+"/", AT_SYMLINK_NOFOLLOW)`.
- **Dependencies:** `golang.org/x/sys/unix`, internal `unix_noeintr`, `containerd/log`, stdlib.
- **Integration role:** Backward-compatibility path for kernels < 5.6 while preserving anti-escape guarantees.
- **Risks:** More moving parts than `openat2` (manual loop/error handling), so larger surface for subtle fd-handling or edge-case behavior.
- **Study notes:** Important to compare semantics with `openat2` path resolution flags; this code relies on iterative parent-fd handoff correctness.

### `sources/virtualization-containers/moby/daemon/volume/safepath/safepath.go`
- **Purpose:** Runtime wrapper representing a validated safe path plus cleanup lifecycle.
- **Important symbols/config:** `SafePath` fields (`path`, `cleanup`, immutable `sourceBase/sourceSubpath`), methods `Close`, `IsValid`, `Path`, `SourcePath`.
- **Dependencies:** stdlib (`context`, `sync`, `fmt`) and `containerd/log`.
- **Integration role:** Uniform handle returned by `Join` on all OSes, encapsulating lifetime and cleanup policy.
- **Risks:** `Path()` panics after close (intentional fail-fast); callers must coordinate lifetime and always `Close`.
- **Study notes:** Mutex protects mutable `path`; immutable source fields allow diagnostics even after close.

