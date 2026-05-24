# Research: sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/internal/mounttree/switchroot_linux.go

Source group: `group-033720-eb5da68e266e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/internal/mounttree/switchroot_linux.go`

**Purpose**
- Implements Linux root switch for archive/extraction workflows by making `path` the effective `/`.
- Prefers `pivot_root` (clean old-root detachment) and falls back to `chroot` if needed.

**Important symbols / configuration**
- `SwitchRoot(path string) error`
- `realChroot(path string) error`
- `mountinfo.Mounted(path)`: checks whether target is a mountpoint.
- `mount.Mount(path, path, "bind", "rbind,rw")`: bind-mounts target onto itself if needed.
- `unix.PivotRoot(path, pivotDir)`: moves old root into temp dir under new root.
- `unix.Mount("", pivotDir, "", unix.MS_PRIVATE|unix.MS_REC, "")`: prevents propagation before unmount.
- `unix.Unmount(pivotDir, unix.MNT_DETACH)`: lazy-detaches old root.
- `unix.Chroot`, `unix.Chdir("/")`: fallback and cwd normalization.

**Dependencies**
- Stdlib: `fmt`, `os`, `filepath`.
- Moby sys libs: `github.com/moby/sys/mount`, `github.com/moby/sys/mountinfo`.
- Syscalls: `golang.org/x/sys/unix`.

**Integration role**
- Low-level mount-namespace/rootfs isolation utility inside `go-archive` internals.
- Ensures extraction logic can operate against a controlled root and avoids exposing prior root after pivot.

**Risks / edge cases**
- Privilege-sensitive: requires kernel support and typically `CAP_SYS_ADMIN`; behavior varies in restricted/user namespaces.
- Propagation safety is delegated to caller (explicitly documented); wrong parent propagation setup can leak mount events.
- Deferred cleanup tries to assign cleanup errors to `err`, but function has unnamed return; cleanup failures on success path may be dropped.
- In failed `PivotRoot` cleanup path, error wrapping appears to return the pivot error even when `os.Remove(pivotDir)` fails (likely misleading error source).
- Fallback to `chroot` is weaker isolation than `pivot_root` (old mounts may remain reachable via other paths/fds).

**Study notes**
- `pivot_root` + private old-root remount + detach is the stronger pattern for container-like filesystem isolation.
- `chroot` is compatibility fallback, not equivalent security boundary.
- The temp `.pivot_root*` directory lifecycle is central: create under target root, pivot into it, then unmount/remove to hide old root.

