# Research: sources/virtualization-containers/containerd/plugins/mount/fsview/erofs/erofs.go

Source group: `group-028576-a59b0c2b0f6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/plugins/mount/fsview/erofs/erofs.go`

### Purpose
Implements containerd `fsview` support for EROFS mounts by:
- registering an EROFS mount handler at init time,
- opening the EROFS image (and optional extra block devices),
- exposing a read-only filesystem view with symlink support,
- providing xattr lookup and whiteout detection helpers.

### Important symbols and configuration
- `init()`: Registers `FSHandler` with `HandleMount`, `Getxattr`, `IsWhiteout`.
- `handleMount(m mount.Mount) (fsview.View, error)`:
  - Gate: only handles `m.Type == "erofs"`; else returns `errdefs.ErrNotImplemented`.
  - Opens `m.Source` as primary device.
  - Parses mount options `device=<path>` for extra devices (for multi-device EROFS).
  - Uses `erofs.Open(f, opts...)`, with `erofs.WithExtraDevices(...)` when needed.
  - Requires returned FS to implement `fs.ReadLinkFS`; otherwise treated as unsupported.
  - Returns `*erofsView` carrying all open file closers.
- `type erofsView`:
  - Embeds `fs.ReadLinkFS` and owns `closers []io.Closer`.
  - `Close()` closes all opened devices and joins errors with `errors.Join`.
- `getxattr(f fs.File, name string) (string, bool)`:
  - Reads `f.Stat()`, casts `FileInfo.Sys()` to `*erofs.Stat`, and returns `Xattrs[name]`.
- `isWhiteout(fi fs.FileInfo) bool`:
  - Whiteout heuristic: char device mode and `Rdev == 0` on `*erofs.Stat`.

### Dependencies
- Internal/containerd:
  - `core/mount` for mount description.
  - `internal/fsview` for handler interface/registration.
  - `errdefs` for standardized “not implemented” signaling.
- External:
  - `github.com/erofs/go-erofs` for EROFS open/stat/xattr structures.
- Go stdlib:
  - `io`, `io/fs`, `os`, `strings`, `errors`, `fmt`.

### Integration role
Acts as plugin glue between containerd’s generic filesystem-view abstraction and EROFS-specific backend behavior. It enables higher-level snapshot/image logic to inspect EROFS content (including symlinks, xattrs, and whiteouts) without kernel mounts.

### Risks and edge cases
- `device=` option parsing is literal and permissive; malformed/duplicate entries are not validated beyond empty-string skip.
- `Close()` aggregates all close errors, including nils from successful closes; callers must handle joined error semantics.
- Behavior depends on `go-erofs` runtime type assertions (`*erofs.Stat`, `fs.ReadLinkFS`); incompatible library changes could break integration.
- Whiteout detection assumes OCI-style char-device-0 semantics; correctness depends on source image conventions.
- On open failure for any extra device, best-effort cleanup is done; still subject to partial close errors.

### Study notes
- This file is narrowly scoped and intentionally read-only: no mutation/write path.
- Good follow-up for deeper understanding:
  - inspect `fsview` interface expectations (how `View`, `Getxattr`, `IsWhiteout` are consumed),
  - compare with other fs handlers (e.g., overlay/tar-like backends) to see consistency of whiteout/xattr semantics,
  - verify how `device=` options are produced upstream in containerd mount setup.

