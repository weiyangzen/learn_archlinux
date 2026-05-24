# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/zfs/zfs_unsupported.go

Source group: `group-035746-2bec18383c1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/zfs/MAINTAINERS`
- **Purpose**: Declares current maintainers/contact points for this vendored ZFS storage driver subtree.
- **Important symbols/config**: Two maintainers listed with email + GitHub handles; no code/config logic.
- **Dependencies**: None (metadata file only).
- **Integration role**: Human ownership signal for upstream coordination, bug routing, and review attribution.
- **Risks**: Ownership may drift if file is stale; vendored copies can lag upstream maintainership changes.
- **Study notes**: If behavior questions arise, cross-check with upstream `go.podman.io/storage` repo history and these maintainers’ recent commits/issues.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/zfs/zfs.go`
- **Purpose**: Main Linux/FreeBSD ZFS graphdriver implementation for Podman storage layers (create/clone/mount/unmount/remove/status/metadata).
- **Important symbols/config**:
  - `Init(base, opt)` performs prerequisites (`zfs` binary, `/dev/zfs`), option parsing (`fsname`, `mountopt`), dataset discovery, cache bootstrap, and driver registration via `graphdriver.NewNaiveDiffDriver`.
  - `Driver` fields: `dataset`, `options`, `filesystemsCache` (guarded by mutex), `ctr` refcounter for mount lifecycle.
  - Path helpers: `zfsPath(id)` and `mountPath(id)` (`<mountPath>/graph/<id>`).
  - Creation flow: `Create` -> internal `create`; supports base filesystem creation and clone-from-parent via snapshot (`cloneFilesystem`), plus optional quota (`size` storage opt via `setQuota`).
  - Mount lifecycle: `Get` increments refcount, mounts ZFS, supports RO remount path; `Put` decrements and detach-unmounts.
  - Reporting APIs: `Status`, `Metadata`, `ReadWriteDiskUsage`, `Exists`; unsupported/no-op: `ListLayers`, `AdditionalImageStores`, `Dedup`, `Cleanup`.
- **Dependencies**:
  - ZFS bindings: `github.com/mistifyio/go-zfs/v4`.
  - Podman storage internals: `go.podman.io/storage/drivers`, `internal/driver`, `pkg/mount`, `pkg/idtools`, `pkg/directory`, etc.
  - OS/syscall + labeling/logging: `golang.org/x/sys/unix`, SELinux label formatting, `logrus`.
- **Integration role**: Backend driver plugged into storage driver registry (`MustRegister("zfs", Init)`), providing layer operations expected by higher-level image/container management.
- **Risks**:
  - Snapshot naming uses `time.Now().Nanosecond()` only; possible collision under high concurrency.
  - Error handling relies on stderr suffix match `"dataset already exists\n"` from `*zfs.Error`; brittle against message changes/localization.
  - Cache (`filesystemsCache`) is in-memory and partial; not authoritative for external/manual ZFS changes.
  - Mount/unmount cleanup paths are best-effort; leaked mountpoints possible on abnormal failures.
  - `parseStorageOpt` rejects unknown options immediately; strictness may surprise callers.
- **Study notes**:
  - Follow `graphdriver.Driver` interface expectations to understand why several methods are no-op/unsupported.
  - Verify behavior around user namespaces (`idtools.GetRootUIDGID`, post-mount `Chown`) when auditing rootless/rootful scenarios.
  - Compare with upstream non-vendored version for bugfix drift.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/zfs/zfs_freebsd.go`
- **Purpose**: FreeBSD-specific helpers for filesystem prerequisite check and unmount behavior.
- **Important symbols/config**:
  - `checkRootdirFs(rootdir)` validates `Statfs.Fstypename` bytes equal `"zfs\0"`.
  - `getMountpoint(id)` currently identity mapping.
  - `detachUnmount(mountpoint)` uses `unix.Unmount(..., unix.MNT_FORCE)` (FreeBSD equivalent to detach-like forced unmount).
- **Dependencies**: `golang.org/x/sys/unix`, `graphdriver.ErrPrerequisites`, `logrus`.
- **Integration role**: Platform shim used by common `zfs.go` code for FreeBSD behavior differences.
- **Risks**:
  - Raw byte checks on `Fstypename` are low-level and opaque; easy to regress if struct semantics change.
  - Forced unmount can hide busy-mount issues and may defer cleanup side effects.
- **Study notes**: Keep FreeBSD mount semantics in mind when comparing failure modes to Linux (`MNT_DETACH` path differs).

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/zfs/zfs_linux.go`
- **Purpose**: Linux-specific helpers for backing filesystem validation and detach unmount.
- **Important symbols/config**:
  - `checkRootdirFs(rootDir)` uses `graphdriver.GetFSMagic` and requires `FsMagicZfs`.
  - Logs backing FS name from `graphdriver.FsNames` when mismatch occurs.
  - `getMountpoint(id)` identity mapping.
  - `detachUnmount(mountpoint)` uses `unix.MNT_DETACH`.
- **Dependencies**: `go.podman.io/storage/drivers` fs-magic utilities, `unix`, `logrus`.
- **Integration role**: Linux platform shim invoked by shared driver initialization and teardown paths.
- **Risks**:
  - Strict prerequisite gate means mis-mounted storage roots fail early (intended), but error surface is startup-blocking.
  - Detach unmount can leave delayed cleanup semantics if mounts are still referenced.
- **Study notes**: Useful place to debug “no zfs dataset found for root” startup failures.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/zfs/zfs_unsupported.go`
- **Purpose**: Build-constraint placeholder for non-Linux/non-FreeBSD platforms.
- **Important symbols/config**: `//go:build !linux && !freebsd`; empty package body.
- **Dependencies**: None at runtime.
- **Integration role**: Ensures package compiles cleanly under unsupported OS targets without exposing functional driver code.
- **Risks**: Unsupported targets get no ZFS functionality by design; callers must rely on build tags/driver selection elsewhere.
- **Study notes**: Confirm higher-level storage driver selection excludes ZFS on these platforms to avoid runtime confusion.

