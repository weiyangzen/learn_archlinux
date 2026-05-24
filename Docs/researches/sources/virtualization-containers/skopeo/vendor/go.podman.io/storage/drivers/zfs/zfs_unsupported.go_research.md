# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/zfs/zfs_unsupported.go

Source group: `group-037554-14fc074d8034`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/zfs/MAINTAINERS`
- **Purpose**: ownership/contact metadata for this vendored ZFS driver subtree.
- **Important symbols/config**: none (plain text maintainer list).
- **Dependencies**: none.
- **Integration role**: helps route bug reports/reviews upstream (Mic92, baloose).
- **Risks**: maintainer info can drift in vendored copies.
- **Study notes**: treat as governance metadata, not runtime behavior.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/zfs/zfs.go`
- **Purpose**: core ZFS graphdriver implementation (init, layer create/remove, mount lifecycle, metadata/status, quota handling).
- **Important symbols/configuration**:
  - `init()` registers driver name `"zfs"` via `graphdriver.MustRegister`.
  - `zfsOptions`: `fsName`, `mountPath`, `mountOptions`.
  - Driver options parser accepts `zfs.fsname`/`fsname`, `zfs.mountopt`/`mountopt`; unknown options error.
  - Storage opt parser supports only `size` (mapped to ZFS `quota`).
  - `Driver` fields: root dataset, filesystem cache (`map[string]bool` + mutex), mount refcounter.
  - `Create`/`create`: filesystem create or clone-from-parent snapshot, mountpoint prep, SELinux mount labeling, ownership fixups.
  - `Get`/`Put`: reference-counted mount/unmount, read-only remount path.
- **Dependencies**:
  - ZFS control: `github.com/mistifyio/go-zfs/v4`, `/dev/zfs`, `zfs` CLI presence.
  - Podman storage internals: `graphdriver`, `driver.ParseDriverOption`, refcounter, mount helpers.
  - OS/syscalls: `golang.org/x/sys/unix`.
  - Security/labels: `opencontainers/selinux` mount label formatting.
- **Integration role**:
  - This is the main backend used when storage driver is set to ZFS.
  - Wrapped with `graphdriver.NewNaiveDiffDriver(...)`, so diff/layer-id-map behaviors are delegated to shared “naive” implementations while ZFS handles mount/dataset primitives.
- **Risks**:
  - Snapshot naming uses `time.Now().Nanosecond()`; collision probability is low but non-zero under high concurrency.
  - Recovery path checks `zfs.Error.Stderr` suffix `"dataset already exists\n"`; brittle to upstream message format changes/localization.
  - `parseStorageOpt` rejects any extra storage keys, which can cause strict-fail behavior on broader configs.
  - `filesystemsCache` is in-memory only; correctness relies on initialization scan + mutation discipline.
  - Mount cleanup paths are best-effort with warnings; stale mountpoint dirs can remain after partial failures.
- **Study notes**:
  - Verify how callers pass `opts.StorageOpt` and `MountOpts.Options`, especially mixed defaults vs explicit `ro`.
  - Cross-check behavior of quota units/validation in `go-zfs` property setting.
  - Review caller expectations for `ListLayers` (`ErrNotSupported`) and deferred remove semantics (direct remove).

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/zfs/zfs_freebsd.go`
- **Purpose**: FreeBSD-specific helpers used by shared `zfs.go`.
- **Important symbols/configuration**:
  - `checkRootdirFs`: validates rootdir filesystem type is `zfs` using `unix.Statfs` and `Fstypename`.
  - `detachUnmount`: uses `unix.Unmount(..., unix.MNT_FORCE)` (FreeBSD equivalent to detach-like behavior).
  - `getMountpoint(id)` returns `id` unchanged.
- **Dependencies**: `unix` syscalls, `graphdriver.ErrPrerequisites`, `logrus`.
- **Integration role**: provides platform implementations for build-tag-selected shared logic.
- **Risks**:
  - Magic-byte check on `Fstypename` is low-level and assumes expected layout.
  - Force unmount may hide busy-mount issues by aggressively detaching.
- **Study notes**: compare with Linux path to understand portability constraints and unmount semantics differences.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/zfs/zfs_linux.go`
- **Purpose**: Linux-specific helpers used by shared `zfs.go`.
- **Important symbols/configuration**:
  - `checkRootdirFs`: validates backing FS magic equals `graphdriver.FsMagicZfs`; logs resolved fs name when not ZFS.
  - `detachUnmount`: uses `unix.MNT_DETACH`.
  - `getMountpoint(id)` returns `id`.
- **Dependencies**: `graphdriver.GetFSMagic`, `graphdriver.FsNames`, `unix`, `logrus`.
- **Integration role**: Linux platform gatekeeping before dataset lookup/driver init.
- **Risks**:
  - Prerequisite failure if rootdir is not on ZFS, even if some ZFS datasets exist elsewhere.
- **Study notes**: useful entrypoint for diagnosing “no zfs dataset found for rootdir” startup failures.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/zfs/zfs_unsupported.go`
- **Purpose**: compile-time stub for non-Linux/non-FreeBSD targets.
- **Important symbols/configuration**: build tag `!linux && !freebsd`, empty package body.
- **Dependencies**: none.
- **Integration role**: prevents accidental inclusion of ZFS driver code on unsupported OSes.
- **Risks**: none in-file; runtime availability is entirely platform-gated by build constraints.
- **Study notes**: confirms support scope is explicitly limited to Linux and FreeBSD.

