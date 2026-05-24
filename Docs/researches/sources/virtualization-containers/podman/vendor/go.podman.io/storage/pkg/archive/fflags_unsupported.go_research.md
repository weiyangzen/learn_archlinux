# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/fflags_unsupported.go

Source group: `group-035752-117a0f42ca78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/README.md`
- **Purpose:** Minimal package note: this module provides archive-file helpers.
- **Integration role:** Entry-point description for a broad tar/compression/copy/diff utility package used by storage/layer code.
- **Study notes:** Real behavior is in code files; README is intentionally sparse.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/archive.go`
- **Purpose:** Core tar/compression/unpack/copy pipeline for container filesystem content, with ownership mapping, xattrs, whiteout conversion, and path breakout protection.
- **Important symbols/config:** `TarOptions`, `Archiver`, `Compression` (`Uncompressed/Bzip2/Gzip/Xz/Zstd`), `WhiteoutFormat`, `TarWithOptions`, `Unpack`, `Untar`, `CopyWithTar`, `CopyFileWithTar`, `remapIDs`, `PaxSchilyXattr`.
- **Dependencies:** stdlib tar/io/os/path; `idtools`, `fileutils`, `system`, `pools`, `unshare`, `promise`; compression libs (`pgzip`, `xz`, zstd wrapper); external filters via `tryProcFilter`.
- **Integration role:** Foundational implementation used by higher-level layer import/export, copy APIs, and overlay/AUFS compatibility.
- **Risks:** Security-sensitive path handling is strong but subtle (hardlink/symlink breakout checks); many platform branches; xattr/chown behavior differs in userns/filesystem capabilities; concurrent FS mutation is tolerated by logging/skipping; Darwin `remapIDs` PAX parse branch appears suspicious (error check around `ParseUint` looks inverted).
- **Study notes:** Read flow in order: `TarWithOptions` -> `prepareAddFile/addFile`, and `Untar` -> `Unpack` -> `extractTarFileEntry`; then track ID remap + whiteout converter hooks.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/archive_110.go`
- **Purpose:** Go 1.10+ behavior for copy-pass and mtime normalization.
- **Important symbols/config:** `copyPassHeader` sets `tar.FormatPAX`; `maybeTruncateHeaderModTime` truncates unknown-format mtimes to second precision.
- **Integration role:** Reduces false diffs caused by tar timestamp rounding behavior.
- **Risks:** Precision tradeoff (intentional truncation).
- **Study notes:** Small but important for deterministic diff/copy semantics.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/archive_19.go`
- **Purpose:** Pre-Go1.10 no-op stubs for timestamp/header helpers.
- **Integration role:** Build compatibility shim.
- **Risks:** Legacy-only path; behavior divergence vs newer toolchains.
- **Study notes:** Safe to ignore for modern builds.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/archive_bsd.go`
- **Purpose:** BSD/macOS implementation of symlink-safe chmod (`Fchmodat` with `AT_SYMLINK_NOFOLLOW`).
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Platform-specific permission application during extraction.
- **Risks:** OS syscall semantics drive behavior; force-mask overrides are central here.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/archive_linux.go`
- **Purpose:** Linux-specific whiteout conversion (overlay <-> AUFS), file ownership helper, Linux chmod/link behavior.
- **Important symbols/config:** `GetWhiteoutConverter`, `overlayWhiteoutConverter`, `ConvertWrite`, `ConvertRead(WithHandler)`, `GetFileOwner`.
- **Dependencies:** `system` xattrs, `idtools`, `unix` mknod/chown/setxattr.
- **Integration role:** Critical for correct layer semantics on overlay-based storage.
- **Risks:** Whiteout logic depends on lower-layer probing and xattrs; edge cases around ENOTDIR/opaque directories are complex and correctness-sensitive.
- **Study notes:** Focus on AUFS `.wh.*` translation rules and opaque-dir handling with `rolayers`.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/archive_other.go`
- **Purpose:** Non-Linux stubs for whiteout converter and file owner helper.
- **Integration role:** Keeps non-Linux builds compiling while disabling overlay-specific logic.
- **Risks:** Functional gaps by design off Linux.
- **Study notes:** Confirms Linux is the full-feature path for whiteouts.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/archive_unix.go`
- **Purpose:** Shared Unix plumbing: stat-to-tar header mapping, device major/minor helpers, mknod/hardlink implementation, path canonicalization defaults.
- **Important symbols/config:** `statUnix` via `sysStatOverride`, `handleTarTypeBlockCharFifo`, `handleLLink`, `getFileUIDGID`.
- **Dependencies:** `syscall`, `unix`, `system`, `idtools`.
- **Integration role:** Backbone for Unix tar metadata fidelity and safe hardlink behavior.
- **Risks:** Direct syscall assumptions and device-number handling are platform-sensitive.
- **Study notes:** `fileInfoHeaderNoLookups` + `sysStatOverride` is a key anti-glibc-lookup design.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/archive_windows.go`
- **Purpose:** Windows-specific path normalization, tar name conversion, permission shaping, and reduced metadata/device semantics.
- **Important symbols/config:** `fixVolumePathPrefix`, `CanonicalTarNameForPath`, `chmodTarEntry`.
- **Dependencies:** `longpath`, `idtools`.
- **Integration role:** Adapts Unix-oriented archive behavior to Windows constraints.
- **Risks:** UID/GID/inode/dev concepts mostly unavailable; behavior differs materially from Unix.
- **Study notes:** Watch conversion between `\` and `/`, and implicit executable-bit coercion.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/archive_zstd.go`
- **Purpose:** zstd reader/writer adapters using `klauspost/compress/zstd`.
- **Important symbols/config:** `zstdReader`, `zstdWriter`, `wrapperZstdDecoder`.
- **Integration role:** Plugged by `DecompressStream`/`CompressStream`.
- **Risks:** Decoder wrapper lifecycle correctness (Close/Reset) is important for streaming resources.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/changes.go`
- **Purpose:** Change detection model (`Add/Modify/Delete`), generic layer change walker, metadata-comparison tree (`FileInfo`), diff export tar generation.
- **Important symbols/config:** `Change`, `Changes`, `ChangesDirs`, `ChangesSize`, `ExportChanges`, AUFS helpers (`aufsDeletedFile`, whiteout checks).
- **Dependencies:** `fileutils`, `idtools`, `system`, `pools`, stdlib compare/sort/maps.
- **Integration role:** Core diff engine feeding layer export and change accounting.
- **Risks:** Correctness depends on mtimes/xattrs/capabilities and hardlink handling; concurrent mutations may produce partial/noisy diffs.
- **Study notes:** Distinguish path-walk diff (`changes`) from full tree-comparison diff (`FileInfo.Changes`).

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/changes_linux.go`
- **Purpose:** Linux-optimized directory comparison using `getdents` inode data to prune unchanged subtrees; overlay-specific delete/whiteout detection.
- **Important symbols/config:** `walker`, `collectFileInfoForChanges`, `readdirnames`, `OverlayChanges`, `overlayDeletedFile`.
- **Dependencies:** `unix.ReadDirent`, low-level `Dirent` parsing, `system` xattrs.
- **Integration role:** Performance-critical acceleration for large-image diff on Linux.
- **Risks:** Unsafe dirent parsing and inode/device assumptions; overlay whiteout inference is subtle.
- **Study notes:** Early-pruning strategy is key: equal name+inode on same device skips expensive stats/subwalks.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/changes_other.go`
- **Purpose:** Non-Linux diff tree collection via concurrent full walks (`collectFileInfo`) of old/new dirs.
- **Dependencies:** `filepath.WalkDir`, `system.Lstat`.
- **Integration role:** Portable fallback when Linux optimized walker unavailable.
- **Risks:** Slower on large trees; mount-point boundary handling may hide changes across mounts (intentional).
- **Study notes:** Includes Windows path workaround for historical `filepath.Join` issue.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/changes_unix.go`
- **Purpose:** Unix stat comparison rules, directory test, inode/hardlink helpers.
- **Important symbols/config:** `statDifferent`, `hasHardlinks`, `getIno`.
- **Integration role:** Determines modify-vs-same decisions for Unix diffing.
- **Risks:** Time comparison allowances (nanosecond truncation tolerance) may mask precise changes by design.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/changes_windows.go`
- **Purpose:** Windows-specific stat comparison and stubbed inode/hardlink behavior.
- **Integration role:** Enables diff logic under reduced Windows metadata model.
- **Risks:** Hardlink/inode unsupported -> less precise size accounting/change heuristics.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/copy.go`
- **Purpose:** High-level resource copy semantics (file/dir, symlinks, trailing `/.` and `/`, rebase) using tar as transport.
- **Important symbols/config:** `CopyInfo`, `CopyResource`, `CopyTo`, `PrepareArchiveCopy`, `RebaseArchiveEntries`, `ResolveHostSourcePath`.
- **Dependencies:** `TarWithOptions`, `Untar`, `fileutils`, stdlib path/symlink APIs.
- **Integration role:** User-facing copy behavior layer on top of core archive pack/unpack.
- **Risks:** Path semantics are nuanced and platform-dependent; symlink traversal limits prevent loops but still sensitive; rebasing uses string replacement (prefix-only intent, but path-text based).
- **Study notes:** `PrepareArchiveCopy` switch is the behavior contract for cp-like semantics.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/copy_unix.go`
- **Purpose:** Unix path normalization (`ToSlash`).
- **Integration role:** Keeps copy path logic using canonical slash handling.
- **Risks:** Minimal; ensure callers expect slash-normalized paths.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/copy_windows.go`
- **Purpose:** Windows path normalization (`FromSlash`).
- **Integration role:** Mirrors Unix variant for native separators.
- **Risks:** Mixed-separator inputs can still be tricky around downstream APIs.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/diff.go`
- **Purpose:** Apply/export layer diffs; unpack layer tar with whiteout processing, immutable-flag reset hooks, AUFS hardlink handling.
- **Important symbols/config:** `UnpackLayer`, `ApplyLayer`, `ApplyUncompressedLayer`, `applyLayerHandler`.
- **Dependencies:** `fileutils`, `idtools`, `system`, `pools`, whiteout constants/helpers.
- **Integration role:** Central runtime for applying image layers onto rootfs.
- **Risks:** High-impact correctness/security path (breakout checks, whiteout deletes, hardlink indirection); mutable filesystem races; platform deviations (Windows colon filtering).
- **Study notes:** Compare with `Unpack`: `UnpackLayer` additionally handles layer whiteout semantics and AUFS link-dir special cases.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/fflags_bsd.go`
- **Purpose:** FreeBSD file flags serialization/deserialization into tar PAX (`SCHILY.fflags`) and immutable-flag reset.
- **Important symbols/config:** `ReadFileFlagsToTarHeader`, `WriteFileFlagsFromTarHeader`, `resetImmutable`, token maps.
- **Dependencies:** `system.Lchflags/Lstat`, `bits.TrailingZeros32`.
- **Integration role:** Preserves BSD-specific file flags across archive round trips.
- **Risks:** Unknown flag tokens fail parsing/formatting; immutable flags can block overwrite if reset logic misses paths.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/fflags_unsupported.go`
- **Purpose:** Non-FreeBSD no-op stubs for file flag handling.
- **Integration role:** Cross-platform compatibility.
- **Risks:** No file-flag preservation off FreeBSD by design.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/filter.go`
- **Purpose:** Optional external-process compression filters (e.g., `pigz`, `zstd`) with cached binary lookup and propagated stderr errors.
- **Important symbols/config:** `tryProcFilter`, `getFilterPath`, `errorRecordingReader`.
- **Dependencies:** `os/exec`, `sync.Map`, `io.Pipe`.
- **Integration role:** Performance/flexibility optimization used by `DecompressStream`.
- **Risks:** External binary trust/availability affects behavior; command stderr is surfaced but only when invoked.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/time_linux.go`
- **Purpose:** Linux `timeToTimespec` with `UTIME_OMIT` special handling for zero time.
- **Integration role:** Enables no-follow nanosecond timestamp setting via `LUtimesNano`.
- **Risks:** Subtle syscall contract; wrong sentinel would corrupt timestamp behavior.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/time_unsupported.go`
- **Purpose:** Non-Linux fallback `timeToTimespec` (zero -> epoch-like nsec conversion, no `UTIME_OMIT` special value).
- **Integration role:** Portable fallback for timestamp calls.
- **Risks:** Semantics differ from Linux omit behavior.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/whiteouts.go`
- **Purpose:** Defines AUFS whiteout constants and meanings.
- **Important symbols/config:** `WhiteoutPrefix`, `WhiteoutMetaPrefix`, `WhiteoutLinkDir`, `WhiteoutOpaqueDir`.
- **Integration role:** Shared vocabulary used across tar/unpack/diff/overlay conversion code.
- **Risks:** Any constant mismatch breaks layer deletion semantics.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/archive/wrap.go`
- **Purpose:** Simple in-memory tar generator from string pairs for tests/utilities.
- **Important symbols/config:** `Generate`, `parseStringPairs`.
- **Dependencies:** `archive/tar`, `bytes`.
- **Integration role:** Convenience helper, not core runtime path.
- **Risks:** Buffers full content in memory; limited metadata control by design.
- **Study notes:** Useful for lightweight fixture construction when testing archive consumers.

