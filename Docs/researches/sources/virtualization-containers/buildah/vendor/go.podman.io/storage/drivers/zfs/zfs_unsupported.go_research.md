# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/zfs/zfs_unsupported.go

Source group: `group-028017-b25386ad04a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/zfs/MAINTAINERS`
- **Purpose**: Ownership metadata for this vendored ZFS graph driver.
- **Important symbols/config**: Two maintainers listed with email + handle:
  - Jörg Thalheim (`@Mic92`)
  - Arthur Gautier (`@baloose`)
- **Dependencies**: None (documentation-only file).
- **Integration role**: Human escalation/contact path for upstream fixes and review context.
- **Risks**: Can become stale in vendored copies; may not reflect current upstream maintainership.
- **Study notes**: Treat as provenance/support metadata, not runtime behavior.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/zfs/zfs.go`
- **Purpose**: Main Linux/FreeBSD ZFS storage driver implementation for `go.podman.io/storage` graphdriver API (layer create/mount/remove/status/metadata).
- **Important symbols/configuration**:
  - `init()` registers driver name `"zfs"` via `graphdriver.MustRegister`.
  - `Init(base, opt)` validates prerequisites (`zfs` binary, `/dev/zfs`), parses options (`fsname`, `mountopt`), resolves dataset, loads filesystem cache, returns naive diff wrapper.
  - `zfsOptions`: `fsName`, `mountPath`, `mountOptions`.
  - `Driver` fields: root `dataset`, options, mutex-protected `filesystemsCache`, mount refcounter `ctr`.
  - Creation path: `Create`/`create` supports base fs or clone-from-parent snapshot, optional quota via storage opt key `size`.
  - Mount lifecycle: `Get`/`Put` with refcounting, SELinux mount label formatting, optional `ro` remount logic.
  - Cleanup/remove: `Remove`, `DeferredRemove` (direct remove), `Cleanup` no-op.
  - Observability: `Status`, `Metadata`, zfs command debug logger wrapper.
- **Dependencies**:
  - External: `github.com/mistifyio/go-zfs/v4`, `golang.org/x/sys/unix`, `github.com/opencontainers/selinux/...`, `github.com/sirupsen/logrus`.
  - Podman storage internals: `graphdriver`, `mount`, `idtools`, `directory`, `driver.ParseDriverOption`, tempdir.
- **Integration role**: Backend implementation of container/image layer storage when driver is configured as ZFS; wrapped with naive diff/idmap updater to satisfy broader storage stack expectations.
- **Risks**:
  - Snapshot naming uses `time.Now().Nanosecond()`; collision risk under high concurrency.
  - Error matching on `zfs.Error.Stderr` suffix `"dataset already exists\n"` is brittle.
  - Cache coherence depends on in-process updates; external ZFS mutations can drift from cache.
  - Mount/unmount robustness relies on deferred cleanup and detach semantics; failures are mostly logged.
  - `parseStorageOpt` rejects unknown keys immediately, which may surprise callers with extra opts.
- **Study notes**:
  - Follow call chain: `Init` -> `Create/Get/Put/Remove`.
  - Compare mount label handling and UID/GID remap behavior for rootless/userns contexts.
  - Note partial interface support (`ListLayers` unsupported, `Dedup` no-op).

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/zfs/zfs_freebsd.go`
- **Purpose**: FreeBSD-specific helpers for ZFS driver.
- **Important symbols/configuration**:
  - `checkRootdirFs(rootdir)`: `Statfs` and byte-check `Fstypename` == `"zfs\0"`, else returns `ErrPrerequisites`.
  - `getMountpoint(id)`: identity mapping.
  - `detachUnmount(mountpoint)`: uses `unix.Unmount(..., unix.MNT_FORCE)` (commented as rough `MNT_DETACH` equivalent).
- **Dependencies**: `unix`, `logrus`, `graphdriver.ErrPrerequisites`.
- **Integration role**: Platform shim used by shared `zfs.go` flow for filesystem validation and unmount behavior.
- **Risks**:
  - Low-level byte checks on `Fstypename` are rigid and not self-documenting.
  - Forced unmount can hide active-use issues compared to graceful unmount.
- **Study notes**: Important to read alongside `zfs_linux.go`; only platform deltas live here.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/zfs/zfs_linux.go`
- **Purpose**: Linux-specific helpers for ZFS driver.
- **Important symbols/configuration**:
  - `checkRootdirFs(rootDir)`: uses `graphdriver.GetFSMagic`; requires `FsMagicZfs`, logs backing FS name on mismatch.
  - `getMountpoint(id)`: identity mapping.
  - `detachUnmount(mountpoint)`: `unix.Unmount(..., unix.MNT_DETACH)`.
- **Dependencies**: `graphdriver` fs-magic utilities, `unix`, `logrus`.
- **Integration role**: Linux platform shim invoked by common driver initialization/mount teardown code.
- **Risks**:
  - Depends on correct fs-magic detection for rootdir; unusual mount setups may mislead prerequisite checks.
  - Detach unmount may defer cleanup effects until refs fully drop in kernel.
- **Study notes**: Error logging here is stronger (`Error`) than FreeBSD path (`Debugf`) for missing ZFS root.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/zfs/zfs_unsupported.go`
- **Purpose**: Build guard for non-Linux/non-FreeBSD platforms.
- **Important symbols/configuration**:
  - Build tag: `//go:build !linux && !freebsd`.
  - Empty package file; no driver implementation.
- **Dependencies**: None.
- **Integration role**: Prevents unsupported-platform builds from pulling Linux/FreeBSD-specific code.
- **Risks**: On unsupported OS, consumers get no ZFS driver functionality by design.
- **Study notes**: Confirms portability boundary is explicit and compile-time enforced.

