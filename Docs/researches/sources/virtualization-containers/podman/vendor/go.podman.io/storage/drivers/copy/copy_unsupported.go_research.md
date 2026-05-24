# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/copy/copy_unsupported.go

Source group: `group-035740-07d84007ad1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/copy/copy_linux.go`

**Purpose**
- Linux + cgo implementation of directory/file copy for Podman storage drivers.
- Preserves inode/link semantics and filesystem metadata (ownership, perms, times, selected xattrs), with fast-copy fallbacks.

**Important symbols / configuration**
- Build tag: `//go:build cgo` (Linux-specific code paths via `x/sys/unix` + C `FICLONE` ioctl).
- `Mode`:
  - `Content`: copy bytes.
  - `Hardlink`: create hardlinks from source to destination.
- `CopyRegularToFile`:
  - Tries `FICLONE` (`ioctl`) first.
  - Falls back to `copy_file_range`.
  - Falls back again to buffered copy (`pools.Copy`).
  - Uses mutable flags `*copyWithFileRange`, `*copyWithFileClone` to disable unsupported paths after first failure.
- `DirCopy`:
  - `filepath.Walk` over source tree.
  - Handles regular files, dirs, symlinks, FIFOs, sockets, devices.
  - Tracks `(dev, ino)` via `fileID` to preserve hardlink topology within copied tree.
  - Copies metadata after content/link creation: `SafeLchown`, xattrs, chmod (non-symlink), atime/mtime.
  - Defers directory mtime restoration (`dirsToSetMtimes`) until walk ends.
- `doCopyXattrs`:
  - Always tries `security.capability`.
  - Copies `user.*` xattrs.
  - Copies `trusted.overlay.opaque` only when not rootless.

**Dependencies**
- Internal: `idtools`, `pools`, `system`, `unshare`.
- External/system: `golang.org/x/sys/unix`, syscall stat/timespec, Linux `ioctl(FICLONE)`, `copy_file_range`, `mknod/mkfifo`.

**Integration role**
- Core filesystem replication primitive used by storage/overlay workflows where fidelity of metadata and hardlinks matters (especially upper-layer copy-up style operations).
- Rootless-aware behavior avoids invalid device/xattr operations in user namespaces.

**Risks**
- `filepath.Walk` does not guarantee deterministic ordering across all environments; metadata timing logic relies on post-pass for directories.
- Global optimization flags in a single `DirCopy` run disable clone/range for subsequent files after specific errors, potentially reducing performance broadly.
- Rootless path silently skips device creation (`return nil` in device case), which may produce incomplete replicas for special files.
- Limited xattr scope (`security.capability`, `user.*`, conditional `trusted.overlay.opaque`) may miss other namespaces by design.

**Study notes**
- Pay attention to why chmod is after chown.
- Understand symlink timestamp handling (`LUtimesNano`) vs regular files.
- Review overlayfs opaque semantics (`trusted.overlay.opaque`) to understand why this key is singled out.

---

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/copy/copy_unsupported.go`

**Purpose**
- Non-Linux or non-cgo fallback implementation with reduced feature set and portability-first behavior.

**Important symbols / configuration**
- Build tag: `//go:build !linux || !cgo`.
- `Mode` only exposes `Content` (no `Hardlink` constant here).
- `DirCopy` ignores mode/xattr parameters and uses `chrootarchive.NewArchiver(nil).CopyWithTar`.
- `CopyRegularToFile` performs plain `io.Copy`.
- `CopyRegular` also delegates to `CopyWithTar`.

**Dependencies**
- Internal: `go.podman.io/storage/pkg/chrootarchive`.
- Stdlib: `io`, `os`.

**Integration role**
- Provides API-compatible stubs for platforms/builds where Linux-specific syscalls and metadata handling are unavailable.
- Keeps higher-level callers compiling with the same function signatures.

**Risks**
- Semantic mismatch vs Linux implementation:
  - No explicit hardlink mode behavior.
  - No explicit xattr/ownership/timestamp fidelity logic in this file.
  - Tar-based copy may differ in edge-case handling/performance.
- Unused parameters (`fileinfo`, optimization flags, mode/xattr args) can hide caller assumptions that only hold on Linux+cgo.

**Study notes**
- Compare behavior expectations in callers that pass `Hardlink` or rely on xattr-preserving copies.
- Treat this file as portability shim, not parity implementation.

