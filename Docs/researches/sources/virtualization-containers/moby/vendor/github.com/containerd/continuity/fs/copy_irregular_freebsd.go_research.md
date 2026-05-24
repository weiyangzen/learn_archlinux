# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/copy_irregular_freebsd.go

Source group: `group-033210-ee5e61e8cc23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/copy.go`
- **Purpose:** Core recursive directory copier (`CopyDir`) for the `fs` package; preserves metadata/xattrs and tries to preserve hardlinks.
- **Key symbols/config:** `XAttrErrorHandler`, `WithXAttrErrorHandler`, `WithAllowXAttrErrors`, `WithXAttrExclude`, `copyDirectory`, `CopyFile`, `openAndCopyFile`; `inodes map[uint64]string` tracks hardlink sources.
- **Dependencies/integration/risk:** Relies on platform-specific `copyFile`, `copyFileInfo`, `copyXAttrs`, `copyIrregular`, and local `dirReader`/hardlink helpers; no context cancellation, and copy correctness depends on lower-level per-OS helpers (including privilege/xattr behavior).

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/copy_darwin.go`
- **Purpose:** Darwin fast-path file copy using APFS/HFS clone semantics.
- **Key symbols/config:** `copyFile` calls `unix.Clonefile(..., CLONE_NOFOLLOW)`; falls back only on `ENOTSUP`/`EXDEV`.
- **Dependencies/integration/risk:** Depends on `golang.org/x/sys/unix`; integrates as Darwin `copyFile` implementation for `CopyFile`; clone behavior and fallback error mapping are platform-sensitive.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/copy_irregular_freebsd.go`
- **Purpose:** Creates irregular nodes (device, fifo, socket) on FreeBSD during directory copy.
- **Key symbols/config:** `copyIrregular`; uses `*syscall.Stat_t`, `st.Rdev` as `uint64`, then `syscall.Mknod`.
- **Dependencies/integration/risk:** Called from `copyDirectory` when mode indicates non-regular special files; requires permissions/capabilities for `mknod`.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/copy_irregular_unix.go`
- **Purpose:** Non-FreeBSD Unix irregular-node copier.
- **Key symbols/config:** `copyIrregular`; `rDev` is `int` (platform difference), `syscall.Mknod`.
- **Dependencies/integration/risk:** Same integration path as FreeBSD version; type casting and `mknod` support/privilege vary by OS.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/copy_linux.go`
- **Purpose:** Linux-optimized file/data+metadata/xattr copy; preserves sparse holes where possible.
- **Key symbols/config:** `maxCopyChunk`, `copyFile` with `SEEK_DATA/SEEK_HOLE` + `CopyFileRange`, fallbacks to `openAndCopyFile`; `copyFileInfo` (`Lchown`, `Chmod`, `UtimesNanoAt`); `copyXAttrs` with optional excludes/error handler.
- **Dependencies/integration/risk:** Depends on `unix`, `syscall`, and `sysx` xattr APIs; central Linux backend used by `CopyDir`; sparse/clone fallbacks may change performance/storage semantics across filesystems.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/copy_nondarwin.go`
- **Purpose:** Default non-Darwin/non-Linux copy implementation alias.
- **Key symbols/config:** `var copyFile = openAndCopyFile`.
- **Dependencies/integration/risk:** Simple baseline path; no sparse or clone optimization.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/copy_unix.go`
- **Purpose:** Unix (darwin/bsd/solaris) metadata and xattr copy helpers.
- **Key symbols/config:** `copyFileInfo` (`Lchown`, `Chmod`, `utimesNano`), `copyXAttrs` with Darwin character-device permission special-case.
- **Dependencies/integration/risk:** Uses `sysx`/`unix`; shared by `CopyDir` on listed OSes; xattr failures can be filtered but default behavior is fail-fast.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/copy_windows.go`
- **Purpose:** Windows metadata copy, including owner + DACL transfer.
- **Key symbols/config:** `copyFileInfo` enables privileges (`SeRestorePrivilege`, `SeTakeOwnershipPrivilege`) and calls `GetNamedSecurityInfo`/`SetNamedSecurityInfo`; `copyXAttrs` is no-op; `copyIrregular` unsupported.
- **Dependencies/integration/risk:** Depends on `go-winio` and `x/sys/windows`; requires privilege elevation availability; feature parity differs from Unix (no xattrs/irregular nodes).

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/diff.go`
- **Purpose:** Main directory diff engine and change model.
- **Key symbols/config:** `ChangeKind`, `Change`, `ChangeFunc`, `Changes`, `DiffDirChanges`, `doubleWalkDiff`, `addDirChanges`, `DiffSourceOverlayFS`; tracks `changedDirs` and directory-removal elision (`rmdir`).
- **Dependencies/integration/risk:** Integrates with `pathWalk/pathChange/sameFile` and overlay whiteout converter; behavior depends on ordering guarantees and overlay whiteout interpretation; callback contract/order is critical for downstream apply logic.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/diff_linux.go`
- **Purpose:** Linux overlayfs whiteout/opaque-directory interpretation.
- **Key symbols/config:** `whiteoutPrefix`, `overlayFSWhiteoutConvert`, `getOpaqueValue` (`trusted.overlay.opaque` then `user.overlay.opaque`).
- **Dependencies/integration/risk:** Uses `devices.DeviceInfo` and `sysx.LGetxattr`; feeds `DiffDirChanges` to emit deletions accurately; kernel/filesystem xattr behavior can affect correctness.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/diff_nonlinux.go`
- **Purpose:** Non-Linux stub for overlay whiteout conversion.
- **Key symbols/config:** `overlayFSWhiteoutConvert` returns `unsupported`.
- **Dependencies/integration/risk:** Prevents accidental overlayfs diff-source use on unsupported platforms.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/diff_unix.go`
- **Purpose:** Unix-specific file-equivalence helpers for diffing.
- **Key symbols/config:** `compareSysStat` (mode/uid/gid/rdev), `compareCapabilities` (`security.capability` xattr), `isLinked`.
- **Dependencies/integration/risk:** Used by `sameFile`/`doubleWalkDiff`; only capability xattr is compared explicitly, so other xattr differences are outside this equivalence check.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/diff_windows.go`
- **Purpose:** Windows-specific diff comparators.
- **Key symbols/config:** `compareSysStat` compares `FileAttributes`; `compareCapabilities` TODO returns true; `isLinked` false.
- **Dependencies/integration/risk:** Simpler equivalence model than Unix; may under-detect metadata differences relative to POSIX semantics.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/dir.go`
- **Purpose:** Small buffered directory entry reader utility.
- **Key symbols/config:** `dirReader.Next` reads 32 entries at a time via `ReadDir(32)`; `Err` returns stored non-EOF errors.
- **Dependencies/integration/risk:** Used by recursive copy walker; buffering reduces syscall churn, but preserves minimal error context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/dtype_linux.go`
- **Purpose:** Detects whether underlying Linux filesystem supports `d_type` in dirent.
- **Key symbols/config:** `SupportsDType`, `locateDummyIfEmpty`, `iterateReadDir`; checks `syscall.Dirent.Type != DT_UNKNOWN`.
- **Dependencies/integration/risk:** Uses low-level `ReadDirent` + `unsafe`; may create/remove temp file in empty dirs, so it has side effects.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/du.go`
- **Purpose:** Public API surface for disk usage and diff usage.
- **Key symbols/config:** `Usage{Inodes, Size}`, `DiskUsage`, `DiffUsage`.
- **Dependencies/integration/risk:** Thin wrappers over platform-specific `diskUsage`/`diffUsage`.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/du_unix.go`
- **Purpose:** Unix implementation of usage accounting with hardlink dedup.
- **Key symbols/config:** `blocksUnitSize=512`, `inode{dev,ino}`, `newInode`, `diskUsage`, `diffUsage` via `Changes`.
- **Dependencies/integration/risk:** Uses `syscall.Stat_t.Blocks`; map-based inode dedup is correct for hardlinks but memory-expensive on large trees.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/du_windows.go`
- **Purpose:** Windows usage accounting.
- **Key symbols/config:** `diskUsage`/`diffUsage` sum `fi.Size()`; no inode tracking.
- **Dependencies/integration/risk:** Simpler semantics than Unix; may differ from allocated-on-disk size and hardlink-aware accounting.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/hardlink.go`
- **Purpose:** Hardlink identity helpers used by copy routines.
- **Key symbols/config:** `GetLinkInfo`, `getLinkSource` (records first seen inode path in map).
- **Dependencies/integration/risk:** Integration point for preserving hardlinks in `copyDirectory`; depends on OS-specific inode extraction.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/hardlink_unix.go`
- **Purpose:** Unix hardlink detection.
- **Key symbols/config:** `getLinkInfo` returns inode + `Nlink>1` and not directory.
- **Dependencies/integration/risk:** Uses `*syscall.Stat_t`; inode semantics are platform-dependent but standard for POSIX filesystems.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/hardlink_windows.go`
- **Purpose:** Windows stub for hardlink detection.
- **Key symbols/config:** `getLinkInfo` always `(0,false)`.
- **Dependencies/integration/risk:** Copy behavior on Windows won’t preserve hardlink relationships via this mechanism.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/magic_linux.go`
- **Purpose:** Filesystem type detection constants + mapping.
- **Key symbols/config:** `Magic` enum values (`MagicOverlay`, `MagicExtfs`, etc.), `FsNames`, `GetMagic` using `syscall.Statfs`.
- **Dependencies/integration/risk:** Linux-only helper for storage-driver/filesystem-aware decisions; constant table may lag newer fs magic values.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/path.go`
- **Purpose:** Core path/diff comparison and root-bounded symlink resolution utilities.
- **Key symbols/config:** `currentPath`, `pathChange`, `directoryCompare`, `sameFile`, `compareFileContent`, `pathWalk/nextPath`, `RootPath`, `walkLink(s)`, `errTooManyLinks`.
- **Dependencies/integration/risk:** Central to `doubleWalkDiff`; handles tar timestamp truncation edge cases and content fallback; `RootPath` loop/cycle guard (255 links) is safety-critical for path traversal control.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/stat_darwinbsd.go`
- **Purpose:** Darwin/FreeBSD/NetBSD stat time accessors.
- **Key symbols/config:** `Atime`, `Ctime`, `Mtime`, `StatAtime/StatCtime/StatMtime`, `StatATimeAsTime`.
- **Dependencies/integration/risk:** Normalizes OS-specific `syscall.Stat_t` fields for shared codepaths (`copyFileInfo`, etc.).

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/stat_unix.go`
- **Purpose:** Linux/OpenBSD/DragonFly/Solaris stat time accessors.
- **Key symbols/config:** Same API shape as BSD file but uses `Atim/Ctim/Mtim`.
- **Dependencies/integration/risk:** Keeps time-field differences abstracted from higher-level copy/diff code.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/stat_windows.go`
- **Purpose:** Windows access-time accessor.
- **Key symbols/config:** `Atime` from `syscall.Win32FileAttributeData.LastAccessTime`.
- **Dependencies/integration/risk:** Only `Atime` defined here in shown snippet; Windows metadata model differs from Unix ctime/mtime field semantics.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/time.go`
- **Purpose:** Filesystem-time equality helper tolerant of sub-second truncation.
- **Key symbols/config:** `sameFsTime` matches exact time OR same second with either side nanoseconds zero.
- **Dependencies/integration/risk:** Used by diff logic to avoid false positives after tar/archive round-trips; may mask true sub-second changes by design.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/fs/utimesnanoat.go`
- **Purpose:** Non-linux/non-windows `utimes` shim.
- **Key symbols/config:** `utimesNano` wraps `unix.UtimesNanoAt(..., AT_SYMLINK_NOFOLLOW)` after converting timespecs.
- **Dependencies/integration/risk:** Used by `copy_unix.go` metadata copy; symlink-no-follow semantics are important to avoid mutating link targets.

