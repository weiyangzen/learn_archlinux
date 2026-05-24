# Research: sources/virtualization-containers/moby/daemon/initlayer/setup_unix.go

Source group: `group-032432-28577b9d7e7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/initlayer/setup_unix.go`

### Purpose
Implements `initlayer.Setup(...)` for Linux/FreeBSD to pre-populate an init layer directory with canonical mount targets (`/proc`, `/sys`, `/dev/*`, `/etc/*`) used as a read-only top layer for containers. This isolates container runtime bind-mount plumbing from the writable container layer.

### Important symbols / configuration
- `func Setup(initLayerFs string, uid int, gid int) error`
  - `initLayerFs`: root path of the init layer filesystem tree.
  - `uid`, `gid`: ownership applied to created paths.
- Static path/type map drives creation behavior:
  - `"dir"`: create directory.
  - `"file"`: create file.
  - other string: treated as symlink target (used for `"/etc/mtab": "/proc/mounts"`).
- Pre-clean loop:
  - Splits each target path and calls `unix.Unlink(...)` on every cumulative component under init layer to remove stale file/symlink obstacles before (re)creating directory structure.

### Dependencies
- Stdlib: `os`, `filepath`, `strings`.
- `github.com/moby/sys/user`:
  - `MkdirAllAndChown(..., user.WithOnlyNew)` ensures recursive create + ownership, but only changes ownership on newly created entries.
- `golang.org/x/sys/unix`:
  - `unix.Unlink` for low-level unlink behavior.

### Integration role
This function is part of daemon init-layer preparation. The resulting directory is later used for bind mounts into container namespaces and shared by containers as a top-most read-only layer, reducing side effects and stabilizing runtime mount expectations.

### Risks / edge cases
- `f.Chown(uid, gid)` and `f.Close()` return values are ignored; potential silent ownership or close errors.
- `os.OpenFile(..., os.O_CREATE, 0o755)` does not include explicit write/read flags; relies on default behavior for create-only intent.
- `unix.Unlink` errors are ignored intentionally; this may hide unexpected filesystem state issues.
- Assumes fixed path set is sufficient; missing runtime-required mountpoints would fail later during container startup.
- Ownership correctness depends on caller-provided `uid/gid`; wrong values can break container access.

### Study notes
- The unlink-before-create pattern is defensive against file-vs-dir conflicts from previous runs.
- `user.WithOnlyNew` is significant: avoids chowning existing trees repeatedly (performance/safety).
- `"/etc/mtab" -> "/proc/mounts"` symlink encodes container mount table indirection without copying mutable mount data.


