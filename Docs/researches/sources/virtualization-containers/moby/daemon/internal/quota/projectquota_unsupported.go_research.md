# Research: sources/virtualization-containers/moby/daemon/internal/quota/projectquota_unsupported.go

Source group: `group-032483-24748eea1031`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/internal/quota/errors.go`
- **Purpose:** Defines the package-level “quota unsupported” error type used across quota control implementations.
- **Important symbols/config:**
  - `ErrQuotaNotSupported` (singleton value) is the canonical exported error.
  - `errQuotaNotSupported` implements `error` and `errdefs.ErrNotImplemented` via `NotImplemented()`.
- **Dependencies:** `github.com/moby/moby/v2/errdefs` for typed error classification.
- **Integration role:** Lets callers detect unsupported quota functionality through Docker/Moby error taxonomy, not only string matching.
- **Risks:** Error text is fixed and user-facing; changing wording may affect tests/log expectations if any rely on exact string.
- **Study notes:** The interface assertion (`var _ ...`) is a compile-time contract that this error remains classified as “not implemented”.

## `sources/virtualization-containers/moby/daemon/internal/quota/projectquota.go`
- **Purpose:** Linux+cgo implementation of project quota management (primarily XFS ioctl/quotactl path) for per-directory container storage limits.
- **Important symbols/config:**
  - Build tag: `linux && !exclude_disk_quota && cgo`.
  - Global allocator state: `pquotaState{nextProjectID}` via `sync.Once` singleton.
  - Entry point: `NewControl(basePath)` validates support, initializes block device node, seeds/scans project IDs.
  - Core ops: `SetQuota`, `GetQuota`, `setProjectID`, `getProjectID`, `setProjectQuota`, `findNextProjectID`.
  - C constants/compat shims for missing kernel headers (`FS_IOC_FSGETXATTR`, `Q_XSETPQLIM`, etc.).
- **Dependencies:**
  - `golang.org/x/sys/unix` for `Stat`, `Mknod`, `Syscall(quotactl/ioctl)`, `Unlink`.
  - `github.com/moby/sys/userns` for user namespace gating.
  - `github.com/containerd/log` for debug logging.
  - `github.com/pkg/errors` for wrapped errors.
- **Integration role:** Supplies the real quota backend used by storage drivers (e.g., overlay-like drivers) to assign project IDs and enforce hard block limits.
- **Risks:**
  - Requires privileged operations (`mknod`, `quotactl`, ioctl); fails in userns/non-privileged contexts.
  - Global `nextProjectID` shared process-wide; correctness depends on serialized allocation and startup scanning behavior.
  - `quota.Size / 512` truncates to sectors; non-512-aligned sizes round down.
  - Leaves `backingFsBlockDev` path lifecycle to caller context; recreated each init.
  - `findNextProjectID` mutates `q.quotas` during init without `q` lock; likely safe only before concurrent use.
- **Study notes:** This is legacy XFS-specific plumbing with TODO for generic FS ioctls (`FS_IOC_FS{GET,SET}XATTR`) for broader/ext4-style support.

## `sources/virtualization-containers/moby/daemon/internal/quota/projectquota_test.go`
- **Purpose:** Integration-style tests validating quota support detection, enforcement, and retrieval on mounted XFS test images.
- **Important symbols/config:**
  - Build tag: `linux`.
  - `TestBlockDev` subtests:
    - quota disabled/enabled detection via `hasQuotaSupport`.
    - write under quota succeeds.
    - write over quota errors.
    - `GetQuota` returns configured size.
  - Uses wrappers `WrapMountTest` and `WrapQuotaTest`.
- **Dependencies:** `gotest.tools/v3/assert`, stdlib `os/io/errors/filepath`, helper functions from `testhelpers.go`.
- **Integration role:** Verifies end-to-end behavior against kernel/filesystem, not just unit-level logic.
- **Risks:**
  - Environment-sensitive: root, mount loopback, xfs tools/kernel support.
  - Over-quota write assertion is broad (`assert.ErrorContains(t, err, "")`), so exact failure mode is not strongly pinned.
- **Study notes:** Comments acknowledge ext4/CAP_SYS_RESOURCE behavior differences not yet handled.

## `sources/virtualization-containers/moby/daemon/internal/quota/projectquota_unsupported.go`
- **Purpose:** Stub implementation when disk quota feature is unavailable by build constraints.
- **Important symbols/config:**
  - Build tag: `(linux && exclude_disk_quota) || (linux && !cgo) || !linux`.
  - `NewControl`, `SetQuota`, `GetQuota` all return `ErrQuotaNotSupported`.
- **Dependencies:** Only package-local error symbol.
- **Integration role:** Keeps API shape stable across platforms/builds while signaling capability absence cleanly.
- **Risks:** Callers must handle unsupported errors correctly; otherwise feature may appear silently broken.
- **Study notes:** Pairing with `errors.go` ensures typed “not implemented” behavior even in fallback builds.

## `sources/virtualization-containers/moby/daemon/internal/quota/testhelpers.go`
- **Purpose:** Test scaffolding for creating/mounting XFS images and provisioning quota-capable test contexts.
- **Important symbols/config:**
  - Build tag: `linux && !exclude_disk_quota && cgo`.
  - `CanTestQuota`: requires UID 0 and `mkfs.xfs` in `PATH`.
  - `PrepareQuotaTestImage`: creates sparse 300MB image, formats with `mkfs.xfs -m crc=0,finobt=0`.
  - `WrapMountTest`: loop-mounts image with optional `prjquota`, creates backing device and test dir.
  - `WrapQuotaTest`: creates `Control` + subdir for quota operations.
- **Dependencies:** stdlib `os`, `os/exec`, `testing`; `golang.org/x/sys/unix` for unmount.
- **Integration role:** Provides repeatable kernel/filesystem setup so quota tests can exercise real system behavior.
- **Risks:**
  - Requires privileged host capabilities and external binaries.
  - Depends on host kernel XFS support (`/proc/fs/xfs`).
  - Cleanup robustness is important (mount/unmount/temp file removal).
- **Study notes:** Explicit mkfs options improve compatibility when userland xfsprogs is newer than kernel.

## `sources/virtualization-containers/moby/daemon/internal/quota/types.go`
- **Purpose:** Defines core data structures for quota API surface.
- **Important symbols/config:**
  - `Quota{Size uint64}`: currently only block-size limit input/output.
  - `Control{backingFsBlockDev, RWMutex, quotas map[path]projectID}`.
- **Dependencies:** `sync` for locking.
- **Integration role:** Shared contract between storage-driver callers and platform-specific implementations (`projectquota.go` / unsupported stub).
- **Risks:** `quotas` map stores only paths seen via `SetQuota`/startup scan; unknown paths will fail `GetQuota`.
- **Study notes:** Comment on `RWMutex` mentions protecting `nextProjectID`, but `nextProjectID` actually lives in global `pquotaState`; locking responsibility is split across types.

