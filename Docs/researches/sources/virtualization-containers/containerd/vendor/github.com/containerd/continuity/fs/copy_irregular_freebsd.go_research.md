# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/copy_irregular_freebsd.go

Source group: `group-028751-72a4e98ef976`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/copy.go`
- **Purpose:** Cross-platform directory copy entrypoint (`CopyDir`) and recursive walker (`copyDirectory`) that preserves metadata, xattrs, links, and special files via OS-specific helpers.
- **Important symbols/config:** `XAttrErrorHandler`, `WithXAttrErrorHandler`, `WithAllowXAttrErrors`, `WithXAttrExclude`, inode map for hardlink preservation, `dirReader` chunked iteration.
- **Dependencies:** `copyFile`, `copyFileInfo`, `copyXAttrs`, `copyIrregular`, `getLinkSource`; stdlib `os`, `filepath`, `io`; containerd `log`.
- **Integration role:** Core orchestrator used by higher-level snapshot/layer logic to materialize filesystem trees with best-effort fidelity.
- **Risks:** Behavior depends on platform helper correctness; default xattr failures are fatal; unsupported file modes only warn and skip; recursive copy can partially apply before error.
- **Study notes:** `entry.Info()` (follows symlink metadata) plus explicit symlink branch is subtle; metadata/xattrs are copied after content/symlink creation.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/copy_darwin.go`
- **Purpose:** Darwin file-copy fast path using CoW cloning.
- **Important symbols/config:** `copyFile` uses `unix.Clonefile(..., CLONE_NOFOLLOW)`; fallback only on `ENOTSUP`/`EXDEV`.
- **Dependencies:** `golang.org/x/sys/unix`, shared `openAndCopyFile`.
- **Integration role:** Platform override for efficient file duplication in `CopyFile`.
- **Risks:** Non-fallback clone errors are hard failures; clone semantics may differ from byte copy on some FS features.
- **Study notes:** Explicit no-follow reduces symlink surprises during clone.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/copy_irregular_freebsd.go`
- **Purpose:** Create special files (device/pipe/socket) on FreeBSD.
- **Important symbols/config:** `copyIrregular`; `*syscall.Stat_t` extraction; `rDev` is `uint64` on FreeBSD.
- **Dependencies:** `syscall.Mknod`, `os.FileInfo`.
- **Integration role:** Called from `copyDirectory` for non-regular, non-symlink nodes.
- **Risks:** Requires privileges; wrong `Stat_t` type fails; mknod for sockets/pipes may behave differently across environments.
- **Study notes:** FreeBSD-specific `rDev` typing is the main divergence from other Unix.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/copy_irregular_unix.go`
- **Purpose:** Non-FreeBSD Unix special-file copier.
- **Important symbols/config:** `copyIrregular`; `rDev int`; build tag `!windows && !freebsd`.
- **Dependencies:** `syscall.Mknod`.
- **Integration role:** Default Unix implementation for irregular node recreation.
- **Risks:** Privilege and filesystem policy failures likely; type conversion assumptions on `Rdev`.
- **Study notes:** Mirrors FreeBSD variant with only device-number type differences.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/copy_linux.go`
- **Purpose:** Linux optimized file/metadata/xattr copy; preserves sparse holes with `SEEK_DATA/SEEK_HOLE`.
- **Important symbols/config:** `maxCopyChunk`, `copyFile` sparse algorithm, fallbacks on `EOPNOTSUPP/ENOTSUP/EINVAL/EXDEV/ENOSYS`; Linux `copyFileInfo`; Linux `copyXAttrs`.
- **Dependencies:** `unix.Seek`, `unix.CopyFileRange`, `unix.UtimesNanoAt`, `sysx` xattr wrappers, `StatAtime/StatMtime`.
- **Integration role:** Linux-specific fidelity/perf implementation used by generic `copy.go`.
- **Risks:** Partial writes before fallback paths; assumptions about `Stat_t` cast; xattr operations can fail on fs/security policy.
- **Study notes:** Handles fully sparse files by truncate-only path (`ENXIO` from initial `SEEK_DATA`).

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/copy_nondarwin.go`
- **Purpose:** Default `copyFile` binding for non-Darwin, non-Linux systems.
- **Important symbols/config:** `var copyFile = openAndCopyFile`.
- **Dependencies:** Shared `openAndCopyFile`.
- **Integration role:** Build-tag wiring only.
- **Risks:** No sparse/clone optimizations.
- **Study notes:** Keeps API stable while swapping implementation by platform tags.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/copy_unix.go`
- **Purpose:** Unix (non-Linux) metadata/xattr copy helpers.
- **Important symbols/config:** `copyFileInfo` with `Lchown`, `Chmod`, `utimesNano`; `copyXAttrs` with Darwin char-device permission special case.
- **Dependencies:** `sysx` xattr calls, `utimesNano` helper, `runtime.GOOS`.
- **Integration role:** Shared for darwin/bsd/solaris/dragonfly/netbsd/openbsd copy flows.
- **Risks:** EPERM handling may mask issues if ownership appears equal; xattr list failures mostly fatal unless handler overrides.
- **Study notes:** Darwin special-case for device xattrs is important portability behavior.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/copy_windows.go`
- **Purpose:** Windows metadata copy (mode + owner/DACL), with no xattr and no irregular support.
- **Important symbols/config:** `copyFileInfo` enables `SeRestorePrivilege` and `SeTakeOwnershipPrivilege`; `copyXAttrs` no-op; `copyIrregular` unsupported error.
- **Dependencies:** `go-winio`, `x/sys/windows` security APIs.
- **Integration role:** Windows compatibility layer for copy pipeline.
- **Risks:** Privilege elevation failure blocks ACL/owner restore; missing irregular support can break Unix-like archive semantics on Windows.
- **Study notes:** Security descriptor transfer is explicit owner + DACL only.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/diff.go`
- **Purpose:** Directory diff engine producing add/modify/delete stream via callbacks.
- **Important symbols/config:** `ChangeKind`, `Change`, `ChangeFunc`, `Changes`, `DiffDirChanges`, `doubleWalkDiff`, `DiffSourceOverlayFS`.
- **Dependencies:** `pathWalk/nextPath/pathChange/sameFile`, `overlayFSWhiteoutConvert`, `errgroup`, `filepath.Walk`.
- **Integration role:** Core for layer diff generation, change accounting, and downstream tar/OCI mutation logic.
- **Risks:** Ordering assumptions are critical; opaque/whiteout handling is source-specific; callback errors abort run; context cancellation races need handling.
- **Study notes:** Parent directory forced `Modify` emission preserves apply correctness for nested add/delete cases.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/diff_linux.go`
- **Purpose:** Linux OverlayFS whiteout/opaque conversion support.
- **Important symbols/config:** `whiteoutPrefix`, `overlayFSWhiteoutConvert`, `getOpaqueValue` (`trusted.overlay.opaque` then `user.overlay.opaque`).
- **Dependencies:** `devices.DeviceInfo`, `sysx.LGetxattr`, `unix` error constants.
- **Integration role:** Enables `DiffDirChanges` to convert overlay-native markers to logical deletes.
- **Risks:** Kernel/filesystem xattr support variance; misdetected device stats could misclassify deletes.
- **Study notes:** Char device major/minor `0/0` is delete marker; opaque dir emits delete of synthetic `.wh..wh..opq` path via callback convention.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/diff_nonlinux.go`
- **Purpose:** Non-Linux stub for overlay conversion.
- **Important symbols/config:** `overlayFSWhiteoutConvert` returns unsupported error.
- **Dependencies:** none beyond stdlib.
- **Integration role:** Guards Linux-specific behavior under build tags.
- **Risks:** Calling overlay diff source on non-Linux is explicit failure path.
- **Study notes:** Keeps API uniform while making platform limitation explicit.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/diff_unix.go`
- **Purpose:** Unix diff comparators for stat/capability/link semantics.
- **Important symbols/config:** `compareSysStat`, `compareCapabilities`, `isLinked`.
- **Dependencies:** `syscall.Stat_t`, `sysx.LGetxattr("security.capability")`, `unix` and `sysx.ENODATA` handling.
- **Integration role:** Used by `sameFile` and `doubleWalkDiff` to classify true modifications.
- **Risks:** Capability xattr read errors can fail diff; some filesystems may not expose expected xattrs/stat fields.
- **Study notes:** `isLinked` drives emission of `ChangeKindUnmodified` for hardlinked files even when content unchanged.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/diff_windows.go`
- **Purpose:** Windows diff comparator shims.
- **Important symbols/config:** `compareSysStat` compares `FileAttributes`; `compareCapabilities` TODO returns true; `isLinked` always false.
- **Dependencies:** `x/sys/windows`.
- **Integration role:** Minimal parity implementation to satisfy shared diff logic on Windows.
- **Risks:** Capability and hardlink semantics are effectively ignored, reducing fidelity.
- **Study notes:** Intentional simplification; potential area for future correctness improvements.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/dir.go`
- **Purpose:** Buffered directory iterator utility.
- **Important symbols/config:** `dirReader.Next()` reads 32 entries per batch; `Err()` returns deferred non-EOF read error.
- **Dependencies:** `os.File.ReadDir`, `io.EOF`.
- **Integration role:** Used by recursive copy to avoid full directory materialization.
- **Risks:** Any read error halts further iteration; no context cancellation support.
- **Study notes:** Simple pull-based interface keeps caller loop clean.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/dtype_linux.go`
- **Purpose:** Detect whether filesystem supports `d_type` in directory entries.
- **Important symbols/config:** `SupportsDType`, `locateDummyIfEmpty`, `iterateReadDir`, `syscall.DT_UNKNOWN`.
- **Dependencies:** `syscall.ReadDirent`, unsafe `Dirent` parsing.
- **Integration role:** Capability probe likely used by higher layers for walk/scanner optimizations.
- **Risks:** Low-level dirent parsing relies on correct `Reclen`; potential portability fragility across kernels/architectures.
- **Study notes:** Creates temporary file in empty dirs to guarantee at least one dirent for probing.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/du.go`
- **Purpose:** Public API wrappers for disk usage and diff usage.
- **Important symbols/config:** `Usage{Inodes, Size}`, `DiskUsage`, `DiffUsage`.
- **Dependencies:** Platform-specific `diskUsage` / `diffUsage`.
- **Integration role:** Stable interface consumed by callers regardless of OS.
- **Risks:** Semantics differ by OS (inode support absent on Windows).
- **Study notes:** Thin façade; real logic is in `du_unix.go` / `du_windows.go`.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/du_unix.go`
- **Purpose:** Unix disk usage accounting using allocated blocks and inode dedupe.
- **Important symbols/config:** `blocksUnitSize=512`, `inode{dev,ino}`, `newInode`, map-based dedupe for hardlinks.
- **Dependencies:** `syscall.Stat_t`, `filepath.Walk`, `Changes` for diff mode.
- **Integration role:** Provides storage-accurate usage estimates for Unix-like systems.
- **Risks:** Memory-heavy inode map on large trees; requires valid `Stat_t` casts.
- **Study notes:** Uses `stat.Blocks` not file size, so sparse files count allocated space.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/du_windows.go`
- **Purpose:** Windows usage accounting by summing file sizes.
- **Important symbols/config:** `diskUsage` and `diffUsage` accumulate `fi.Size()` only.
- **Dependencies:** `filepath.Walk`, shared `Changes`.
- **Integration role:** Windows fallback when inode/block accounting unavailable.
- **Risks:** Not equivalent to allocated disk blocks; hardlinks are double-counted.
- **Study notes:** Explicit TODO for inode/equivalent support.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/hardlink.go`
- **Purpose:** Hardlink abstraction and inode-to-source tracking.
- **Important symbols/config:** `GetLinkInfo`, `getLinkSource` map lifecycle.
- **Dependencies:** platform `getLinkInfo`.
- **Integration role:** Enables `copyDirectory` to preserve hardlink relationships.
- **Risks:** Inode key alone may collide across devices if implementation omits device component.
- **Study notes:** First encountered path becomes canonical link source for subsequent links.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/hardlink_unix.go`
- **Purpose:** Unix hardlink detector.
- **Important symbols/config:** `getLinkInfo` returns inode and `Nlink>1` for non-dirs.
- **Dependencies:** `syscall.Stat_t`.
- **Integration role:** Backend for generic hardlink handling.
- **Risks:** Uses inode only; cross-device edge cases depend on caller scope.
- **Study notes:** Directory links excluded intentionally.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/hardlink_windows.go`
- **Purpose:** Windows stub for hardlink info.
- **Important symbols/config:** always returns `(0,false)`.
- **Dependencies:** none.
- **Integration role:** Disables hardlink preservation logic on Windows path.
- **Risks:** Hardlinked files copied as independent files.
- **Study notes:** Simplifies behavior but reduces fidelity vs Unix.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/magic_linux.go`
- **Purpose:** Linux filesystem type identification via `statfs`.
- **Important symbols/config:** `Magic` constants, `FsNames` map, `GetMagic`.
- **Dependencies:** `syscall.Statfs`.
- **Integration role:** Allows higher layers to branch on backing FS capabilities/quirks.
- **Risks:** Uses `filepath.Dir(rootpath)` (not exact node) and static magic table may miss newer filesystems.
- **Study notes:** Derived from Moby driver code; includes overlayfs magic.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/path.go`
- **Purpose:** Path comparison, tree walking, file-equivalence checks, and root-bounded symlink resolution.
- **Important symbols/config:** `currentPath`, `pathChange`, `directoryCompare`, `sameFile`, `compareFileContent`, `RootPath`, `walkLink(s)`, `errTooManyLinks`.
- **Dependencies:** platform `compareSysStat/compareCapabilities/isLinked`, stdlib file/path ops.
- **Integration role:** Backbone for `doubleWalkDiff` ordering/equality and safe root-relative path resolution.
- **Risks:** Symlink resolution complexity; max link count 255; content compare can be expensive on large equal-second files.
- **Study notes:** `sameFile` time logic aligns with tar timestamp truncation behavior; typo constant `compareChuckSize` is naming-only.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/stat_darwinbsd.go`
- **Purpose:** Darwin/FreeBSD/NetBSD stat time accessors.
- **Important symbols/config:** `Atime/Ctime/Mtime`, `StatAtime/StatCtime/StatMtime`, `StatATimeAsTime`.
- **Dependencies:** `syscall.Stat_t` with `Atimespec/Ctimespec/Mtimespec`.
- **Integration role:** Normalizes platform stat fields for copy/diff metadata logic.
- **Risks:** Type assertion failures surface as runtime errors.
- **Study notes:** Provides both `FileInfo`-based and raw `Stat_t` helpers.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/stat_unix.go`
- **Purpose:** Linux/OpenBSD/Dragonfly/Solaris stat time accessors.
- **Important symbols/config:** same API as BSD file but with `Atim/Ctim/Mtim`.
- **Dependencies:** `syscall.Stat_t`.
- **Integration role:** Platform-normalized timestamp extraction for metadata copy/comparison.
- **Risks:** Same `Stat_t` assertion sensitivity.
- **Study notes:** Keeps callers OS-agnostic despite struct field differences.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/stat_windows.go`
- **Purpose:** Windows access-time accessor from Win32 file attributes.
- **Important symbols/config:** `Atime` converts `LastAccessTime.Nanoseconds()`.
- **Dependencies:** `syscall.Win32FileAttributeData`.
- **Integration role:** Minimal stat-time support on Windows.
- **Risks:** No `Ctime/Mtime` counterparts in this file; callers must only depend on available helpers per build.
- **Study notes:** Uses Go runtime’s Windows time conversion pattern.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/time.go`
- **Purpose:** Filesystem timestamp equality helper tolerant to second-level truncation.
- **Important symbols/config:** `sameFsTime`.
- **Dependencies:** `time.Time`.
- **Integration role:** Used in diff logic to avoid false positives when tar/archive strips sub-second precision.
- **Risks:** May treat genuinely different sub-second mtimes as equal when one side is zero nanos.
- **Study notes:** Designed specifically for archive/apply workflows.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/utimesnanoat.go`
- **Purpose:** Non-Windows/non-Linux helper to set atime/mtime without following symlinks.
- **Important symbols/config:** `utimesNano` wrapping `unix.UtimesNanoAt(..., AT_SYMLINK_NOFOLLOW)`.
- **Dependencies:** `golang.org/x/sys/unix`, `syscall.Timespec`.
- **Integration role:** Shared by `copy_unix.go` metadata copy path on platforms lacking Linux-specific direct call site.
- **Risks:** Syscall availability/permissions vary by platform/filesystem.
- **Study notes:** Converts `syscall.Timespec` to `unix.Timespec` before syscall.

