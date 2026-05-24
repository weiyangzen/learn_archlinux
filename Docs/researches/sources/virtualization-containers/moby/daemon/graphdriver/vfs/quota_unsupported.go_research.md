# Research: sources/virtualization-containers/moby/daemon/graphdriver/vfs/quota_unsupported.go

Source group: `group-032428-43865e42a402`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/graphdriver/vfs/copy_linux.go`
- **Purpose**: Linux-specific directory copy helper for the VFS graphdriver.
- **Important symbols/config**: `dirCopy(srcDir, dstDir)` delegates to `copy.DirCopy(..., copy.Content, false)`.
- **Dependencies**: `github.com/moby/moby/v2/daemon/graphdriver/copy`.
- **Integration role**: Bound to `CopyDir` in `driver.go`, used when creating child layers from parent layers.
- **Risks / study notes**: Behavior depends on `copy.DirCopy` semantics (`copy.Content`, last `false` flag) for metadata/xattr handling and failure modes.

### `sources/virtualization-containers/moby/daemon/graphdriver/vfs/copy_unsupported.go`
- **Purpose**: Non-Linux fallback for directory copy.
- **Important symbols/config**: Build tag `//go:build !linux`; `dirCopy` uses tar-stream copy via `chrootarchive.NewArchiver(user.IdentityMapping{}).CopyWithTar(...)`.
- **Dependencies**: `github.com/moby/go-archive/chrootarchive`, `github.com/moby/sys/user`.
- **Integration role**: Provides same `dirCopy` API as Linux build with a different backend.
- **Risks / study notes**: Tar-based copy may differ from Linux path in xattr/device handling and performance.

### `sources/virtualization-containers/moby/daemon/graphdriver/vfs/driver.go`
- **Purpose**: Core VFS graphdriver implementation (non-CoW, copy-up layering).
- **Important symbols/config**:
  - `CopyDir` var (overridable copy strategy).
  - Storage opts: `"size"` quota and `"vfs.xattrs=i_want_broken_containers"` escape hatch.
  - `Driver` fields: `home`, `idMapping`, `bestEffortXattrs`, embedded `driverQuota`.
  - `Init` returns `graphdriver.NaiveDiffDriver{ProtoDriver:d,...}`.
- **Dependencies**: `graphdriver`, `containerfs`, `quota`, `user`, `selinux/label`, `go-units`, `errdefs`, `pkg/errors`.
- **Integration role**:
  - Registers via `graphdriver.Register("vfs", Init)`.
  - Implements `graphdriver.ProtoDriver` lifecycle (`Create*`, `Get`, `Put`, `Remove`, `Exists`, etc.).
  - `NaiveDiffDriver` wraps it to provide diff/apply behavior.
- **Risks / study notes**:
  - No copy-on-write; layer creation copies full parent dir (slow/space-heavy).
  - `dir(id)` uses `filepath.Base(id)` to reduce path traversal risk, but ID collisions-by-base should be considered in upstream ID constraints.
  - SELinux label setup ignores errors from `InitLabels`/`SetFileLabel` path (best-effort behavior).
  - `bestEffortXattrs` explicitly allows potentially degraded container correctness.

### `sources/virtualization-containers/moby/daemon/graphdriver/vfs/quota_linux.go`
- **Purpose**: Linux quota support plumbing for VFS layers.
- **Important symbols/config**:
  - `driverQuota` holds `quotaCtl` and `quotaOpt`.
  - `setupDriverQuota` initializes `quota.NewControl(driver.home)` and warns on unexpected errors.
  - Methods: `setQuotaOpt`, `getQuotaOpt`, `setupQuota`, `quotaSupported`.
- **Dependencies**: `daemon/internal/quota`, `containerd/log`, `context`, `errors`.
- **Integration role**: Called from `Init` and create paths in `driver.go` to enforce per-layer size limits when supported.
- **Risks / study notes**:
  - Quota init failure (except unsupported) is warning-only; runtime may proceed without limits.
  - `setupQuota` assumes `quotaCtl` exists; correctness relies on callers checking support first.

### `sources/virtualization-containers/moby/daemon/graphdriver/vfs/quota_unsupported.go`
- **Purpose**: Non-Linux no-op/unsupported quota implementation.
- **Important symbols/config**: Build tag `//go:build !linux`; all quota paths return `quota.ErrQuotaNotSupported` or false/zero.
- **Dependencies**: `daemon/internal/quota`.
- **Integration role**: Preserves API surface so `driver.go` compiles cross-platform with predictable “unsupported” responses.
- **Risks / study notes**: `setupDriverQuota` returns `nil` but is called for side effects only; quota behavior is intentionally disabled.

### `sources/virtualization-containers/moby/daemon/graphdriver/vfs/vfs_test.go`
- **Purpose**: Linux-only tests for VFS driver behavior and xattr compatibility edge cases.
- **Important symbols/config**:
  - Build tag `//go:build linux`.
  - Graphtest suite hooks: `TestVfsSetup`/`Teardown`, create/snapshot/quota tests.
  - `TestXattrUnsupportedByBackingFS` mounts `ramfs` (no xattr support), applies tar diff containing `SCHILY.xattr.user.test`.
  - Validates default failure (`EOPNOTSUPP`) vs success with `vfs.xattrs=i_want_broken_containers`.
- **Dependencies**: `graphtest`, `graphdriver`, `mount`, `gotest.tools/assert`, tar/io/syscall/os/path/filepath.
- **Integration role**: Guards intended operator-facing behavior of the xattr “best-effort” opt and baseline VFS contract.
- **Risks / study notes**:
  - Requires mount permission; test skips under restricted environments.
  - Confirms that “best-effort xattrs” may trade correctness for progress but should preserve file content extraction.

