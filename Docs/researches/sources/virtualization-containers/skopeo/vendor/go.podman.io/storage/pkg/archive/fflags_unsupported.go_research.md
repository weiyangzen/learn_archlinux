# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/fflags_unsupported.go

Source group: `group-037560-e2e198bef3ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/README.md`
- **Purpose:** Minimal package-level statement: this package provides archive file helpers.
- **Integration role:** Serves as entry pointer to a broad tar/compression/copy/diff subsystem.
- **Risk:** No usage guidance in README; behavior details must be inferred from code.
- **Study notes:** Start from `archive.go` for API surface and `diff.go`/`changes.go` for layer semantics.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/archive.go`
- **Purpose:** Core archive engine for tar create/extract, compression detection, whiteout conversion hooks, ownership mapping, and copy-via-tar operations.
- **Important symbols/config:**
- `TarOptions` is the central behavior switchboard (`IncludeFiles`, `ExcludePatterns`, `UIDMaps/GIDMaps`, `WhiteoutFormat`, `NoOverwriteDirNonDir`, `ForceMask`, `Timestamp`, etc.).
- `Archiver` wraps `Tar`/`Untar` with pluggable ID mappings and chown policy.
- Compression enums and `DetectCompression`/`DecompressStream`/`CompressStream` support uncompressed, gzip, bzip2, xz, zstd.
- `extractTarFileEntry`, `Unpack`, `Untar`, `TarWithOptions`, `CopyWithTar`, `CopyFileWithTar` implement data path.
- **Dependencies:** stdlib tar/fs/path/syscall/time; `idtools`, `fileutils`, `system`, `unshare`, `pools`, `promise`; external `pgzip`, `xz`, `logrus`.
- **Integration role:** This file is the package hub; other OS/build-tag files provide platform-specific implementations called from here.
- **Risks:**
- Security-sensitive breakout checks rely on `filepath.Join` + prefix logic; correctness is critical.
- Partial-error behavior logs and skips some tar walk failures, potentially hiding data drift.
- Xattr handling intentionally ignores some failures (`ENOTSUP`, userns `EPERM`), which can reduce fidelity.
- `ForceMask` changes type/mode behavior and disables chown path, affecting metadata expectations.
- **Study notes:** Trace call chains `TarWithOptions -> prepareAddFile/addFile` and `Untar -> Unpack -> extractTarFileEntry`; validate remap logic in `remapIDs`.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/archive_110.go`
- **Purpose:** Go 1.10+ behavior for tar headers in copy-pass mode.
- **Important symbols/config:** `copyPassHeader` forces PAX format; `maybeTruncateHeaderModTime` truncates unknown-format mtimes to seconds.
- **Integration role:** Reduces false-positive diffs due to tar time precision/rounding behavior.
- **Risk:** Time truncation trades precision for comparison stability.
- **Study notes:** Compare with `archive_19.go` no-op behavior.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/archive_19.go`
- **Purpose:** Pre-Go-1.10 compatibility stubs.
- **Important symbols/config:** `copyPassHeader` and `maybeTruncateHeaderModTime` are no-ops.
- **Integration role:** Keeps older toolchain builds compiling with reduced feature behavior.
- **Risk:** Behavior divergence versus modern builds.
- **Study notes:** Mostly historical; likely irrelevant in modern toolchains.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/archive_bsd.go`
- **Purpose:** BSD/macOS `handleLChmod` implementation.
- **Important symbols/config:** Uses `unix.Fchmodat(..., AT_SYMLINK_NOFOLLOW)` and optional `forceMask`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Platform-specific chmod semantics during extraction.
- **Risk:** Permission application correctness depends on OS syscall support nuances.
- **Study notes:** Compare with Linux/windows variants for symlink handling differences.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/archive_linux.go`
- **Purpose:** Linux-specific whiteout conversion and file-owner/chmod helpers.
- **Important symbols/config:**
- `GetWhiteoutConverter` returns `overlayWhiteoutConverter` for `OverlayWhiteoutFormat`.
- `ConvertWrite` maps overlayfs deletion markers/opaque dirs into AUFS tar whiteouts.
- `ConvertRead`/`ConvertReadWithHandler` reverse AUFS whiteouts back to overlayfs constructs (`mknod`, opaque xattr).
- `GetFileOwner`, `isWhiteOut`, Linux `handleLChmod`.
- **Dependencies:** `system`, `idtools`, `unix`, syscall stat fields.
- **Integration role:** Critical bridge between tar layer format and overlayfs on-disk semantics.
- **Risks:**
- Complex lower-layer checks (`rolayers`) can misclassify opaque dir behavior if inputs are incomplete.
- `mknod`/xattr operations require privileges and may fail in constrained environments.
- **Study notes:** Test matrix should include opaque dirs, parent whiteouts, and ENOTDIR edge cases.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/archive_other.go`
- **Purpose:** Non-Linux stubs for whiteout converter and file owner query.
- **Important symbols/config:** `GetWhiteoutConverter` returns `nil`; `GetFileOwner` returns zeros.
- **Integration role:** Disables Linux-specific overlay logic on other platforms.
- **Risk:** Feature parity differs significantly off Linux.
- **Study notes:** Check call sites for safe behavior when converter is nil.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/archive_unix.go`
- **Purpose:** Shared Unix helpers for stat-to-tar mapping, path canonicalization, device handling, hardlinks.
- **Important symbols/config:**
- `init` assigns `sysStatOverride = statUnix`.
- `statUnix` fills UID/GID/devmajor/devminor from `syscall.Stat_t`.
- `getWalkRoot`, `CanonicalTarNameForPath`, `chmodTarEntry`, `handleTarTypeBlockCharFifo`, `handleLLink`.
- **Dependencies:** `unix`, `system`, `idtools`.
- **Integration role:** Provides most non-Windows filesystem semantics for archive creation/extraction.
- **Risk:** Low-level device and hardlink operations are portability-sensitive.
- **Study notes:** Understand this file before debugging ownership/mknod/link behaviors on Unix.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/archive_windows.go`
- **Purpose:** Windows-specific path and metadata handling for archive operations.
- **Important symbols/config:**
- `fixVolumePathPrefix` via `longpath.AddPrefix`.
- Tar name canonicalization converts `\` to `/` and rejects unexpected `/` in input.
- `chmodTarEntry` forces executable bits then masks to `0755`.
- Device/inode/chown-related funcs are mostly no-op or defaults.
- **Dependencies:** `longpath`, `idtools`.
- **Integration role:** Makes Unix-oriented tar format usable on Windows host semantics.
- **Risk:** Metadata fidelity is intentionally reduced (ownership/devices/hardlinks limitations).
- **Study notes:** Windows behavior differences can explain cross-platform test mismatches.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/archive_zstd.go`
- **Purpose:** zstd reader/writer adapters.
- **Important symbols/config:** `wrapperZstdDecoder` wraps `klauspost/compress/zstd.Decoder` into required interfaces.
- **Dependencies:** `github.com/klauspost/compress/zstd`.
- **Integration role:** Backend used by `DecompressStream`/`CompressStream` for zstd support.
- **Risk:** Minimal; mostly glue code.
- **Study notes:** Combined with `tryProcFilter` fallback path in `archive.go` for external `zstd` binary use.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/changes.go`
- **Purpose:** Generic change detection and change export logic for layer diffs.
- **Important symbols/config:**
- `ChangeType` (`A`, `C`, `D`) and `Change`.
- `Changes`/`changes` walk rw layer vs lower layers with whiteout-aware logic.
- `FileInfo` tree model, `ChangesDirs`, `ChangesSize`, `ExportChanges`.
- AUFS helpers: `aufsDeletedFile`, `aufsMetadataSkip`, `aufsWhiteoutPresent`.
- **Dependencies:** `system`, `idtools`, `fileutils`, `pools`, `logrus`.
- **Integration role:** Produces structured filesystem deltas and serializes them into tar changesets.
- **Risks:**
- Timestamp precision workaround (`sameFsTime`) can hide very small modifications.
- Whiteout and parent-directory modify synthesis is subtle; ordering mistakes affect replay correctness.
- **Study notes:** Diff correctness hinges on `statDifferent` (platform-specific files) plus xattr/symlink target comparisons.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/changes_linux.go`
- **Purpose:** Linux-optimized tree collection and overlay-specific change semantics.
- **Important symbols/config:**
- `walker` uses `getdents` inode data to prune unchanged subtrees.
- `collectFileInfoForChanges` optimized for change detection (not full tree reproduction).
- `OverlayChanges`, `overlayDeletedFile`, `overlayLowerContainsWhiteout`.
- Custom `readdirnames`/`parseDirent` to include inode numbers.
- **Dependencies:** `unix.ReadDirent`, `system` xattrs, syscall stat.
- **Integration role:** Performance-critical for large image diff computations on Linux.
- **Risks:**
- Uses `unsafe` parsing of dirents; correctness depends on kernel/ABI assumptions.
- Overlay opaque/whiteout interpretation is complex and easy to regress.
- **Study notes:** Benchmark and validate against pathological layer trees and mixed whiteout states.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/changes_other.go`
- **Purpose:** Non-Linux implementation of file-info collection for directory diff.
- **Important symbols/config:** Concurrently collects old/new trees via `collectFileInfo`; skips mount-crossing dirs.
- **Dependencies:** `system.Lstat`, `filepath.WalkDir`, goroutines/channels.
- **Integration role:** Functional fallback where Linux inode-pruning optimization is unavailable.
- **Risk:** More syscall-heavy on large trees; less optimized.
- **Study notes:** Windows path normalization workaround addresses known `filepath.Join` behavior.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/changes_unix.go`
- **Purpose:** Unix definitions for stat comparison and hardlink/inode helpers.
- **Important symbols/config:**
- `statDifferent` compares mode, remapped owner, rdev, flags, mtime, and size (non-dir).
- `isDir`, `getIno`, `hasHardlinks`.
- **Dependencies:** `idtools` mapping and `system.StatT`.
- **Integration role:** Core comparator feeding change decisions.
- **Risk:** Ownership remap logic affects diff outputs across user namespaces.
- **Study notes:** Inspect with `idMappings` enabled to understand cross-host/container diff normalization.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/changes_windows.go`
- **Purpose:** Windows-specific stat comparison and stubs for inode/hardlink checks.
- **Important symbols/config:** `statDifferent` uses mtim/mode/size (non-dir); hardlink logic disabled.
- **Integration role:** Simplified comparator for Windows capability set.
- **Risk:** Reduced fidelity vs Unix (no inode/hardlink semantics).
- **Study notes:** Expect different diff granularity on Windows.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/copy.go`
- **Purpose:** High-level archive-based resource copy API and path/symlink semantics.
- **Important symbols/config:**
- Error sentinels: `ErrNotDirectory`, `ErrDirNotExists`, `ErrCannotCopyDir`, `ErrInvalidCopySource`.
- Path helpers (`PreserveTrailingDotOrSeparator`, `SplitPathDirEntry`, `assertsDirectory`).
- `CopyInfoSourcePath` / `CopyInfoDestinationPath` for source/destination classification.
- `PrepareArchiveCopy`, `RebaseArchiveEntries`, `CopyResource`, `CopyTo`, `ResolveHostSourcePath`, `GetRebaseName`.
- **Dependencies:** `TarWithOptions`, `Untar`, `fileutils`, `logrus`.
- **Integration role:** User-facing copy behavior equivalent to nuanced `cp` semantics over tar streams.
- **Risks:**
- Symlink resolution rules differ between source and destination by design; easy misuse point.
- Rebase logic depends on correct trailing `/.` and separator preservation.
- **Study notes:** Good file to study behavioral contracts for CLI/API copy operations.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/copy_unix.go`
- **Purpose:** Unix path normalization (`filepath.ToSlash`).
- **Integration role:** Harmonizes path handling for copy logic.
- **Risk:** Minimal.
- **Study notes:** Cross-check with windows variant for separator semantics.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/copy_windows.go`
- **Purpose:** Windows path normalization (`filepath.FromSlash`).
- **Integration role:** Ensures copy path helpers operate in native Windows style.
- **Risk:** Minimal.
- **Study notes:** Together with `copy.go` path predicates, affects trailing separator logic.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/diff.go`
- **Purpose:** Applies tar layer diffs (`UnpackLayer`, `ApplyLayer`) with whiteout semantics and metadata handling.
- **Important symbols/config:**
- `UnpackLayer` processes entries, AUFS metadata (`.wh..wh.*`), hardlink workaround via temp dir.
- `ApplyLayer` / `ApplyUncompressedLayer` / `applyLayerHandler` including optional decompression.
- Uses `resetImmutable` and deferred directory timestamp/flag application.
- **Dependencies:** `fileutils`, `idtools`, `system`, `pools`, `logrus`.
- **Integration role:** Runtime layer-application path for container/image storage.
- **Risks:**
- Complex whiteout and hardlink logic; invalid archive edge cases can fail mid-apply.
- Calls `Umask(0)` temporarily; must be restored reliably.
- **Study notes:** Correlate with `extractTarFileEntry` and `fflags_*` for immutable/flags behavior.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/fflags_bsd.go`
- **Purpose:** FreeBSD file-flag roundtrip via tar PAX (`SCHILY.fflags`), including immutable reset helper.
- **Important symbols/config:**
- `parseFileFlags` / `formatFileFlags`.
- `ReadFileFlagsToTarHeader`, `WriteFileFlagsFromTarHeader`.
- `resetImmutable` clears immutable bits before modification.
- **Dependencies:** FreeBSD flag constants from `system`, syscall stat flags.
- **Integration role:** Preserves BSD-specific metadata during archive export/import and diff application.
- **Risk:** Unknown flag token/value errors can abort operations.
- **Study notes:** Required for correct behavior on FreeBSD immutable/append-only files.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/fflags_unsupported.go`
- **Purpose:** Non-FreeBSD no-op implementations for file flags/immutable reset.
- **Integration role:** Keeps common call sites simple without platform checks.
- **Risk:** File flags are not preserved on unsupported platforms.
- **Study notes:** Confirms metadata portability limits.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/filter.go`
- **Purpose:** External process filter execution helper (e.g., pigz/zstd) with cached binary lookup and error propagation.
- **Important symbols/config:**
- `getFilterPath` caches `exec.LookPath` results in `sync.Map`.
- `tryProcFilter` pipes input through command and returns reader for stdout.
- `errorRecordingReader` prioritizes upstream read errors over subprocess errors.
- **Dependencies:** `os/exec`, `io.Pipe`, sync primitives.
- **Integration role:** Performance/compatibility path in (de)compression functions.
- **Risk:** External command dependency; stderr wrapping can vary by tool output.
- **Study notes:** Validate behavior when command missing, stdin read fails, or command exits non-zero.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/time_linux.go`
- **Purpose:** Linux timespec conversion with `UTIME_OMIT` behavior for zero times.
- **Integration role:** Used when setting symlink times via `LUtimesNano`.
- **Risk:** Linux-specific special constant encoding must remain correct.
- **Study notes:** Important for preserving tar time semantics with missing timestamps.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/time_unsupported.go`
- **Purpose:** Non-Linux timespec fallback conversion.
- **Integration role:** Provides generic equivalent without `UTIME_OMIT`.
- **Risk:** Zero-time semantics differ from Linux behavior.
- **Study notes:** Useful when comparing timestamp behavior across OSes.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/whiteouts.go`
- **Purpose:** Defines canonical whiteout constants used throughout diff/archive code.
- **Important symbols/config:** `WhiteoutPrefix`, `WhiteoutMetaPrefix`, `WhiteoutLinkDir`, `WhiteoutOpaqueDir`.
- **Integration role:** Shared naming contract across export/import/apply and overlay converters.
- **Risk:** Constant mismatch would break deletion semantics.
- **Study notes:** Keep aligned with AUFS/overlay expectations in `archive_linux.go` and `diff.go`.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/archive/wrap.go`
- **Purpose:** Small helper to generate tar archives from in-memory string pairs.
- **Important symbols/config:** `Generate(input ...string)` and internal `parseStringPairs`.
- **Integration role:** Utility for tests/simple archive construction.
- **Risk:** Buffers full archive in memory; no metadata controls beyond name/size.
- **Study notes:** Not suitable for large payloads or production metadata-sensitive workflows.

