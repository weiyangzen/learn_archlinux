# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/copy/copy_unsupported.go

Source group: `group-028011-ba4a69c5e330`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/copy/copy_linux.go`

**Purpose**
Implements Linux+cgo-optimized file and directory copy for container storage layers, preserving metadata (ownership, mode, times, xattrs), handling special file types, and optionally using hardlinks.

**Important symbols/configuration**
- `//go:build cgo`: this implementation is selected only when cgo is enabled.
- `Mode`:
  - `Content`: copy bytes.
  - `Hardlink`: hardlink regular files instead of copying.
- `CopyRegularToFile`:
  - Fast path order: `FICLONE` ioctl (reflink) -> `copy_file_range` -> legacy stream copy.
  - Mutates feature flags (`*copyWithFileClone`, `*copyWithFileRange`) after runtime failures to avoid repeated unsupported syscalls.
- `DirCopy`:
  - `filepath.Walk` over source tree.
  - Handles regular files, dirs, symlinks, FIFOs, sockets, devices.
  - Deduplicates repeated source inodes via `copiedFiles map[fileID]string` to recreate hardlink topology when `Mode=Content`.
  - Preserves metadata: `SafeLchown`, optional xattrs, chmod (non-symlink), atime/mtime with symlink-aware paths.
  - Defers directory mtime restoration (`dirsToSetMtimes`) so child creation does not clobber final dir timestamps.
- `doCopyXattrs`:
  - Always tries `security.capability`.
  - Copies all `user.*`.
  - Copies `trusted.overlay.opaque` only when not rootless.

**Dependencies**
- Stdlib: `os`, `syscall`, `filepath`, `time`, `container/list`, `io`, `strings`.
- `golang.org/x/sys/unix`: low-level Linux syscalls (`CopyFileRange`, `Mknod`, `Mkfifo`, ioctl).
- Podman storage internals:
  - `idtools.SafeLchown`
  - `system` xattr/time wrappers (`Lgetxattr`, `Lsetxattr`, `Llistxattr`, `Chtimes`, `LUtimesNano`)
  - `unshare.IsRootless`
  - `pools.Copy` for buffered fallback copy.

**Integration role**
Core copy primitive for storage-driver layer operations where filesystem semantics matter (overlay metadata, capabilities, hardlink preservation, special nodes). Balances performance (reflink/range copy) with portability/fallback behavior.

**Risks / edge cases**
- Global per-run downgrade flags mean one failure (e.g., cross-device `EXDEV`) disables fast path for remaining files.
- `filepath.Walk` is lexical; large trees may be slow and memory for `copiedFiles` grows with unique regular inodes.
- Device creation skipped in rootless mode (intentional), so destination may not be fully equivalent for privileged-only node types.
- Unknown file modes hard-fail copy.
- Metadata operations can fail under limited permissions/capabilities, causing full operation failure.

**Study notes**
- The deferred directory timestamp logic is key for correctness.
- Hardlink semantics differ by mode:
  - `Mode=Hardlink`: link source->dest directly.
  - `Mode=Content`: copy first occurrence, then link duplicates inside destination.
- Overlay-specific xattr (`trusted.overlay.opaque`) shows tight coupling to container layer correctness.

---

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/copy/copy_unsupported.go`

**Purpose**
Provides non-Linux or non-cgo fallback implementation with minimal API compatibility for the same `copy` package.

**Important symbols/configuration**
- `//go:build !linux || !cgo`: selected outside Linux+cgo.
- `Mode` only defines `Content`; no `Hardlink` support here.
- `DirCopy`: delegates to `chrootarchive.NewArchiver(nil).CopyWithTar`.
- `CopyRegularToFile`: simple `io.Copy` from source to destination file.
- `CopyRegular`: also tar-based copy via `CopyWithTar`.

**Dependencies**
- Stdlib: `io`, `os`.
- `go.podman.io/storage/pkg/chrootarchive` for tar-based archival copy behavior.

**Integration role**
Maintains cross-platform buildability and functional copying when Linux-specific syscalls/xattr handling are unavailable.

**Risks / edge cases**
- Feature gap vs Linux path: no explicit hardlink mode, no direct reflink/copy_file_range optimization.
- Tar-based copy may differ in metadata fidelity/performance from syscall-level Linux path.
- Parameters `copyWithFileRange`/`copyWithFileClone` are accepted for signature compatibility but effectively unused.

**Study notes**
- This file exists primarily for build-tag split and API continuity.
- Behavior differences across build targets are substantial; callers relying on Linux-specific semantics should account for fallback limitations.

