# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/diffapply_unsupported.go

Source group: `group-033608-9f3dbd99520a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/diffapply_linux.go`

- **Purpose:** Linux implementation of merge application: computes file-level changes (`differ`) between snapshots and applies them (`applier`) into a destination mount, then returns usage corrected for hardlink deduplication.
- **Important symbols/config:**
  - `mergeSnapshotter.diffApply`: orchestrates per-`Diff` mount/view selection, change iteration, apply, flush, and usage accounting.
  - `applierFor` detects mount mode (`overlay`, `bind`, fallback temp mount) and configures whiteout/opaque behavior.
  - `applyDelete`, `applyHardlink`, `applyCopy`: core mutate pipeline.
  - `differFor`, `doubleWalkingChanges`, `overlayChanges`: change discovery paths (generic walk vs overlay-optimized).
  - `crossSnapshotLinks`, `dirModTimes`, `createWhiteoutDelete`, `userxattr`: correctness/optimization state.
  - `needsUserXAttr`: runtime probe for rootless overlay xattr namespace support.
- **Dependencies:** containerd `leases/mount/snapshots`, continuity `fs/sysx`, BuildKit `leaseutil/overlay/bklog/identity`, Linux syscalls (`unix`, `syscall`), overlay utils.
- **Integration role:** Backend engine used by `mergeSnapshotter.Merge` to materialize merged snapshots with export-compatible diff semantics and custom usage labels.
- **Risks/edge cases:**
  - Hardlink fallback paths (`EXDEV`, `EMLINK`) can degrade performance/storage characteristics.
  - Overlay whiteout/opaque handling is subtle; wrong xattr namespace breaks visibility semantics.
  - Xattr set failures are often logged, not fatal, so metadata parity can be partial.
  - Deferred releases across loop iterations rely on function exit; long runs keep mounts/resources open longer.
  - Usage calculation assumes Linux `stat.Blocks*512` semantics.
- **Study notes:** Trace lifecycle: `Diff` -> `differ.HandleChanges` -> `applier.Apply` -> `Flush` -> `Usage`; pay attention to parent-dir synthesis (`checkParent`) and inode map logic that preserves hardlink structure.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/diffapply_unsupported.go`

- **Purpose:** Non-Linux stubs for merge diff-apply and userxattr probing.
- **Important symbols/config:** `diffApply` and `needsUserXAttr` both return explicit `not yet supported` errors using `runtime.GOOS`.
- **Dependencies:** minimal (`leases`, `snapshots`, `errors`, `runtime`).
- **Integration role:** Build-tag guard to compile cleanly on unsupported OSes and fail fast at runtime.
- **Risks:** Feature gap is explicit; callers must handle errors and avoid assuming merge support cross-platform.
- **Study notes:** Confirms Linux-only semantics for current merge/apply implementation.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/localmounter.go`

- **Purpose:** Cross-platform local mount helper abstraction.
- **Important symbols/config:**
  - `Mounter` interface (`Mount`, `Unmount`).
  - Constructors: `LocalMounter`, `LocalMounterWithMounts`.
  - Shared state in `localMounter`: mutex, mount list, lazy mountable resolution, `forceRemount`.
  - `ForceRemount()` option toggles “don’t short-circuit direct source return.”
- **Dependencies:** containerd `mount`, `sync`.
- **Integration role:** Used broadly (including differ/applier setup) to obtain filesystem paths from mount specs with lifecycle cleanup.
- **Risks:** Actual behavior is OS-file-specific; this file alone is scaffolding.
- **Study notes:** Read with OS-specific `localmounter_*.go` for real mount/unmount semantics.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/localmounter_darwin.go`

- **Purpose:** Darwin implementation of `localMounter`.
- **Important symbols/config:**
  - Reuses writable single `bind` source directly unless read-only.
  - Otherwise mounts all layers into temp dir via `mount.All`.
  - Unmount uses `mount.UnmountRecursive(..., unix.MNT_FORCE)`.
- **Dependencies:** containerd `mount`, `slices`, Darwin `unix`, tempdir FS ops.
- **Integration role:** Enables snapshot access for BuildKit operations on macOS.
- **Risks:** Forced recursive unmount may be aggressive; direct-source bypass depends on RO option detection.
- **Study notes:** Compare with Linux/FreeBSD for different direct-return and unmount strategies.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/localmounter_freebsd.go`

- **Purpose:** FreeBSD implementation of `localMounter`.
- **Important symbols/config:**
  - Optimizes single writable `nullfs` mount by returning source directly unless `ForceRemount`.
  - Fallback mounts to temp dir with `mount.All`.
  - Unmount uses `mount.Unmount(target, 0)`.
- **Dependencies:** containerd `mount`, `slices`, tempdir FS ops.
- **Integration role:** FreeBSD-specific mount materialization path.
- **Risks:** Assumes `nullfs` semantics for direct return optimization; may diverge from other mount types.
- **Study notes:** `forceRemount` behavior is meaningful here (unlike Darwin code path without this check).

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/localmounter_linux.go`

- **Purpose:** Linux implementation of `localMounter` with rootless and file-bind handling.
- **Important symbols/config:**
  - Applies `rootlessmountopts.FixUp` when in user namespace.
  - Direct-return optimization for writable single `bind`/`rbind` unless `ForceRemount`.
  - Detects file bind source and creates temp file target before mount.
  - Unmount uses lazy detach (`syscall.MNT_DETACH`).
- **Dependencies:** containerd `mount`, BuildKit rootless mountopts, `moby/sys/userns`, FS/syscall utilities.
- **Integration role:** Primary path for Linux snapshot operations and merge machinery.
- **Risks:** Rootless option mutation is critical for correctness; detach unmount can defer actual cleanup.
- **Study notes:** File bind special-case is easy to miss and important for non-directory mount sources.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/localmounter_windows.go`

- **Purpose:** Windows implementation of `localMounter` with bind filter emulation.
- **Important symbols/config:**
  - Enforces exactly one mount layer.
  - Writable bind returns source directly; read-only bind uses `bindfilter.ApplyFileBinding`.
  - Non-bind mount uses `mountWithRetries` workaround for transient “file in use” errors.
  - Unmount mirrors mount type (`bindfilter.RemoveFileBinding` vs `mount.Unmount`).
- **Dependencies:** `go-winio` bindfilter, containerd `mount` and `errdefs`, Windows syscall constants.
- **Integration role:** Bridges BuildKit mount model with Windows layer/bind constraints.
- **Risks:** String-matching retry condition is brittle; single-layer limitation is explicit functional constraint.
- **Study notes:** Comments document intentional coupling concerns with containerd’s internal bind-filter behavior.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/merge.go`

- **Purpose:** Adds merge-capable snapshotter wrapper with policy-driven optimizations and corrected usage reporting.
- **Important symbols/config:**
  - `MergeSnapshotter` interface and `Diff` model.
  - Snapshotter capability maps: `hardlinkMergeSnapshotters`, `overlayBasedSnapshotters`.
  - `NewMergeSnapshotter` toggles `tryCrossSnapshotLink`, `skipBaseLayers`, `userxattr` based on snapshotter type + rootless kernel capability.
  - `Merge`: optional base-layer skipping, temporary lease, prepare/apply/commit flow.
  - Usage labels: `buildkit.mergeUsageSize` / `buildkit.mergeUsageInodes`; `Usage` reads labels preferentially.
- **Dependencies:** containerd `leases/snapshots`, BuildKit `identity/leaseutil/bklog`, `userns`, `strconv`.
- **Integration role:** High-level merge entrypoint wrapping arbitrary `Snapshotter` implementations and delegating low-level apply to `diffApply`.
- **Risks:** Optimization heuristics depend on snapshot metadata parent chains; parsing label integers may fail on corruption.
- **Study notes:** Understand `skipBaseLayers` chain detection logic to reason about merge performance and correctness.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/snapshotter.go`

- **Purpose:** Defines BuildKit snapshotter abstraction and adapters to/from containerd snapshotter interfaces.
- **Important symbols/config:**
  - `Snapshotter` interface extends containerd-like lifecycle plus `IdentityMapping`.
  - `FromContainerdSnapshotter` adapter wraps mounts into `staticMountable`.
  - `containerdSnapshotter` adapter converts back, tracks release callbacks, and rewrites overlay `redirect_dir` option.
  - `getRedirectDirOption`: disables overlay `redirect_dir` (when supported and not rootless) to avoid diff issues.
  - `setRedirectDir`: per-overlay mount option rewrite.
- **Dependencies:** containerd `mount/snapshots`, BuildKit `executor`, `moby/sys/user/userns`, `sync/os/strings`.
- **Integration role:** Core compatibility layer between BuildKit internals and containerd APIs.
- **Risks:** Deferred releaser accumulation requires `release()` call discipline; redirect_dir rewriting is kernel/environment-sensitive.
- **Study notes:** Commit wrapper preserves inherited labels (`FilterInheritedLabels`) from active snapshot to committed snapshot.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/snapshot/staticmountable.go`

- **Purpose:** Immutable mountable wrapper that returns copied mount slices and lightweight release accounting.
- **Important symbols/config:**
  - `staticMountable.Mount`: copy-on-return of mount slice, optional redirect_dir rewrite, atomic refcount increment/decrement.
  - Debug safety: optional panic on over-release via `BUILDKIT_DEBUG_PANIC_ON_ERROR=1`.
  - `IdentityMapping` passthrough.
- **Dependencies:** containerd `mount`, `moby/sys/user`, `sync/atomic`, `os`.
- **Integration role:** Used by adapters to expose stable `Mountable` refs without allowing caller mutation of underlying mount descriptors.
- **Risks:** Release callback is logical bookkeeping only (no unmount); misuse can hide lifecycle errors unless debug panic enabled.
- **Study notes:** Complements `containerdSnapshotter.returnMounts`, where actual releasers are collected for later cleanup.

