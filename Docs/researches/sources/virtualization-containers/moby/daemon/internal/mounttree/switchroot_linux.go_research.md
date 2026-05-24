# Research: sources/virtualization-containers/moby/daemon/internal/mounttree/switchroot_linux.go

Source group: `group-032473-2edf5957869d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/internal/mounttree/switchroot_linux.go`

**Purpose**
- Implements Linux root-switching for Moby daemon internals.
- Primary path uses `pivot_root` for a cleaner mount-tree transition.
- Falls back to `chroot` when bind-mount or pivot flow cannot be completed.

**Important Symbols / Behavior**
- `SwitchRoot(path string) error`
  - Ensures `path` is a mountpoint (`mountinfo.Mounted`; if not, `mount.Mount(..., "bind", "rbind,rw")`).
  - Creates temp `pivotDir` under `path` for old-root placement during `pivot_root`.
  - Executes `unix.PivotRoot(path, pivotDir)`.
  - After pivot:
    - Rewrites `pivotDir` to `/<basename>` (location of old root in new namespace).
    - `unix.Chdir("/")`.
    - Marks old-root subtree private: `unix.Mount("", pivotDir, "", MS_PRIVATE|MS_REC, "")`.
    - Detaches old root: `unix.Unmount(pivotDir, MNT_DETACH)`.
  - Deferred cleanup handles unmount/remove of temp pivot directory and preserves first error.
- `realChroot(path string) error`
  - Fallback: `unix.Chroot(path)` then `unix.Chdir("/")`.

**Dependencies**
- `github.com/moby/sys/mount` for bind-mount operation.
- `github.com/moby/sys/mountinfo` to detect mountpoint status.
- `golang.org/x/sys/unix` for `PivotRoot`, `Chroot`, `Mount`, `Unmount`, `Chdir`.
- `os`, `filepath`, `fmt` for temp dir and error handling.

**Integration Role**
- Low-level mount-namespace/rootfs transition utility likely used during container rootfs setup/extraction paths.
- Encapsulates kernel-level root switch semantics plus cleanup, reducing call-site complexity.

**Risks / Edge Cases**
- Requires privileges/capabilities (`CAP_SYS_ADMIN`) and correct mount namespace context.
- Comment notes caller must set parent propagation mode beforehand; otherwise propagation side effects can leak to other namespaces.
- Fallback to `chroot` is weaker isolation than successful `pivot_root` (old root handling differs).
- Cleanup path is careful but still sensitive to mount state races or unexpected mount failures.
- Uses `MNT_DETACH` (lazy unmount): practical, but delayed release may complicate debugging of lingering mounts.

**Study Notes**
- Key design pattern: prefer `pivot_root` + private old-root unmount; use `chroot` only as compatibility fallback.
- Important subtlety: after pivot, old root is reachable at `/<pivot temp basename>`, not original host path.
- Propagation control (`MS_PRIVATE|MS_REC`) before unmounting old root is a critical containment step.

