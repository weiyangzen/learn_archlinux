# Research: sources/virtualization-containers/moby/daemon/graphdriver/copy/copy_test.go

Source group: `group-032422-b4d432fa1f33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/graphdriver/copy/copy.go`

**Purpose**
Implements Linux-only directory/file replication for graphdriver layers, preserving key metadata and hardlink relationships. Supports two strategies: deep content copy vs hardlinking.

**Important symbols and configuration**
- `type Mode` with `Content` and `Hardlink`: controls file duplication semantics in `DirCopy`.
- `DirCopy(srcDir, dstDir, copyMode, copyOpaqueXattrs)`:
  - Walks source tree, recreates entries by type (regular, dir, symlink, fifo/socket, device).
  - Preserves uid/gid, mode, timestamps, and selected xattrs.
  - Tracks `(dev, ino)` via `fileID` so repeated hardlinked source files stay hardlinked in destination.
- `copyRegular(...)`:
  - Fast-path attempts:
    - `unix.IoctlFileClone` (reflink-like clone).
    - `unix.CopyFileRange`.
  - Degrades by mutating `*copyWithFileClone` / `*copyWithFileRange` flags after unsupported/cross-device errors.
  - Final fallback: `legacyCopy` (`pools.Copy`).
- `copyXattr` and `doCopyXattrs`:
  - Always tries `"security.capability"`.
  - Optionally copies `"trusted.overlay.opaque"` (controlled by `copyOpaqueXattrs`).

**Dependencies**
- `github.com/moby/moby/v2/daemon/internal/system` for xattr and timestamp helpers (`Lgetxattr`, `Lsetxattr`, `Chtimes`, `LUtimesNano`).
- `golang.org/x/sys/unix` for clone/range copy, mkfifo/mknod.
- `github.com/moby/sys/userns` to avoid device-node creation in user namespace.
- `github.com/moby/moby/v2/pkg/pools` for buffered copy fallback.

**Integration role**
Core filesystem-copy primitive for storage-driver/layer operations where tar-like behavior is not enough: maintains hardlinks, ownership, timestamps, and overlay-specific metadata needed for correct layer semantics.

**Risks / edge cases**
- `doCopyWithFileRange` can loop forever if kernel returns `(n=0, err=nil)` before `amountLeftToCopy` reaches 0.
- Socket handling shares branch with FIFO and uses `Mkfifo`; this does not recreate socket semantics.
- `os.Link` / metadata ops can fail across mounts or under restricted capabilities.
- xattr copy silently ignores only `EOPNOTSUPP`; other xattr errors are fatal.
- Correct directory mtime restoration depends on deferred post-walk ordering (`dirsToSetMtimes`).

**Study notes**
- The adaptive booleans (`copyWithFileClone`, `copyWithFileRange`) are a per-run capability cache, reducing repeated syscall failures during one tree copy.
- Metadata order is deliberate: `chown` before `chmod`, and directory mtimes deferred until children are created.

---

## `sources/virtualization-containers/moby/daemon/graphdriver/copy/copy_test.go`

**Purpose**
Validates copy primitives for byte fidelity, metadata preservation, and hardlink preservation in `DirCopy`.

**Important tests**
- `TestCopy` / `TestCopyWithoutRange`:
  - Exercise `copyRegular` with fast paths enabled/disabled.
  - Confirms destination bytes equal source bytes.
- `TestCopyDir`:
  - Builds recursive random-mode tree (`populateSrcDir`).
  - Verifies copied entries preserve `Mode`, `Uid`, `Gid`, `Mtim`.
  - Checks inode differs when source/destination are on same device (content copy mode should not alias inode).
- `TestCopyHardlink`:
  - Source has two names linked to same inode.
  - After `DirCopy(..., Content, false)`, destination files are also hardlinked (same inode).

**Dependencies**
- `gotest.tools/v3/assert` and `cmp`.
- `daemon/internal/system` for setting file/dir times during fixture generation.
- `x/sys/unix` for direct `Stat` in hardlink checks.

**Integration role**
Regression safety net for graphdriver copy behavior, especially link and metadata semantics expected by layer/application filesystem logic.

**Risks / gaps in coverage**
- No direct coverage for symlinks, devices, FIFOs/sockets, xattr copy behavior, or user-namespace device suppression path.
- No tests for failure/degradation transitions (`EXDEV`, `ENOSYS`, clone ioctl unsupported).
- No assertion on atime preservation.
- Uses random metadata generation; deterministic seed is only used in `doCopyTest`, not in `populateSrcDir`.

**Study notes**
- `populateSrcDir` constructs broad mode permutations via `randomMode`, useful for permission-bit propagation checks.
- Hardlink test confirms inode topology preservation even when copy mode is `Content` (via `copiedFiles` map logic).

