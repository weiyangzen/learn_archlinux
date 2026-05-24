# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/quota/projectquota_unsupported.go

Source group: `group-028014-68e8593ab107`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/quota/projectquota.go`
- **Purpose**: Defines `BackingFsBlockDeviceLink` (`"backingFsBlockDev"`), the filename used under a driver home directory for the synthetic block-device node used by quota operations.
- **Important symbols/config**: `const BackingFsBlockDeviceLink`.
- **Dependencies**: None in this file.
- **Integration role**: Shared constant consumed by quota implementation (`makeBackingFsDev`) to create/locate the device node path consistently.
- **Risks**: Constant/path-name change would break compatibility with existing on-disk layout and recovery behavior.
- **Study notes**: This file is intentionally tiny; the constant is part of persistent filesystem state conventions.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/quota/projectquota_supported.go`
- **Purpose**: Linux+cgo implementation of project quotas (primarily XFS-style ioctls) for container storage directories.
- **Important symbols/config**:
  - Build tag: `linux && !exclude_disk_quota && cgo`.
  - Types: `Quota{Size, Inodes}`, `Control{backingFsBlockDev,nextProjectID,quotas,basePath}`.
  - Core APIs: `NewControl`, `SetQuota`, `GetQuota`, `GetDiskUsage`, `ClearQuota`.
  - Internal ops: `getProjectID`, `setProjectID`, `stripProjectInherit`, `findNextProjectID`, `setProjectQuota`, `makeBackingFsDev`.
  - Allocation policy: `projectIDsAllocatedPerQuotaHome = 10000`; fallback ID range from inode via `generateUniqueProjectID`.
- **Dependencies**:
  - Go: `os`, `filepath`, `sync.Map`, `syscall`, `unsafe`, `math`.
  - Syscalls: `golang.org/x/sys/unix` (`quotactl`, `ioctl`, `mknod`, `rename`, etc.).
  - C headers/macros via cgo: quota/ioctl structures and constants, with compatibility `#ifndef` fallbacks.
  - External packages: `github.com/sirupsen/logrus`, `go.podman.io/storage/pkg/directory`.
- **Integration role**:
  - Storage drivers (e.g., overlay) call `NewControl(basePath)` once, then `SetQuota(targetPath, quota)` for new empty container dirs.
  - Maintains in-memory mapping `path -> projectID`; reads current limits/usage via project quota queries.
  - Creates/refreshes `backingFsBlockDev` node in storage home so `quotactl` can target backing filesystem.
- **Risks**:
  - **Concurrency**: `nextProjectID` increment in `SetQuota` is not mutex-protected; concurrent calls can race/collide despite `sync.Map`.
  - **Operational requirements**: Needs Linux quota support + privileges for `mknod`/quota syscalls; failures can be environment-driven.
  - **Scope assumptions**: `SetQuota` requires empty target directory; non-empty dirs are rejected.
  - **State coupling**: `GetQuota`/`GetDiskUsage` require map entry; paths not discovered by init scan or current process may return “quota not found”.
  - **Filesystem specificity**: Comments note legacy XFS ioctls; portability to ext4/generic quota ioctls is TODO.
- **Study notes**:
  - `stripProjectInherit` on top-level base path is critical: prevents all child dirs from inheriting one shared project ID.
  - `findNextProjectID` only scans immediate subdirectories of `basePath`.
  - ENOENT handling in `setProjectQuota` tries to recreate missing backing device node and retry once.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/quota/projectquota_unsupported.go`
- **Purpose**: Stub implementation when quota support is unavailable.
- **Important symbols/config**:
  - Build tag: `!linux || exclude_disk_quota || !cgo`.
  - Defines same public API (`Quota`, `Control`, `NewControl`, `SetQuota`, `GetQuota`, `ClearQuota`).
- **Dependencies**: Standard `errors` package only.
- **Integration role**: Keeps caller code buildable across platforms/configs while failing fast at runtime with consistent error text.
- **Risks**: Feature silently absent unless caller checks `NewControl` error and handles fallback behavior correctly.
- **Study notes**: API parity with supported file is deliberate; platform selection is entirely via Go build tags.

