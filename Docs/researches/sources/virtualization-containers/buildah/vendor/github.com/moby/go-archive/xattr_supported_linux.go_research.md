# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/xattr_supported_linux.go

Source group: `group-027743-5c2e30525d2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/.gitattributes`
- **Purpose:** Enforces Git text/diff behavior for Go sources.
- **Important config:** `*.go -text diff=golang` plus `*.go text eol=lf` (Go-aware diffs, LF normalization).
- **Integration/deps:** Affects contributor tooling and patch readability; no runtime impact.
- **Risks/study notes:** Mixed `-text` and `text` rules on same glob are subtle; review actual Git precedence if line-ending issues appear.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/.gitignore`
- **Purpose:** Excludes local coverage artifact.
- **Important config:** `/coverage.txt`.
- **Integration/deps:** Dev hygiene only.
- **Risks/study notes:** Minimal; CI artifacts may still need separate ignore patterns elsewhere.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/.golangci.yml`
- **Purpose:** Lint/format policy for this vendored module.
- **Important config:** Enables `errorlint`, `unconvert`, `unparam`; `staticcheck` uses `all` minus `QF1008`, `ST1003`; formatters `gofumpt`, `goimports`.
- **Integration/deps:** Tied to `golangci-lint` v2 behavior and formatter pipelines.
- **Risks/study notes:** Broad `staticcheck all` can surface many findings on upgrades; exclusions (`comments`, `std-error-handling`) reduce noise but may hide style regressions.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/LICENSE`
- **Purpose:** Apache-2.0 license text for redistribution/compliance.
- **Important symbols/config:** Standard Apache sections for copyright, patent grant, redistribution, disclaimer.
- **Integration/deps:** Governs legal use in Buildah’s vendored dependency chain.
- **Risks/study notes:** Ensure NOTICE/attribution obligations are satisfied when redistributing modified vendor content.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/archive.go`
- **Purpose:** Core tar/archive pack/unpack, metadata handling, ID remap, whiteout conversion plumbing.
- **Important symbols/config:** `TarOptions`, `Archiver`, `ImpliedDirectoryMode`, `WhiteoutFormat`, `Tarballer`, `createTarFile`, `Unpack`, `Untar`, `CopyWithTar`, `CopyFileWithTar`.
- **Dependencies/integration role:** Uses `compression`, `tarheader`, `patternmatcher`, `moby/sys/user`, `sequential` I/O, xattr helpers, OS-specific hooks (`handleTarTypeBlockCharFifo`, `handleLChmod`, etc.).
- **Risks/study notes:** Security-sensitive path breakout checks for symlink/hardlink; userns/xattr/chown behavior differs by platform; mutating `mods` map in `ReplaceFileTarWrapper` means caller should not reuse concurrently.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/archive_linux.go`
- **Purpose:** Linux-only whiteout translation between overlayfs on-disk format and AUFS tar format.
- **Important symbols/config:** `overlayWhiteoutConverter`, `trusted.overlay.opaque` vs `user.overlay.opaque`, handling `.wh..wh..opq` and `.wh.*`.
- **Dependencies/integration role:** Uses `userns` detection and `unix.Setxattr`/`unix.Mknod`; plugged via `getWhiteoutConverter`.
- **Risks/study notes:** Requires privileges for xattr/mknod; wrong whiteout handling can corrupt layer semantics.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/archive_other.go`
- **Purpose:** Non-Linux fallback for whiteout converter.
- **Important symbols/config:** `getWhiteoutConverter` always `nil`.
- **Integration/deps:** Disables overlay-specific conversion on unsupported OS.
- **Risks/study notes:** Cross-platform behavior differs; tests must account for Linux-only whiteout logic.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/archive_unix.go`
- **Purpose:** Unix platform helpers for walk roots, perms, inode/uid/gid extraction, device/FIFO creation, chmod.
- **Important symbols/config:** `getWalkRoot`, `chmodTarEntry`, `getInodeFromStat`, `getFileUIDGID`, `handleTarTypeBlockCharFifo`.
- **Dependencies/integration role:** Backing implementation for `archive.go` creation/extraction paths.
- **Risks/study notes:** Contains FIXME where stat type mismatch currently returns `0,nil`; could hide hardlink detection bugs.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/archive_windows.go`
- **Purpose:** Windows-specific path/perms behavior and no-op stubs for unsupported Unix semantics.
- **Important symbols/config:** `longPathPrefix`, `addLongPathPrefix`, chmod normalization (`0o755` mask + `+x`), stubbed ownership/device helpers.
- **Integration/deps:** Enables long-path-safe archiving on Windows.
- **Risks/study notes:** UID/GID and special node semantics are effectively absent; behavior diverges from Linux.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/changes.go`
- **Purpose:** Compute filesystem deltas and export them as layer-style tar changes.
- **Important symbols/config:** `ChangeType`, `Change`, `collectChanges`, `ChangesDirs`, `ChangesSize`, `ExportChanges`, `FileInfo` tree diff logic.
- **Dependencies/integration role:** Relies on whiteout constants, xattr capture (`security.capability`), hardlink size dedupe.
- **Risks/study notes:** Time granularity compatibility logic (`sameFsTime`) can mask tiny mtime differences; live filesystem mutation during walk can produce transient inconsistencies.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/changes_linux.go`
- **Purpose:** Linux-optimized tree comparison using inode/device-aware pruning.
- **Important symbols/config:** `walker`, `readdirnames`, custom `parseDirent`, inode-based skip when entries identical.
- **Dependencies/integration role:** Uses `unix.ReadDirent`, `syscall.Stat_t`, unsafe dirent parsing for performance.
- **Risks/study notes:** Unsafe parsing is correctness-sensitive; inode/device assumptions can miss content changes if FS semantics are unusual.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/changes_other.go`
- **Purpose:** Non-Linux diff tree collection via concurrent full walks.
- **Important symbols/config:** `collectFileInfoForChanges`, `collectFileInfo`.
- **Dependencies/integration role:** Simpler fallback without Linux inode pruning.
- **Risks/study notes:** Higher syscall cost on large trees; Windows path quirks handled with explicit workaround.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/changes_unix.go`
- **Purpose:** Unix change-comparison primitives.
- **Important symbols/config:** `statDifferent`, `getIno`, `hasHardlinks`, `FileInfo.isDir`.
- **Dependencies/integration role:** Used by generic diff logic in `changes.go`.
- **Risks/study notes:** Ignores directory mtime/size intentionally; behavior may surprise when auditing metadata-only changes.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/changes_windows.go`
- **Purpose:** Windows variant of stat comparison and stubs for inode/hardlinks.
- **Important symbols/config:** `statDifferent` includes modtime for dirs; `getIno` empty return; `hasHardlinks` false.
- **Integration/deps:** Simplifies behavior under NTFS semantics.
- **Risks/study notes:** No hardlink-aware sizing/diff optimization; can overcount or miss Linux-equivalent nuances.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/copy.go`
- **Purpose:** High-level copy semantics (`docker cp` style) via tar streaming/rebasing.
- **Important symbols/config:** `CopyInfo`, `CopyResource`, `PrepareArchiveCopy`, `RebaseArchiveEntries`, path helpers, copy error sentinels.
- **Dependencies/integration role:** Bridges source/destination path resolution with `TarWithOptions` + `Untar`.
- **Risks/study notes:** Symlink resolution policy is complex and security-sensitive; archive entry rebasing must preserve link targets and format (PAX override prevents USTAR name limits).

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/copy_unix.go`
- **Purpose:** Unix path normalization for copy flows.
- **Important symbols/config:** `normalizePath` -> `filepath.ToSlash`.
- **Integration/deps:** Ensures consistent slash semantics in shared copy logic.
- **Risks/study notes:** Slash normalization assumptions should be reviewed if mixed platform path inputs are passed in tests.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/copy_windows.go`
- **Purpose:** Windows path normalization for copy flows.
- **Important symbols/config:** `normalizePath` -> `filepath.FromSlash`.
- **Integration/deps:** Mirrors Unix variant for OS-native separators.
- **Risks/study notes:** Required for correct Windows path handling; minimal logic otherwise.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/dev_freebsd.go`
- **Purpose:** FreeBSD-specific `mknod` adapter.
- **Important symbols/config:** `mknod` uses `unix.Mknod(path, mode, dev)` with `uint64`.
- **Integration/deps:** Consumed by Unix archive extraction for device/FIFO nodes.
- **Risks/study notes:** Privilege and filesystem policy still govern success.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/dev_unix.go`
- **Purpose:** Non-Windows/non-FreeBSD `mknod` adapter.
- **Important symbols/config:** Casts `dev` to `int` for `unix.Mknod`.
- **Integration/deps:** Same integration point as FreeBSD variant.
- **Risks/study notes:** Type conversion assumptions rely on platform ABI; generally fine on supported targets.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/diff.go`
- **Purpose:** Apply/export layer diffs with whiteout semantics and optional decompression.
- **Important symbols/config:** `UnpackLayer`, `ApplyLayer`, `ApplyUncompressedLayer`, `IsEmpty`, AUFS whiteout handling (`.wh..wh..plnk`, `.wh..wh..opq`).
- **Dependencies/integration role:** Central layer-apply path used by container image extraction workflows.
- **Risks/study notes:** Breakout/path traversal checks are critical; AUFS hardlink tempdir logic is specialized and easy to regress; mutating destination with `RemoveAll` is destructive by design.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/diff_unix.go`
- **Purpose:** Unix umask override helper for extraction semantics.
- **Important symbols/config:** `overrideUmask(newMask int)`.
- **Integration/deps:** Used by layer apply handler to avoid restrictive process umask.
- **Risks/study notes:** Not thread-safe process-wide side effect (explicit warning in comments).

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/diff_windows.go`
- **Purpose:** Windows no-op for umask override.
- **Important symbols/config:** `overrideUmask` returns empty restore function.
- **Integration/deps:** Keeps cross-platform API consistent.
- **Risks/study notes:** None beyond platform semantic divergence.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/path.go`
- **Purpose:** Public wrapper for system-drive validation/drive-letter stripping.
- **Important symbols/config:** `CheckSystemDriveAndRemoveDriveLetter`.
- **Integration/deps:** Delegates to OS-specific implementation; used in path validation flows.
- **Risks/study notes:** Behavior differs significantly by OS; callers should avoid assuming Unix-style no-op on Windows.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/path_unix.go`
- **Purpose:** Unix implementation of drive-check helper.
- **Important symbols/config:** `checkSystemDriveAndRemoveDriveLetter` returns input unchanged.
- **Integration/deps:** Satisfies shared API surface.
- **Risks/study notes:** None (intentional no-op).

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/path_windows.go`
- **Purpose:** Windows enforcement that absolute drive-letter paths must be on `C:`; strips drive prefix.
- **Important symbols/config:** Rejects bare `C:`, rejects non-system drive absolute paths, normalizes slashes.
- **Integration/deps:** Important for safe `docker cp`-style path resolution.
- **Risks/study notes:** Hard-coded system drive assumption (`C:`) may not match atypical environments.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/time.go`
- **Purpose:** Time bound utilities to avoid invalid filesystem timestamp ranges.
- **Important symbols/config:** `minTime`, `maxTime` init based on `Timespec` width, `boundTime`, `latestTime`.
- **Integration/deps:** Used during tar extraction time-setting.
- **Risks/study notes:** Out-of-range timestamps silently clamp to epoch (`minTime`), which may hide metadata fidelity issues.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/time_nonwindows.go`
- **Purpose:** Non-Windows file/symlink timestamp mutation helpers.
- **Important symbols/config:** `chtimes`, `lchtimes`, `timeToTimespec` with `UTIME_OMIT` for zero values.
- **Dependencies/integration role:** Backing time metadata writes in extraction.
- **Risks/study notes:** `lchtimes` depends on `UtimesNanoAt` support; returns `ENOSYS` unchanged.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/time_windows.go`
- **Purpose:** Windows timestamp updates, including creation time via WinAPI.
- **Important symbols/config:** `chtimes` uses `os.Chtimes` + `windows.SetFileTime`; `lchtimes` no-op.
- **Integration/deps:** Improves metadata behavior over plain `os.Chtimes`.
- **Risks/study notes:** Symlink timestamp handling is effectively unsupported (`lchtimes` returns nil).

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/whiteouts.go`
- **Purpose:** Defines whiteout naming constants for layered filesystem semantics.
- **Important symbols/config:** `WhiteoutPrefix`, `WhiteoutMetaPrefix`, `WhiteoutLinkDir`, `WhiteoutOpaqueDir`.
- **Integration/deps:** Referenced across diff/apply/export and overlay conversion logic.
- **Risks/study notes:** These constants encode protocol-level behavior; changes are breaking for layer compatibility.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/wrap.go`
- **Purpose:** Small helper to generate tar archives from string path/content pairs.
- **Important symbols/config:** `Generate`, `parseStringPairs`.
- **Integration/deps:** Useful for tests or lightweight archive construction.
- **Risks/study notes:** Fully buffers output in memory; metadata controls are minimal (known FIXME).

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/xattr_supported.go`
- **Purpose:** Extended attribute read/write wrappers for supported Unix-like OSes.
- **Important symbols/config:** `lgetxattr`, `lsetxattr`, `wrapPathError`; ERANGE retry logic.
- **Dependencies/integration role:** Used for capabilities and overlay opaque flags in archive metadata.
- **Risks/study notes:** xattr permissions/FS support vary; callers must tolerate nil result when attribute missing.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/xattr_supported_linux.go`
- **Purpose:** Linux-specific missing-xattr sentinel.
- **Important symbols/config:** `noattr = unix.ENODATA`.
- **Integration/deps:** Consumed by generic xattr helper to treat “attribute missing” as non-error.
- **Risks/study notes:** Small but correctness-critical platform constant.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/xattr_supported_unix.go`
- **Purpose:** Darwin/FreeBSD/NetBSD missing-xattr sentinel.
- **Important symbols/config:** `noattr = unix.ENOATTR`.
- **Integration/deps:** Same role as Linux variant with OS-specific errno.
- **Risks/study notes:** Ensures portability of “xattr absent” behavior.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/go-archive/xattr_unsupported.go`
- **Purpose:** Stub xattr implementation on unsupported platforms.
- **Important symbols/config:** `lgetxattr` returns `(nil,nil)`, `lsetxattr` returns `nil`.
- **Integration/deps:** Lets archive code compile/run where xattrs are unavailable.
- **Risks/study notes:** Silent no-op can drop security metadata without explicit warning.

