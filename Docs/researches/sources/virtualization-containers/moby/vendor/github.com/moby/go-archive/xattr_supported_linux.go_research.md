# Research: sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/xattr_supported_linux.go

Source group: `group-033717-135b93db1f19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/.gitattributes`
- Purpose: Git text/eol behavior for Go files in this vendored module.
- Important symbols/configuration: `*.go -text diff=golang` and `*.go text eol=lf` force LF endings and Go-aware diffs.
- Dependencies: Git attribute engine only.
- Integration role: Keeps cross-platform checkouts and diffs stable for vendored Go sources.
- Risks: Potentially conflicting/duplicated settings (`-text` plus `text`) can be confusing to maintainers.
- Study notes: Verify effective attribute precedence if line-ending issues appear.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/.gitignore`
- Purpose: Ignore local coverage artifact.
- Important symbols/configuration: `/coverage.txt`.
- Dependencies: Git ignore behavior.
- Integration role: Prevents accidental commit noise from test coverage runs.
- Risks: None significant.
- Study notes: Coverage filename is fixed; alternate tooling outputs may still appear unignored.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/.golangci.yml`
- Purpose: Lint/format policy for this module.
- Important symbols/configuration:
  - Enables `errorlint`, `unconvert`, `unparam`.
  - `staticcheck` uses `all` checks except `QF1008`, `ST1003`.
  - Enables formatters `gofumpt`, `goimports`.
  - Disables max issue caps.
- Dependencies: `golangci-lint` v2 config schema, staticcheck checks.
- Integration role: Enforces strict code quality in upstream module.
- Risks: `all` staticcheck can be noisy during upgrades; exclusions may hide useful findings.
- Study notes: Useful baseline for assessing whether local patches diverge from upstream standards.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/LICENSE`
- Purpose: Apache License 2.0 terms for the vendored package.
- Important symbols/configuration: Standard Apache-2.0 grants, patent clause, redistribution conditions, warranty disclaimer.
- Dependencies: Legal/compliance pipeline.
- Integration role: Governs reuse/modification/distribution of this vendored code in Moby.
- Risks: Downstream redistribution must preserve notices and satisfy Apache conditions.
- Study notes: Check for NOTICE requirements when repackaging binaries/source bundles.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/archive.go`
- Purpose: Core tar/archive creation, extraction, copy-through-tar, metadata handling, ID remapping, and safety checks.
- Important symbols/configuration:
  - `TarOptions`, `Archiver`, `ImpliedDirectoryMode`.
  - `Tar/TarWithOptions/NewTarballer/Do`, `Untar/Unpack`.
  - `createTarFile`, `createImpliedDirectories`, `ReplaceFileTarWrapper`.
  - Whiteout support via `WhiteoutFormat`, `tarWhiteoutConverter`.
- Dependencies:
  - Stdlib: `archive/tar`, `os`, `filepath`, `io`, `syscall`, `runtime`.
  - External: `github.com/moby/patternmatcher`, `github.com/moby/sys/{sequential,user}`, `github.com/moby/go-archive/{compression,tarheader}`, `containerd/log`.
- Integration role: Central implementation used by higher-level diff/copy/layer workflows and Docker/Moby file transfer semantics.
- Risks:
  - Path traversal/breakout protection relies on correct `filepath.Rel`/prefix checks.
  - User namespace + `Lchown`/xattr behavior can fail subtly.
  - Whiteout and hardlink handling is correctness-critical for layered FS semantics.
  - Concurrent filesystem mutation during tar walk intentionally tolerated; may produce partial/inconsistent archives.
- Study notes: Read alongside platform files (`archive_*`, `xattr_*`, `time_*`) to understand full behavior.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/archive_linux.go`
- Purpose: Linux-specific whiteout conversion between AUFS tar representation and overlayfs on-disk representation.
- Important symbols/configuration:
  - `getWhiteoutConverter`, `overlayWhiteoutConverter`.
  - `ConvertWrite`: char-device whiteouts -> `.wh.*`; opaque dirs -> `.wh..wh..opq`.
  - `ConvertRead`: `.wh..wh..opq` -> `trusted.overlay.opaque`/`user.overlay.opaque`; `.wh.*` -> `mknod` char device.
- Dependencies: `golang.org/x/sys/unix`, `github.com/moby/sys/userns`, xattr helpers.
- Integration role: Bridges archive format compatibility across layered filesystem backends on Linux.
- Risks:
  - Requires xattr/mknod privileges; userns constraints can break conversion.
  - TODO markers indicate non-ideal sentinel error handling.
- Study notes: Essential for debugging overlay whiteout import/export mismatches.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/archive_other.go`
- Purpose: Non-Linux fallback for whiteout converter selection.
- Important symbols/configuration: `getWhiteoutConverter` always returns `nil`.
- Dependencies: Build tag `!linux`.
- Integration role: Disables Linux whiteout translation behavior on other OSes.
- Risks: Behavior differences across OSes are expected; tests must account for it.
- Study notes: Confirms whiteout conversion logic is Linux-only.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/archive_unix.go`
- Purpose: Unix-side helpers for path walking, permission/mode conversion, inode/uid/gid extraction, device/fifo creation, chmod behavior.
- Important symbols/configuration:
  - `getWalkRoot`, `chmodTarEntry`, `handleTarTypeBlockCharFifo`, `handleLChmod`.
  - `getInodeFromStat`, `getFileUIDGID`.
- Dependencies: `syscall`, `golang.org/x/sys/unix`, local `mknod`.
- Integration role: Supplies OS-specific pieces used by `archive.go`.
- Risks: `getInodeFromStat` returns `(0,nil)` on type mismatch (comment flags this as questionable).
- Study notes: Review with `dev_unix.go` and `time_nonwindows.go` for full Unix extraction behavior.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/archive_windows.go`
- Purpose: Windows-specific path and mode handling for archive workflows.
- Important symbols/configuration:
  - `longPathPrefix`, `addLongPathPrefix` (UNC-aware).
  - `chmodTarEntry` strips group/world write, forces executable bits.
  - No-op/stub behavior for inode, device/fifo, chmod, uid/gid extraction.
- Dependencies: `filepath`, Windows path conventions.
- Integration role: Adapts tar behavior to Windows filesystem constraints.
- Risks: Permission mapping is approximate; ownership/device semantics unavailable.
- Study notes: Cross-platform tests should not assume Linux-style mode/ownership fidelity.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/changes.go`
- Purpose: Compute filesystem changesets (add/modify/delete), represent changes, estimate size, and export changes as tar with whiteouts.
- Important symbols/configuration:
  - `ChangeType`, `Change`, `Changes`, `ChangesDirs`, `ChangesSize`, `ExportChanges`.
  - `sameFsTime` second-level compatibility logic.
  - AUFS-specific deletion/metadata skip helpers.
- Dependencies: `os`, `filepath`, `archive/tar`, `moby/sys/user`, logging.
- Integration role: Feeds layer diff generation and copy-on-write filesystem change tracking.
- Risks:
  - Relies on metadata heuristics; intentional mtime manipulation can hide changes.
  - Concurrent filesystem writes can cause transient stat errors/partial views.
- Study notes: Pair with `changes_linux.go` / `changes_other.go` for traversal algorithm differences.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/changes_linux.go`
- Purpose: Linux-optimized dual-tree walker for change collection using `getdents` inode data to prune unchanged subtrees.
- Important symbols/configuration:
  - `walker.walk`, `walkchunk`, `readdirnames`, `parseDirent`.
  - Compares `(name, inode)` and device to skip costly `lstat` work.
- Dependencies: `golang.org/x/sys/unix`, `unsafe`, `syscall`.
- Integration role: Performance-critical backend for `collectFileInfoForChanges` on Linux images with large trees.
- Risks:
  - Uses `unsafe` dirent parsing.
  - Depends on inode/device semantics; may behave differently on unusual filesystems.
- Study notes: Key file for performance analysis of `docker diff`-style operations.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/changes_other.go`
- Purpose: Non-Linux generic change-tree collection.
- Important symbols/configuration:
  - `collectFileInfoForChanges` runs `collectFileInfo` concurrently for old/new trees.
  - Windows-specific workaround for historical `filepath.Join` quirk.
- Dependencies: `filepath.WalkDir`, runtime OS checks.
- Integration role: Portable fallback when Linux inode-optimized walker is unavailable.
- Risks: More `lstat` heavy than Linux version; potentially slower on large trees.
- Study notes: Behavior is simpler but less optimized than `changes_linux.go`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/changes_unix.go`
- Purpose: Unix stat-comparison and inode/hardlink utilities.
- Important symbols/configuration:
  - `statDifferent` checks mode/uid/gid/rdev and file mtime/size (not dir mtime/size).
  - `getIno`, `hasHardlinks`, `FileInfo.isDir`.
- Dependencies: `syscall.Stat_t`.
- Integration role: Shared change-detection primitives for Unix platforms.
- Risks: Directory mtime intentionally ignored; may surprise observers expecting strict metadata diffs.
- Study notes: Read comments referencing Moby issues/PRs for rationale.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/changes_windows.go`
- Purpose: Windows stat comparison and hardlink/inode stubs.
- Important symbols/configuration:
  - `statDifferent` includes modtime changes (unlike Unix dir behavior).
  - `getIno` returns zero, `hasHardlinks` false.
- Dependencies: Windows file metadata model.
- Integration role: Windows-compatible change detection path.
- Risks: Hardlink dedupe is disabled on Windows; size calculations may overcount linked content.
- Study notes: Platform difference is explicit and documented.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/copy.go`
- Purpose: High-level copy semantics (`docker cp`-style) built on tar streaming, path normalization, symlink handling, and archive rebasing.
- Important symbols/configuration:
  - Errors: `ErrNotDirectory`, `ErrCannotCopyDir`, etc.
  - `CopyInfoSourcePath`, `CopyInfoDestinationPath`, `PrepareArchiveCopy`, `CopyResource`, `CopyTo`.
  - `RebaseArchiveEntries`, `ResolveHostSourcePath`, `GetRebaseName`.
  - `copyWithBuffer` with sync pool.
- Dependencies: `archive/tar`, `filepath`, `os`, `io`, logging, core tar/untar functions.
- Integration role: Canonical path/intent resolution layer before invoking archive extraction.
- Risks:
  - Symlink resolution behavior differs source vs destination by design; easy to misuse.
  - Archive entry rebasing must stay aligned with destination semantics to avoid misplacement.
- Study notes: Core file for understanding copy edge cases (`/`, `/.`, trailing separator, symlink chains).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/copy_unix.go`
- Purpose: Unix path normalization.
- Important symbols/configuration: `normalizePath` uses `filepath.ToSlash`.
- Dependencies: `filepath`.
- Integration role: Ensures Unix-internal copy logic uses slash semantics consistently.
- Risks: None notable.
- Study notes: Tiny helper but widely called in copy path handling.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/copy_windows.go`
- Purpose: Windows path normalization.
- Important symbols/configuration: `normalizePath` uses `filepath.FromSlash`.
- Dependencies: `filepath`.
- Integration role: Converts slash-form paths into Windows-native separators.
- Risks: None notable.
- Study notes: Complements Unix variant for platform symmetry.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/dev_freebsd.go`
- Purpose: FreeBSD-specific `mknod` signature adapter.
- Important symbols/configuration: `mknod(path, mode, dev uint64) -> unix.Mknod`.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Enables device node creation in archive extraction on FreeBSD.
- Risks: Requires privileges; errors surface during `createTarFile`.
- Study notes: Exists because FreeBSD `Mknod` signature differs from other Unix builds.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/dev_unix.go`
- Purpose: Non-Windows/non-FreeBSD `mknod` adapter.
- Important symbols/configuration: casts `dev` to `int` for `unix.Mknod`.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Shared device creation path for Linux and similar Unix targets.
- Risks: Privilege and filesystem support constraints apply.
- Study notes: Called by `handleTarTypeBlockCharFifo`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/diff.go`
- Purpose: Apply layer diffs and unpack layers with whiteout semantics, implied dirs, and metadata restoration.
- Important symbols/configuration:
  - `UnpackLayer`, `ApplyLayer`, `ApplyUncompressedLayer`, `IsEmpty`.
  - AUFS metadata handling (`WhiteoutLinkDir`, `WhiteoutOpaqueDir`) and temporary hardlink staging.
  - `applyLayerHandler` sets `umask(0)` temporarily.
- Dependencies: core archive helpers, compression package, runtime OS checks, logging.
- Integration role: Critical layer-application engine for image extraction/merge behavior.
- Risks:
  - Umask manipulation is process-global and unsafe in multithreaded contexts.
  - Whiteout/hardlink handling mistakes can corrupt layer semantics.
  - Windows colon-name skip behavior may hide unexpected image incompatibility.
- Study notes: Compare with `Unpack` in `archive.go`; this file adds layer-specific AUFS logic.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/diff_unix.go`
- Purpose: Unix implementation of temporary umask override.
- Important symbols/configuration: `overrideUmask(newMask int) func()` returns restore closure.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Used by layer-apply path to preserve permissions from tar entries.
- Risks: Global process state mutation; comments explicitly warn it is unsafe.
- Study notes: Technical debt marker (`FIXME`) indicates desired future removal.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/diff_windows.go`
- Purpose: Windows no-op umask adapter.
- Important symbols/configuration: `overrideUmask` returns empty restore closure.
- Dependencies: none.
- Integration role: Keeps cross-platform call sites uniform.
- Risks: None.
- Study notes: Confirms umask hack is Unix-only.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/path.go`
- Purpose: Public wrapper for drive-letter validation/normalization behavior.
- Important symbols/configuration: `CheckSystemDriveAndRemoveDriveLetter` delegates to platform impl.
- Dependencies: `path_unix.go` / `path_windows.go`.
- Integration role: Used for validating user-provided paths in copy workflows.
- Risks: Platform-dependent semantics must be understood by callers.
- Study notes: Comment block documents expected Windows transformations.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/path_unix.go`
- Purpose: Unix no-op implementation for drive-letter checks.
- Important symbols/configuration: returns input path unchanged.
- Dependencies: build tag `!windows`.
- Integration role: Keeps common API available while only Windows enforces drive constraints.
- Risks: None.
- Study notes: Simple compatibility shim.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/path_windows.go`
- Purpose: Windows path validation: require system drive for absolute drive-letter paths and strip drive prefix.
- Important symbols/configuration:
  - Errors on bare `C:` and non-`C:` absolute drive paths.
  - Converts slash style via `filepath.FromSlash`.
- Dependencies: `filepath`, `strings`.
- Integration role: Prevents copy/extract behavior targeting non-system drives in Windows long-path flow.
- Risks: Assumes system drive is `C:`; environment-specific edge cases may require careful handling.
- Study notes: Important for Windows security/compatibility in `docker cp`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/time.go`
- Purpose: Time bound helpers for safe timestamp application across 32/64-bit timespec limits.
- Important symbols/configuration:
  - `minTime`, `maxTime` initialized from `syscall.Timespec` width.
  - `boundTime`, `latestTime`.
- Dependencies: `syscall`, `unsafe`, `time`.
- Integration role: Prevents undefined behavior when applying out-of-range archive timestamps.
- Risks: Out-of-range values collapse to Unix epoch (`minTime`), losing original metadata.
- Study notes: Used by extraction paths before `chtimes/lchtimes`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/time_nonwindows.go`
- Purpose: Non-Windows time application and symlink timestamp support.
- Important symbols/configuration:
  - `chtimes` wraps `os.Chtimes`.
  - `lchtimes` uses `unix.UtimesNanoAt(..., AT_SYMLINK_NOFOLLOW)`.
  - `timeToTimespec` supports `UTIME_OMIT` for zero values.
- Dependencies: `golang.org/x/sys/unix`, `os`, `time`.
- Integration role: Enables correct atime/mtime behavior on regular files and symlinks.
- Risks: `lchtimes` returns `ENOSYS` as-is; caller behavior must tolerate unsupported syscall.
- Study notes: Relevant when diagnosing metadata discrepancies on symlinks.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/time_windows.go`
- Purpose: Windows timestamp handling with additional write-time fixup.
- Important symbols/configuration:
  - `chtimes` calls `os.Chtimes` then `SetFileTime` through WinAPI.
  - `lchtimes` is a no-op.
- Dependencies: `golang.org/x/sys/windows`, `os`, `time`.
- Integration role: Improves timestamp fidelity for Windows files.
- Risks: Extra handle operations can fail due to permission/share-mode constraints.
- Study notes: Symlink timestamp updates are not implemented.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/whiteouts.go`
- Purpose: Defines AUFS whiteout naming constants used across diff/archive code.
- Important symbols/configuration: `WhiteoutPrefix`, `WhiteoutMetaPrefix`, `WhiteoutLinkDir`, `WhiteoutOpaqueDir`.
- Dependencies: none.
- Integration role: Shared contract for delete/opaque/hardlink metadata entries in tar layers.
- Risks: Any mismatch with external layer tooling breaks deletion semantics.
- Study notes: Central vocabulary for understanding whiteout logic in multiple files.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/wrap.go`
- Purpose: Utility to generate tiny in-memory tar archives from string pairs (mostly test/helper style).
- Important symbols/configuration: `Generate`, `parseStringPairs`.
- Dependencies: `archive/tar`, `bytes`, `io`.
- Integration role: Lightweight archive construction helper.
- Risks: Buffers entire archive in memory; TODO notes mention lack of streaming/metadata control.
- Study notes: Not core runtime path; useful for fixtures and simple wrappers.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/xattr_supported.go`
- Purpose: Cross-Unix xattr get/set helpers with robust buffer growth and wrapped path errors.
- Important symbols/configuration:
  - `lgetxattr`, `lsetxattr`, `wrapPathError`.
  - Handles `ERANGE` by querying actual size then retrying.
  - Missing attribute returns `nil,nil`.
- Dependencies: `golang.org/x/sys/unix`, `io/fs`.
- Integration role: Used by archive pack/unpack and whiteout conversion for metadata preservation.
- Risks: Xattr availability/permissions vary by FS and namespace; errors may be partial depending on caller policy.
- Study notes: Combine with `BestEffortXattrs` handling in `archive.go`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/xattr_supported_linux.go`
- Purpose: Linux-specific missing-xattr errno alias.
- Important symbols/configuration: `noattr = unix.ENODATA`.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Platform-correct missing-attribute detection.
- Risks: None.
- Study notes: Tiny but required for correct `lgetxattr` nil-result behavior.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/xattr_supported_unix.go`
- Purpose: BSD/macOS-specific missing-xattr errno alias.
- Important symbols/configuration: `noattr = unix.ENOATTR`.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Same role as Linux variant with OS-specific errno.
- Risks: None.
- Study notes: Ensures portable xattr “not present” handling.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/xattr_unsupported.go`
- Purpose: Stub xattr implementation for unsupported platforms.
- Important symbols/configuration: `lgetxattr` returns `nil,nil`; `lsetxattr` no-op success.
- Dependencies: build tags for unsupported OSes.
- Integration role: Allows code to compile/run where xattrs do not exist.
- Risks: Silent metadata loss on unsupported platforms.
- Study notes: Important when comparing archive behavior across OS targets.

