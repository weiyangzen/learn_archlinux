# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/btrfs/dummy_unsupported.go

Source group: `group-028010-b7e50de29952`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/btrfs/btrfs.go`

- **Purpose**: Full Linux+cgo Btrfs graphdriver implementation for `go.podman.io/storage`, including layer create/snapshot/delete, quota control, and driver registration via `init() -> MustRegister("btrfs", Init)`.
- **Important symbols/config**:
  - `Init(home, options)`: validates filesystem magic (`FsMagicBtrfs`), prepares `subvolumes/`, sets mount private, parses driver opts.
  - `btrfsOptions{minSpace,size}` + `parseOptions`: supports `min_space` and `size`; rejects `mountopt`/unknown keys.
  - `Driver` fields: `home`, `options`, `quotaEnabled`, `once` (lazy quota status detection).
  - Subvolume ops via ioctls: `subvolCreate`, `subvolSnapshot`, `subvolDelete`, `isSubvolume`.
  - Quota/qgroup ops: `enableQuota`, `qgroupStatus`, `subvolLookupQgroup`, `subvolLimitQgroup`, `subvolRescanQuota`.
  - Layer APIs: `Create/CreateReadWrite/CreateFromTemplate`, `Get/Put`, `Remove`, `Exists`, `ListLayers`.
- **Dependencies**:
  - C headers/ioctls: `<btrfs/ioctl.h>`, `<btrfs/ctree.h>`, `<dirent.h>`, Linux syscall interface.
  - Go libs: `golang.org/x/sys/unix`, `go-units`, SELinux relabel (`opencontainers/selinux`), Podman storage internal packages (`graphdriver`, `mount`, `fileutils`, `directory`, `system`, etc.).
- **Integration role**:
  - Serves as one backend in the storage-driver plugin system; wrapped by `graphdriver.NewNaiveDiffDriver(...)`.
  - Persists per-layer quota metadata in `home/quotas/<id>` and layer data in `home/subvolumes/<id>`.
- **Risks / edge cases**:
  - Heavy ioctl/C interop increases kernel/lib compatibility sensitivity.
  - Recursive subvolume deletion and qgroup cleanup can partially fail (some errors logged, not always fatal).
  - Quota behavior depends on runtime kernel/qgroup state; lazy `once` update may hide later state changes.
  - Fallback deletion path (`EnsureRemoveAll`) when quota/subvol destroy fails may behave differently by privilege/kernel.
- **Study notes**:
  - Read create/remove path together with quota persistence (`quotas/`) to understand re-application in `Get`.
  - Track build-tag coupling with `version.go` and unsupported stub file for platform behavior.
  - Verify semantics of `BTRFS_IOC_QGROUP_CREATE` usage in delete flow when auditing quota cleanup correctness.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/btrfs/dummy_unsupported.go`

- **Purpose**: Build-tag stub for non-`linux` or non-`cgo` builds (`//go:build !linux || !cgo`).
- **Important symbols/config**: Defines only package `btrfs`; intentionally no driver implementation/registration.
- **Dependencies**: None beyond Go package declaration.
- **Integration role**: Prevents Linux+cgo-specific source from compiling on unsupported targets; keeps package presence for build graph.
- **Risks**:
  - If higher-level code expects Btrfs symbols unconditionally on unsupported targets, compile/link issues must be handled elsewhere.
- **Study notes**:
  - Confirm surrounding storage-driver selection uses build tags/runtime checks so unsupported builds do not reference missing functions.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/btrfs/version.go`

- **Purpose**: Exposes Btrfs library/build version constants from C headers for `Driver.Status()`.
- **Important symbols/config**:
  - Build tag: `linux && cgo`.
  - C fallback defines:
    - `BTRFS_LIB_VERSION` default `-1` if missing.
    - `BTRFS_BUILD_VERSION` default `"-"` if missing.
  - Go wrappers: `btrfsBuildVersion() string`, `btrfsLibVersion() int`.
- **Dependencies**: `<btrfs/version.h>` via cgo.
- **Integration role**: Supplies optional diagnostic/status metadata (`Build Version`, `Library Version`) for compatibility visibility.
- **Risks**:
  - Header-version drift handled by fallbacks, but reported values may be placeholders (`-`/`-1`) and not actionable.
- **Study notes**:
  - `Status()` in `btrfs.go` already filters placeholder values; useful to inspect when troubleshooting host btrfs userspace mismatch.

