# Research: sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/xattr_supported_linux.go

Source group: `group-035331-917e4cbd0ee4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/.gitattributes`
- **Purpose:** Git normalization rules for Go sources in vendored `go-archive`.
- **Important symbols/config:** `*.go -text diff=golang` and `*.go text eol=lf` force LF and Go-aware diffs.
- **Dependencies:** Git attributes engine.
- **Integration role:** Keeps cross-platform line endings stable and diffs readable in vendor updates.
- **Risks:** Slightly redundant/conflicting-looking directives could confuse maintainers, but intent is LF consistency.
- **Study notes:** Useful when investigating noisy vendor diffs on Windows/macOS checkouts.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/.gitignore`
- **Purpose:** Ignore coverage artifact.
- **Important symbols/config:** `/coverage.txt`.
- **Dependencies:** Git ignore processing.
- **Integration role:** Prevents local test output from polluting vendor tree status.
- **Risks:** Minimal.
- **Study notes:** Confirms this repo/library expects optional local coverage generation.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/.golangci.yml`
- **Purpose:** Lint/format policy for upstream package quality.
- **Important symbols/config:** Enables `errorlint`, `unconvert`, `unparam`; staticcheck `all` except `QF1008`, `ST1003`; formatters `gofumpt`, `goimports`; issue count limits disabled.
- **Dependencies:** `golangci-lint`, staticcheck, gofumpt, goimports.
- **Integration role:** Encodes coding standards for maintainability and correctness in archival/security-sensitive code.
- **Risks:** Broad staticcheck coverage may produce high maintenance churn during upgrades.
- **Study notes:** Exclusion presets (`comments`, `std-error-handling`) show bias toward signal over stylistic noise.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/LICENSE`
- **Purpose:** Apache 2.0 license text for vendored module.
- **Important symbols/config:** Standard Apache grants (copyright + patent), NOTICE/attribution requirements, warranty disclaimer.
- **Dependencies:** Legal/compliance workflows.
- **Integration role:** Governs redistribution and modification rights for Podman’s vendored copy.
- **Risks:** Compliance risk if license/notice propagation is mishandled downstream.
- **Study notes:** Patent termination clause (Section 3) can matter for enterprise redistribution reviews.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/archive.go`
- **Purpose:** Core tar pack/unpack/copy logic with ID mapping, whiteouts, xattrs, and path-safety checks.
- **Important symbols/config:** `TarOptions`, `Archiver`, `TarWithOptions`, `Unpack`, `Untar`, `createTarFile`, `createImpliedDirectories`, `ImpliedDirectoryMode`, `ReplaceFileTarWrapper`, whiteout format constants.
- **Dependencies:** stdlib `archive/tar`, `filepath`, `syscall`; `github.com/moby/go-archive/compression`, `tarheader`; `patternmatcher`; `moby/sys/user`, `sequential`; containerd logger.
- **Integration role:** Foundation used by higher-level layer import/export and `docker/podman cp`-style filesystem operations.
- **Risks:** Security-sensitive path traversal and symlink/hardlink handling; user namespace/device/xattr edge cases; mutable-fs race behavior is logged but often tolerated.
- **Study notes:** Read `createTarFile` and `Unpack` together; they encode most correctness/security invariants.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/archive_linux.go`
- **Purpose:** Linux whiteout translation between AUFS-style tar representation and overlayfs on-disk semantics.
- **Important symbols/config:** `overlayWhiteoutConverter`, `ConvertWrite`, `ConvertRead`, `trusted.overlay.opaque` vs `user.overlay.opaque`.
- **Dependencies:** `golang.org/x/sys/unix`, `moby/sys/userns`, xattr helpers.
- **Integration role:** Enables portable layer archives while preserving overlayfs deletion/opaque semantics.
- **Risks:** `mknod`/`setxattr` permissions fail in restricted envs; userns behavior differs; FIXME notes indicate nil/nil sentinel ambiguity.
- **Study notes:** Critical for understanding whiteout behavior differences between archive format and runtime FS.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/archive_other.go`
- **Purpose:** Non-Linux fallback for whiteout converter selection.
- **Important symbols/config:** `getWhiteoutConverter` always `nil`.
- **Dependencies:** Build tags (`!linux`).
- **Integration role:** Disables Linux-specific overlay translation on unsupported platforms.
- **Risks:** Platform divergence in behavior.
- **Study notes:** Confirms whiteout conversion is Linux-only in this package.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/archive_unix.go`
- **Purpose:** Unix-specific helpers for walk-root behavior, mode handling, inode/uid/gid extraction, node creation, chmod behavior.
- **Important symbols/config:** `getWalkRoot`, `getInodeFromStat`, `getFileUIDGID`, `handleTarTypeBlockCharFifo`, `handleLChmod`.
- **Dependencies:** `syscall.Stat_t`, `x/sys/unix`, `mknod` wrapper.
- **Integration role:** Supplies OS-specific behavior used by core archive pack/unpack paths.
- **Risks:** `getInodeFromStat` returns zero on unexpected type (FIXME), which could affect hardlink dedupe correctness.
- **Study notes:** Compare with Windows implementation to understand portability compromises.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/archive_windows.go`
- **Purpose:** Windows-specific path and permission semantics for tar operations.
- **Important symbols/config:** `longPathPrefix`, `addLongPathPrefix`, Windows `chmodTarEntry` policy, no-op inode/device/ownership functions.
- **Dependencies:** Windows path conventions.
- **Integration role:** Makes common tar APIs usable on Windows despite missing Unix primitives.
- **Risks:** Reduced fidelity (no real inode/hardlink ownership semantics, no device handling).
- **Study notes:** Long-path handling is essential for deep extraction paths on Windows.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/changes.go`
- **Purpose:** Filesystem diff/change detection structures and export helpers.
- **Important symbols/config:** `ChangeType`, `Change`, `Changes`, `ChangesDirs`, `ChangesSize`, `ExportChanges`, `FileInfo` tree and recursive `addChanges`.
- **Dependencies:** filesystem walk/stat, xattr capability comparison, tar writer.
- **Integration role:** Produces layer diff metadata and tar exports for changed content.
- **Risks:** Time-resolution edge cases; relies on metadata heuristics; concurrent FS mutation can cause transient inconsistencies.
- **Study notes:** `sameFsTime` and parent-dir forced modify entries explain non-obvious diff outputs.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/changes_linux.go`
- **Purpose:** Linux-optimized tree comparison using directory-entry inode data to prune unchanged subtrees.
- **Important symbols/config:** `walker`, `walk`, `readdirnames`, custom `parseDirent`, `nameIno`.
- **Dependencies:** `unix.ReadDirent`, `unsafe`, `syscall.Stat_t`.
- **Integration role:** Performance optimization for large layer comparisons.
- **Risks:** Unsafe parsing of dirents; Linux-specific assumptions; subtle correctness dependence on inode/device logic.
- **Study notes:** Key file for performance profiling of large image diff operations.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/changes_other.go`
- **Purpose:** Non-Linux diff tree collection using generic directory walks (parallel goroutines for old/new roots).
- **Important symbols/config:** `collectFileInfoForChanges`, `collectFileInfo`, Windows workaround for leading `\\`.
- **Dependencies:** `filepath.WalkDir`, `os.Lstat`.
- **Integration role:** Portable fallback when Linux inode-pruning path is unavailable.
- **Risks:** Potentially slower on large trees; relies on full traversal.
- **Study notes:** Good baseline for behavior when Linux optimization is absent.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/changes_unix.go`
- **Purpose:** Unix-specific stat comparison and hardlink helpers for diff logic.
- **Important symbols/config:** `statDifferent`, `isDir`, `getIno`, `hasHardlinks`.
- **Dependencies:** `syscall.Stat_t`.
- **Integration role:** Defines what counts as “modified” on Unix (ignores dir mtime/size).
- **Risks:** Metadata-only differences outside compared fields may be missed by design.
- **Study notes:** Directory timestamp exclusion is intentional and historically motivated.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/changes_windows.go`
- **Purpose:** Windows variant of change comparison utilities.
- **Important symbols/config:** `statDifferent` includes mtime changes for dirs; `hasHardlinks` false; inode unsupported.
- **Dependencies:** Windows file metadata model.
- **Integration role:** Keeps diff functionality available with Windows semantics.
- **Risks:** Behavioral drift from Unix diff outcomes.
- **Study notes:** Explicitly documents known Linux/Windows semantic mismatch.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/copy.go`
- **Purpose:** High-level resource copy orchestration using tar streams (source/destination inspection, rebasing, extraction).
- **Important symbols/config:** `CopyInfo*`, `PrepareArchiveCopy`, `CopyResource`, `CopyTo`, `RebaseArchiveEntries`, error vars.
- **Dependencies:** core archive pack/unpack APIs, tar reader/writer, symlink resolution helpers.
- **Integration role:** Implements `cp`-like behavior with cross-platform path semantics.
- **Risks:** Symlink chain limits and rebasing correctness are security/correctness sensitive.
- **Study notes:** `PrepareArchiveCopy` switch is the central behavior matrix for file-vs-dir copy cases.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/copy_unix.go`
- **Purpose:** Unix path normalization for copy flows.
- **Important symbols/config:** `normalizePath` via `filepath.ToSlash`.
- **Dependencies:** `filepath`.
- **Integration role:** Stabilizes path handling before logic checks/rebasing.
- **Risks:** Slash normalization assumptions can surprise callers mixing raw OS separators.
- **Study notes:** Small but widely used helper in copy path decisioning.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/copy_windows.go`
- **Purpose:** Windows path normalization for copy flows.
- **Important symbols/config:** `normalizePath` via `filepath.FromSlash`.
- **Dependencies:** `filepath`.
- **Integration role:** Converts slash style to native Windows semantics.
- **Risks:** Mixed-separator inputs still rely on later validation.
- **Study notes:** Mirrors unix file for platform symmetry.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/dev_freebsd.go`
- **Purpose:** FreeBSD-specific `mknod` signature bridge.
- **Important symbols/config:** `mknod(path, mode, dev uint64)`.
- **Dependencies:** `x/sys/unix`.
- **Integration role:** Enables device/fifo extraction on FreeBSD.
- **Risks:** Privilege-dependent behavior.
- **Study notes:** Exists due to platform syscall signature differences.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/dev_unix.go`
- **Purpose:** Non-Windows/non-FreeBSD `mknod` wrapper.
- **Important symbols/config:** casts `dev` to `int` for unix call.
- **Dependencies:** `x/sys/unix`.
- **Integration role:** Supports device/fifo creation during unpack.
- **Risks:** Type conversion assumptions across architectures.
- **Study notes:** Paired with `archive_unix.go` device handlers.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/diff.go`
- **Purpose:** Layer apply/unpack logic and empty-archive check.
- **Important symbols/config:** `UnpackLayer`, `ApplyLayer`, `ApplyUncompressedLayer`, `IsEmpty`, `applyLayerHandler`.
- **Dependencies:** tar stream parsing, compression module, whiteout constants, umask override.
- **Integration role:** Core path for applying OCI/docker-style filesystem diffs.
- **Risks:** Whiteout handling correctness is critical; Windows filename restrictions; mutating FS during unpack can create race-like edge cases.
- **Study notes:** Distinct from `Unpack` because it handles layer semantics (`.wh.*`, opaque dirs, AUFS hardlink tempdir).

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/diff_unix.go`
- **Purpose:** Unix-only umask override helper used during layer apply.
- **Important symbols/config:** `overrideUmask(newMask int) func()`.
- **Dependencies:** `x/sys/unix`.
- **Integration role:** Temporarily broadens permissions so unpack can set intended modes.
- **Risks:** Not thread-safe process-wide side effect (explicit warning in comments).
- **Study notes:** Technical debt marker (`FIXME`) for safer future design.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/diff_windows.go`
- **Purpose:** Windows no-op for umask override API compatibility.
- **Important symbols/config:** `overrideUmask` returns empty restore closure.
- **Dependencies:** None.
- **Integration role:** Keeps shared code path compileable on Windows.
- **Risks:** None significant.
- **Study notes:** Indicates permission-model divergence across OSes.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/path.go`
- **Purpose:** Public wrapper for path drive-letter validation/normalization.
- **Important symbols/config:** `CheckSystemDriveAndRemoveDriveLetter`.
- **Dependencies:** platform-specific implementation files.
- **Integration role:** Used by caller-facing path validation flows (e.g., copy-like operations).
- **Risks:** Behavior differs by OS by design.
- **Study notes:** Thin abstraction around `checkSystemDriveAndRemoveDriveLetter`.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/path_unix.go`
- **Purpose:** Unix implementation of drive-letter check (no-op).
- **Important symbols/config:** returns input path unchanged.
- **Dependencies:** build tags.
- **Integration role:** Simplifies cross-platform API.
- **Risks:** None.
- **Study notes:** Confirms Windows-specific concern is intentionally ignored on Unix.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/path_windows.go`
- **Purpose:** Windows drive-letter validation and stripping.
- **Important symbols/config:** rejects bare `C:`, rejects non-`C:` absolute paths, converts slash style, strips drive prefix.
- **Dependencies:** `filepath`, `strings`.
- **Integration role:** Enforces system-drive constraint before long-path-based operations.
- **Risks:** Hardcoded system drive `C:` assumption.
- **Study notes:** Important for security and consistency in Windows host path handling.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/time.go`
- **Purpose:** Time bounds and comparison utilities for safe timestamp application.
- **Important symbols/config:** `minTime`, `maxTime` initialized by timespec width, `boundTime`, `latestTime`.
- **Dependencies:** `syscall.Timespec`, `unsafe`.
- **Integration role:** Prevents invalid timestamp values from causing platform errors.
- **Risks:** Conservative clamping may reduce fidelity for out-of-range archive timestamps.
- **Study notes:** Used when restoring access/modify times during unpack.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/time_nonwindows.go`
- **Purpose:** Non-Windows implementations of `chtimes` and symlink-aware `lchtimes`.
- **Important symbols/config:** `timeToTimespec` emits `UTIME_OMIT` sentinel for zero times; `UtimesNanoAt(...AT_SYMLINK_NOFOLLOW)`.
- **Dependencies:** `os`, `x/sys/unix`.
- **Integration role:** Restores file and symlink timestamps accurately during extraction.
- **Risks:** `lchtimes` fallback on `ENOSYS`; platform support variability.
- **Study notes:** Zero-time handling is deliberate to avoid clobbering unspecified atime/mtime.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/time_windows.go`
- **Purpose:** Windows timestamp handling including creation-time adjustment.
- **Important symbols/config:** `chtimes` uses `os.Chtimes` then `SetFileTime` creation-time write; `lchtimes` no-op.
- **Dependencies:** `x/sys/windows`.
- **Integration role:** Improves metadata fidelity for extracted files on Windows.
- **Risks:** Symlink timestamp restoration unsupported.
- **Study notes:** Extra `CreateFile(FILE_WRITE_ATTRIBUTES)` step is Windows-specific nuance.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/whiteouts.go`
- **Purpose:** Central constants defining AUFS whiteout naming conventions.
- **Important symbols/config:** `WhiteoutPrefix`, `WhiteoutMetaPrefix`, `WhiteoutLinkDir`, `WhiteoutOpaqueDir`.
- **Dependencies:** Referenced across archive/diff/changes code.
- **Integration role:** Shared protocol constants for delete/opaque semantics in layer archives.
- **Risks:** Any mismatch with runtime/layer expectations breaks delete semantics.
- **Study notes:** Read alongside Linux converter and diff apply logic.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/wrap.go`
- **Purpose:** Utility to synthesize small tar archives from string path/content pairs.
- **Important symbols/config:** `Generate`, `parseStringPairs`.
- **Dependencies:** tar writer, in-memory buffer.
- **Integration role:** Likely test/helper convenience.
- **Risks:** Buffers entire archive in memory; minimal metadata control.
- **Study notes:** Comments explicitly mark streaming/metadata as future improvements.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/xattr_supported.go`
- **Purpose:** xattr get/set wrappers for supported Unix-like OSes with error normalization.
- **Important symbols/config:** `lgetxattr`, `lsetxattr`, dynamic buffer growth on `ERANGE`, `wrapPathError`.
- **Dependencies:** `x/sys/unix`, `fs.PathError`.
- **Integration role:** Preserves/restores security metadata (notably capabilities) during pack/unpack/diff.
- **Risks:** Permission/fs capability differences can fail operations unless best-effort mode is enabled elsewhere.
- **Study notes:** Returns `(nil, nil)` when attr absent, which callers rely on heavily.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/xattr_supported_linux.go`
- **Purpose:** Linux-specific “no attribute” errno mapping.
- **Important symbols/config:** `noattr = unix.ENODATA`.
- **Dependencies:** `x/sys/unix`.
- **Integration role:** Enables portable absent-xattr detection in shared code.
- **Risks:** None significant.
- **Study notes:** Platform errno differences are abstracted here.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/xattr_supported_unix.go`
- **Purpose:** Darwin/FreeBSD/NetBSD absent-xattr errno mapping.
- **Important symbols/config:** `noattr = unix.ENOATTR`.
- **Dependencies:** `x/sys/unix`.
- **Integration role:** Same abstraction role as Linux variant.
- **Risks:** None significant.
- **Study notes:** Keeps `lgetxattr` logic OS-neutral.

### `sources/virtualization-containers/podman/vendor/github.com/moby/go-archive/xattr_unsupported.go`
- **Purpose:** Stub xattr functions on unsupported platforms.
- **Important symbols/config:** `lgetxattr` returns nil,nil; `lsetxattr` returns nil.
- **Dependencies:** build tags.
- **Integration role:** Allows code to compile/run without xattr support.
- **Risks:** Silent metadata loss on unsupported OSes.
- **Study notes:** Important caveat when comparing behavior across platforms.

