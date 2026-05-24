# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/plugins/snapshots/overlay/overlayutils/check.go

Source group: `group-033205-3cd62704144a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/plugins/snapshots/overlay/overlayutils/check.go`

**Purpose**
- Linux-only capability probes for overlay snapshotter prerequisites in containerd.
- Performs runtime checks (actual test mounts), not just kernel version checks, to handle distro backports and namespace-specific behavior.

**Important Symbols / Configuration**
- `SupportsMultipleLowerDir(d string) error`
  - Verifies overlay mount with `lowerdir=a:b` works (required by overlay snapshotter layering model).
- `Supported(root string) error`
  - High-level readiness check: ensures `root` exists, backing fs supports `d_type`, and multiple lowerdirs are supported.
- `IsPathOnTmpfs(d string) bool`
  - `statfs` probe against `TMPFS_MAGIC` (`tmpfsMagic = 0x01021994`).
- `NeedsUserXAttr(d string) (bool, error)`
  - Decides whether to add overlay mount option `userxattr` in user namespaces.
  - Logic:
    - host namespace: `false`
    - tmpfs: `false`
    - kernel >= 5.11: `true` fast-path
    - otherwise slow-path probe by attempting overlay mount with `userxattr`.
- `SupportsIDMappedMounts() (bool, error)`
  - Detects overlay idmapped mount support:
    - kernel >= 5.19 fast-path => `true`
    - otherwise slow-path using `GetUsernsFD`, `IDMapMountWithAttrs`, overlay mount, and uid/gid mapping verification on merged dir.
  - Caller contract: only treat `(true, nil)` as supported.

**Dependencies**
- containerd internals:
  - `core/mount` for mount helpers and userns fd/idmap mount wrappers.
  - `pkg/kernelversion` for version gating.
- external:
  - `github.com/moby/sys/userns` for userns detection.
  - `github.com/containerd/continuity/fs` for `SupportsDType`.
  - `golang.org/x/sys/unix` + `syscall` for low-level mount/stat/unmount.
  - `github.com/containerd/log` for warn/debug logging on cleanup/probe failures.

**Integration Role**
- Used by overlay snapshotter and downstream consumers to gate feature flags and mount option selection before actual snapshot operations.
- Reduces false assumptions from kernel version alone by including behavioral probes.

**Risks / Edge Cases**
- Probe functions perform real mounts/chowns/unmounts; require sufficient privileges and can fail with environmental constraints (seccomp, restricted containers, mount permissions).
- Temporary directory lifecycle has multiple deferred cleanups; failures are logged but not always fatal.
- `SupportsIDMappedMounts` intentionally returns errors for unsupported/permission/system call failures; callers must not interpret `err != nil` as hard failure of runtime unless policy requires it.
- Kernel-version fast paths can mispredict only if version parsing fails; slow paths cover many backports but not all policy restrictions.

**Study Notes**
- This file favors “feature detection by operation” over static version checks, with version checks used only as optimistic fast paths.
- `NeedsUserXAttr` captures nuanced distro behavior: old Ubuntu/Debian kernels may allow userns overlay without `userxattr`.
- `SupportsIDMappedMounts` validates correctness beyond mount success by checking mapped ownership on merged view, reflecting overlay’s partial idmap support caveat.

