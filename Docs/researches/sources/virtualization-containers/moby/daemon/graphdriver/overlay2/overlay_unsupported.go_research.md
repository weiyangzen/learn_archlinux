# Research: sources/virtualization-containers/moby/daemon/graphdriver/overlay2/overlay_unsupported.go

Source group: `group-032425-3a3171eb766d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `check.go`
- **Purpose**: Runtime kernel/filesystem capability probes for `overlay2`:
  - `doesSupportNativeDiff(d)` rejects native diff when overlayfs behaviors are unsafe (opaque xattr copy-up bug, redirect-dir behavior, missing `userxattr` support in user namespaces).
  - `usingMetacopy(d)` detects whether overlay metacopy mode is active.
- **Important symbols/config**:
  - Uses overlay xattrs via `overlayutils.GetOverlayXattr(...)` for `opaque`, `redirect`, `metacopy`.
  - Conditionally appends `userxattr` mount option when `overlayutils.NeedsUserXAttr(...)` says required.
  - Returns actionable errors tied to kernel constraints (e.g., kernel version guidance).
- **Dependencies**:
  - `overlayutils`, `daemon/internal/system` xattr helpers, `userns`, `unix`, containerd `mount`.
- **Integration role**:
  - Called by driver init/path selection logic (`overlay.go`) to decide native vs naive diff and to report driver status.
- **Risks**:
  - Probe depends on mount/xattr permissions and kernel behavior; failures can force degraded mode.
  - `err.(*os.LinkError)` type assertion on rename error path is brittle if error wrapping/type changes.
- **Study notes**:
  - This file is effectively a compatibility gate between Docker diff semantics and kernel overlayfs edge cases.

### `mount.go`
- **Purpose**: `mountFrom(...)` performs mount after changing cwd in an isolated thread/fs context.
- **Important symbols/config**:
  - Uses goroutine + `runtime.LockOSThread()`.
  - `unix.Unshare(unix.CLONE_FS)` isolates fs attributes, then `Chdir(dir)`, then `unix.Mount(...)`.
- **Dependencies**:
  - `runtime`, `golang.org/x/sys/unix`.
- **Integration role**:
  - Used by `overlay.go` as fallback when mount option string is near page-size limits; enables shorter relative paths safely.
- **Risks**:
  - Locked thread is intentionally leaked (“do not unlock”), trading resource lifetime for correctness.
- **Study notes**:
  - Solves a Linux mount syscall constraint: option data must fit in one page.

### `overlay.go`
- **Purpose**: Main Linux `overlay2` graphdriver implementation (init, layer create/remove, mount/unmount, diff/apply/status/metadata).
- **Important symbols/config**:
  - Constants: `driverName`, `linkDir`, `diff/work/merged`, `lowerFile`, `maxDepth=128`, `idLength=26`.
  - Globals: `backingFs`, `projectQuotaSupported`, `indexOff`, `userxattr`, native diff toggles.
  - `Init(...)` probes overlay support, d_type, metacopy, xfs quota, kernel `index` param, `userxattr` need.
  - Layer structure: per-layer `diff`, `link`, optional `lower`, `work`, `merged`; symlink indirection under `l/` to shrink lowerdir strings.
  - Mount options vary for readonly vs rw layers; SELinux label composed with `label.FormatMountLabel`.
- **Dependencies**:
  - Containerd fs checks, Moby archive/chrootarchive, mount/quota/fstype/mountref/containerfs helpers, userns/user mapping, SELinux label libs.
- **Integration role**:
  - Core storage backend plugged into graphdriver registry via `init()` and `graphdriver.Register`.
  - Interacts with diff subsystem (`naiveDiff` fallback) and daemon storage lifecycle.
- **Risks**:
  - Global mutable flags (`indexOff`, `userxattr`, `backingFs`) imply shared-process assumptions.
  - Mount option length/page-size handling is critical; overflow path must stay correct.
  - Strong kernel/filesystem coupling (xattrs, xfs quotas, overlay semantics) can cause environment-specific failures.
  - `Create`/`Remove` path safety depends on IDs and symlink handling correctness.
- **Study notes**:
  - The driver balances correctness/perf by preferring native diff only when capability checks pass.
  - The 128-layer/depth and shortened link strategy are key to avoiding mount syscall argument limits.

### `overlay_test.go`
- **Purpose**: Linux integration tests/benchmarks for `overlay2` via shared `graphtest` harness.
- **Important symbols/config**:
  - `init()` overrides `untar` and `ApplyUncompressedLayer` to avoid chroot in tests (faster/easier debugging).
  - `skipIfNaive()` skips tests requiring native diff.
  - Includes creation, deep-layer read (128), diff/apply, and performance benchmarks.
- **Dependencies**:
  - `graphtest`, `graphdriver`, `go-archive`, `testing`.
- **Integration role**:
  - Regression/perf validation for driver behavior under standard graphdriver contract.
- **Risks**:
  - Environment-sensitive: requires Linux overlayfs features; native-diff dependent tests may skip.
  - `TestOverlayChanges` is explicitly skipped, indicating known limitation/gap for that path.
- **Study notes**:
  - Setup/teardown pattern reuses one driver instance for tests to reduce overhead.

### `overlay_unsupported.go`
- **Purpose**: Non-Linux build stub guarded by `//go:build !linux`.
- **Important symbols/config**:
  - Empty package file; existence controlled entirely by build tags.
- **Dependencies**:
  - None beyond Go build constraints.
- **Integration role**:
  - Keeps package resolution/build layout consistent across platforms while real implementation remains Linux-only.
- **Risks**:
  - Non-Linux consumers get no functionality from this package; behavior must be handled by higher-level driver selection.
- **Study notes**:
  - Confirms `overlay2` is intentionally Linux-specific in this codebase.

