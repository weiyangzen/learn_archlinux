# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/quota/projectquota_unsupported.go

Source group: `group-037551-d5d6f51a2770`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/quota/projectquota.go`
- **Purpose**: Defines the stable filename (`backingFsBlockDev`) used to store a block-device node/link inside a driver’s home directory for quota operations.
- **Important symbol**: `BackingFsBlockDeviceLink` constant; consumed by supported quota implementation when creating/recreating the backing device node.
- **Dependencies**: None beyond package scope.
- **Integration role**: Shared naming contract across quota code paths so `quotactl` can target a predictable per-home block-device path.
- **Risks**: Low; changing this string would break compatibility with existing on-disk expectations and recovery logic.
- **Study notes**: Treat as an API constant for internal persistence/layout, not a cosmetic name.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/quota/projectquota_supported.go`
- **Purpose**: Linux+cgo implementation of XFS/ext-style project quota control for container storage directories (set/get limits and usage, project ID assignment, ID discovery).
- **Important symbols/configuration**:
  - Build gate: `//go:build linux && !exclude_disk_quota && cgo`.
  - Core types: `Quota{Size, Inodes}`, `Control{backingFsBlockDev,nextProjectID,quotas,basePath}`.
  - Key workflow: `NewControl` -> detect/start project ID -> create backing block dev -> test quota set -> clear top-level inherit flag -> scan existing dirs with `findNextProjectID`.
  - Key syscalls/ioctls: `SYS_QUOTACTL` (`Q_XSETPQLIM`, `Q_XGETPQUOTA`), `SYS_IOCTL` (`FS_IOC_FSGETXATTR`, `FS_IOC_FSSETXATTR`), `opendir/dirfd`.
  - Allocation rule: `projectIDsAllocatedPerQuotaHome = 10000`; fallback unique range derived from inode when base dir has projid 0.
- **Dependencies**:
  - C headers (`linux/fs.h`, `linux/quota.h`, `linux/dqblk_xfs.h`) and compatibility macro fallbacks.
  - Go packages: `golang.org/x/sys/unix`, `syscall`, `sync`, `os/path/filepath`, `logrus`, `go.podman.io/storage/pkg/directory`.
- **Integration role**:
  - Used by storage drivers (e.g., overlay) to enforce per-container disk/inode limits.
  - Maintains in-memory path->projectID mapping (`sync.Map`) and derives persistent state by scanning directories/project attrs.
  - Creates per-home block-device node to make `quotactl` calls against correct filesystem.
- **Risks**:
  - **Concurrency**: `nextProjectID` increment is not synchronized; concurrent `SetQuota` calls can race/duplicate IDs.
  - **State loss**: `quotas` map is memory-only; `GetQuota/GetDiskUsage` fail if path wasn’t loaded/stored in current process view.
  - **Filesystem assumptions**: behavior depends on quota-enabled backing FS and correct projid/inherit semantics; noncompliant mounts fail at runtime.
  - **Operational fragility**: manual top-level project assignment affects ID offsets; misconfiguration can collide with admin-managed IDs.
  - **Privilege/syscall surface**: relies on low-level ioctl/quotactl and mknod/rename; sensitive to kernel/container privileges and environment.
- **Study notes**:
  - Understand why top-level `PROJINHERIT` must be stripped to avoid all children sharing one ID.
  - Review recovery path for missing `backingFsBlockDev` (ENOENT retry) as an anti-drift mechanism.
  - Compare legacy XFS-specific path with TODO about generic FS_IOC_FS{GET,SET}XATTR and kernel >=4.5 direction.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/quota/projectquota_unsupported.go`
- **Purpose**: Stub implementation for unsupported builds, preserving API shape while returning explicit errors.
- **Important symbols/configuration**:
  - Build gate: `//go:build !linux || exclude_disk_quota || !cgo`.
  - Same public types (`Quota`, `Control`) and methods (`NewControl`, `SetQuota`, `GetQuota`, `ClearQuota`) as supported variant.
  - Error contract: `"filesystem does not support, or has not enabled quotas"`.
- **Dependencies**: only Go `errors`.
- **Integration role**: Compile-time fallback that lets higher layers compile everywhere and detect quota unavailability at runtime.
- **Risks**:
  - Callers must handle `NewControl` returning `nil,error`; misuse can cause nil deref paths in consumers.
  - `ClearQuota` no-op is safe but can hide logic assumptions if callers expect active quota tracking.
- **Study notes**:
  - This file is primarily interface compatibility glue; behavior testing should focus on caller-side fallback handling rather than internal logic.

