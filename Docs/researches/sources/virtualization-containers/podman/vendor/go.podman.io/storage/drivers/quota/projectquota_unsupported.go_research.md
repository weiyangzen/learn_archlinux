# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/quota/projectquota_unsupported.go

Source group: `group-035743-86877fb5bd05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/quota/projectquota.go`
- **Purpose**: Defines a shared filename constant `BackingFsBlockDeviceLink = "backingFsBlockDev"` used by quota drivers to place a block-device node link-like file under driver home.
- **Important symbols/config**: Single exported constant; acts as a contract between helper logic and filesystem-device setup code.
- **Dependencies**: None beyond package scope.
- **Integration role**: Referenced by quota setup code (notably `makeBackingFsDev` in supported implementation) to ensure consistent path naming.
- **Risks**: Renaming this constant breaks compatibility with existing on-disk expectations in driver home directories.
- **Study notes**: Small but central convention point; track all call sites before changing.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/quota/projectquota_supported.go`
- **Purpose**: Linux+cgo implementation of project quotas (primarily XFS-style) for container storage directories: assign project IDs, apply quota limits, and query limits/usage.
- **Important symbols/config**:
  - Build tag: `linux && !exclude_disk_quota && cgo`.
  - `Quota{Size, Inodes}`: hard/soft limits mapped in blocks/inodes.
  - `Control`: stateful manager (`backingFsBlockDev`, `nextProjectID`, `quotas`, `basePath`).
  - `projectIDsAllocatedPerQuotaHome = 10000`: range spacing for generated IDs.
  - Core methods: `NewControl`, `SetQuota`, `ClearQuota`, `GetQuota`, `GetDiskUsage`.
  - Internal ops: `setProjectQuota` (`quotactl` with `Q_XSETPQLIM`), `fsDiskQuotaFromPath` (`Q_XGETPQUOTA`), `getProjectID`/`setProjectID` (`FS_IOC_FS{GET,SET}XATTR`), `stripProjectInherit`, `findNextProjectID`, `makeBackingFsDev`.
- **Dependencies**:
  - cgo C headers (`linux/fs.h`, `linux/quota.h`, `linux/dqblk_xfs.h`) with fallback macro defs.
  - Go packages: `golang.org/x/sys/unix`, `syscall`, `os`, `filepath`, `sync`, `unsafe`, `logrus`.
  - Podman storage internal `directory.DiskUsage`.
- **Integration role**:
  - Provides the concrete quota backend for storage drivers (e.g., overlay) needing per-container dir limits.
  - Initializes from base path project ID (or generated fallback), validates quota functionality, tracks path→projectID map, and advances IDs.
  - Uses per-home block device node (`backingFsBlockDev`) as `quotactl` target.
- **Risks**:
  - **Concurrency**: `nextProjectID` increments without explicit locking; `sync.Map` protects map only, not ID allocation.
  - **State drift**: `quotas` is in-memory; process restart relies on `findNextProjectID` scanning only immediate child dirs.
  - **Filesystem assumptions**: legacy ioctl path; comments note future generic ioctl migration not yet done.
  - **Operational fragility**: requires privileges/device-node creation; failures in `mknod`, ioctl, or missing quota support surface at runtime.
  - **Correctness guardrails**: `SetQuota` requires empty target directory to avoid non-propagated IDs; caller misuse can fail late.
- **Study notes**:
  - Read `NewControl` flow first (ID seed → device node → probe quota set → inherit-flag cleanup → scan existing dirs).
  - Track unit semantics carefully: size converted to 512-byte blocks both for set/get.
  - Recovery logic for missing backing device (`ENOENT` recreate+retry) is a notable resilience point.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/quota/projectquota_unsupported.go`
- **Purpose**: Stub implementation when quotas are unavailable by build context.
- **Important symbols/config**:
  - Build tag: `!linux || exclude_disk_quota || !cgo`.
  - Mirrors exported API (`Quota`, `Control`, `NewControl`, `SetQuota`, `GetQuota`, `ClearQuota`) for compile-time compatibility.
  - Returns fixed errors for unsupported operations; `ClearQuota` is no-op.
- **Dependencies**: Only `errors` package.
- **Integration role**: Keeps higher-level storage code buildable across unsupported platforms/configs while failing fast at runtime for quota operations.
- **Risks**:
  - Callers must handle unsupported errors; otherwise quota expectations may silently degrade if errors are ignored.
  - API parity must stay aligned with supported file to avoid divergent behavior/signatures.
- **Study notes**:
  - Useful for cross-platform builds and tests; compare with supported file to verify interface stability.

