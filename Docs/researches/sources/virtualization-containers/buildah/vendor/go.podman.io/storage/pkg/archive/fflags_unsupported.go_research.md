# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/fflags_unsupported.go

Source group: `group-028023-f69c5f10b988`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/README.md`
- **Purpose:** Package-level intent: helpers for archive (mainly tar/layer) handling.
- **Integration role:** Entry hint for the rest of the package; real behavior is implemented in the Go files.
- **Risk:** README is minimal; behavior details must be learned from code and tests.
- **Study notes:** Treat this package as storage/layer plumbing used by copy/diff/apply flows.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/archive.go`
- **Purpose:** Core tar/compression pack/unpack engine plus high-level `Archiver` operations (`TarWithOptions`, `Untar`, `CopyWithTar`, etc.).
- **Important symbols/config:** `TarOptions` (include/exclude, ID maps, chown, whiteout format, overwrite rules, force mask, timestamp), `Compression`/`WhiteoutFormat`, `Archiver`, `DecompressStream`/`CompressStream`, `extractTarFileEntry`, `remapIDs`, `ReplaceFileTarWrapper`.
- **Dependencies:** stdlib tar/io/fs/path/syscall/time; `idtools`, `fileutils`, `system`, `unshare`, `pools`, `promise`; compressors (`pgzip`, `xz`, zstd wrapper); optional external filters via `tryProcFilter`.
- **Integration role:** Foundation for layer creation/extraction, copy semantics, metadata mapping, xattrs, and whiteout conversion used by higher-level storage/driver logic.
- **Risks:** Path-breakout checks rely on prefix/path-clean logic; mutation during walk is tolerated (possible missing files); external filter binaries (`pigz`, `zstd`) can change behavior/perf; metadata/xattr/chown errors vary by userns/fs; Darwin `remapIDs` override-xattr parse block appears error-prone.
- **Study notes:** Follow dataflow `TarWithOptions -> tarWithOptionsTo -> prepareAddFile/addFile` and `Untar -> Unpack -> extractTarFileEntry`; whiteout conversion hooks are key for overlay/AUFS compatibility.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/archive_110.go`
- **Purpose:** Go>=1.10 behavior for copy-pass metadata precision.
- **Important symbols/config:** `copyPassHeader` forces `tar.FormatPAX`; `maybeTruncateHeaderModTime` truncates to seconds when format unknown.
- **Dependencies:** `archive/tar`, `time`.
- **Integration role:** Controls timestamp fidelity/normalization during archive write.
- **Risks:** Time truncation can hide sub-second changes in comparisons.
- **Study notes:** Relevant to diff correctness and copy-pass semantics.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/archive_19.go`
- **Purpose:** Legacy (<go1.10) no-op implementations for copy-pass time handling.
- **Important symbols/config:** Empty `copyPassHeader`, `maybeTruncateHeaderModTime`.
- **Integration role:** Build-tag compatibility shim.
- **Risks:** Behavior divergence on very old toolchains.
- **Study notes:** Mostly historical/backward-compat code.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/archive_bsd.go`
- **Purpose:** BSD/macOS implementation of symlink-safe chmod.
- **Important symbols/config:** `handleLChmod` via `unix.Fchmodat(..., AT_SYMLINK_NOFOLLOW)`.
- **Dependencies:** `x/sys/unix`.
- **Integration role:** Platform hook used from extraction path.
- **Risks:** Platform syscall semantics and permission-mask overrides.
- **Study notes:** Compare with Linux/Windows `handleLChmod` differences.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/archive_linux.go`
- **Purpose:** Linux-specific whiteout conversion and Linux chmod/ownership helpers.
- **Important symbols/config:** `GetWhiteoutConverter`, `overlayWhiteoutConverter` (`ConvertWrite`, `ConvertRead`), `GetFileOwner`, `isWhiteOut`, Linux `handleLChmod`.
- **Dependencies:** `unix`, `syscall`, `idtools`, `system`.
- **Integration role:** Bridges overlayfs on-disk semantics with AUFS-style tar whiteouts during export/import.
- **Risks:** Whiteout/opaque-dir logic is subtle; incorrect lower-layer detection can misrepresent deletes; xattr/mknod/chown require privilege and compatible fs.
- **Study notes:** Core for layer correctness on Linux image diff/apply.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/archive_other.go`
- **Purpose:** Non-Linux fallback stubs.
- **Important symbols/config:** `GetWhiteoutConverter` returns `nil`; `GetFileOwner` returns zeros.
- **Integration role:** Compile-time portability where Linux-specific features are unavailable.
- **Risks:** Feature gaps on non-Linux (no whiteout conversion/file owner introspection).
- **Study notes:** Callers must tolerate no-op behavior off Linux.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/archive_unix.go`
- **Purpose:** Unix shared helpers for stat mapping, mknod/link handling, path canonicalization.
- **Important symbols/config:** `statUnix` (UID/GID/devmajor/devminor), `getWalkRoot`, `CanonicalTarNameForPath`, `handleTarTypeBlockCharFifo`, `handleLLink`, inode/uidgid extractors.
- **Dependencies:** `syscall`, `x/sys/unix`, `system`, `idtools`.
- **Integration role:** Supplies common Unix implementations used by tar write/read pipelines.
- **Risks:** Device/inode assumptions and low-level syscalls; wrong handling affects hardlinks/dev nodes.
- **Study notes:** `sysStatOverride` initialization in `init()` is important for avoiding extra OS lookups.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/archive_windows.go`
- **Purpose:** Windows-specific path/mode/archive adaptations.
- **Important symbols/config:** `fixVolumePathPrefix` (longpath), `CanonicalTarNameForPath` slash conversion, `chmodTarEntry` executable-bit normalization, stubbed special-device and ownership handling.
- **Dependencies:** `longpath`, `idtools`.
- **Integration role:** Enables tar operations under Windows constraints.
- **Risks:** No device/owner fidelity; mode coercion (`+x`, mask to 0755) can diverge from Unix expectations.
- **Study notes:** Windows logic intentionally trades fidelity for compatibility.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/archive_zstd.go`
- **Purpose:** zstd codec adapters.
- **Important symbols/config:** `wrapperZstdDecoder`, `zstdReader`, `zstdWriter`.
- **Dependencies:** `github.com/klauspost/compress/zstd`.
- **Integration role:** Plugged into `DecompressStream`/`CompressStream`.
- **Risks:** Decoder wrapper lifecycle must close decoder; behavior depends on upstream zstd lib.
- **Study notes:** Small glue layer; performance/compat mostly delegated to library.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/changes.go`
- **Purpose:** Generic change detection model and change export to tar diff format.
- **Important symbols/config:** `ChangeType`, `Change`, `Changes`, `ChangesDirs`, `ChangesSize`, `ExportChanges`, `FileInfo` tree and recursive `addChanges`.
- **Dependencies:** `system.StatT`, `idtools`, `fileutils`, `pools`, `logrus`.
- **Integration role:** Supplies layer-diff computation and serialization (including whiteout generation).
- **Risks:** Time precision heuristics (`sameFsTime`) can blur rapid changes; race with concurrent fs mutation; recursive change propagation can be expensive on deep trees.
- **Study notes:** Distinguish AUFS path-based deletion logic vs overlay logic provided in Linux-specific file.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/changes_linux.go`
- **Purpose:** Linux-optimized change collection and overlay-specific deletion detection.
- **Important symbols/config:** inode-aware `walker`, `readdirnames`/`parseDirent` via `ReadDirent`, `OverlayChanges`, `overlayDeletedFile`, `overlayLowerContainsWhiteout`.
- **Dependencies:** `unix`, `unsafe`, `system`, `idtools`.
- **Integration role:** High-performance diff scanning for large layer trees and correct overlay whiteout semantics.
- **Risks:** Unsafe dirent parsing and syscall coupling; subtle logic around opaque dirs/parent whiteouts; fs errors (`ENOTDIR`, races) are nuanced.
- **Study notes:** Key optimization: prune unchanged subtrees when inode+device match across trees.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/changes_other.go`
- **Purpose:** Non-Linux generic file-info collection for change comparison.
- **Important symbols/config:** concurrent `collectFileInfoForChanges`, `collectFileInfo` using `WalkDir`, mount-point skip.
- **Dependencies:** `system`, `idtools`.
- **Integration role:** Portable but less optimized alternative to Linux walker.
- **Risks:** Full-tree walk cost; channel/goroutine error coordination is simple but coarse; reduced xattr scope vs Linux path.
- **Study notes:** Includes Windows path workaround for historical `filepath.Join` behavior.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/changes_unix.go`
- **Purpose:** Unix stat comparison and hardlink helpers.
- **Important symbols/config:** `statDifferent` (mode/owner/rdev/flags/mtime/size), ID-map-aware owner normalization, `hasHardlinks`, inode getter.
- **Dependencies:** `system`, `idtools`, `syscall`, `unix`.
- **Integration role:** Determines modification semantics in `FileInfo` tree diff.
- **Risks:** Intentional omission of inode/ctime can miss adversarial “restore mtime” edits.
- **Study notes:** UID/GID comparison is map-aware, which is essential in rootless/mapped environments.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/changes_windows.go`
- **Purpose:** Windows-specific stat comparison and no-hardlink behavior.
- **Important symbols/config:** `statDifferent` compares mtime/mode/size; inode/hardlink helpers return neutral values.
- **Integration role:** Platform adaptation for change detection.
- **Risks:** Lower metadata fidelity compared to Unix.
- **Study notes:** Simpler model reflects Windows filesystem differences.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/copy.go`
- **Purpose:** High-level copy semantics (file/dir, symlink resolution, rebasing archive entries, destination prep).
- **Important symbols/config:** `CopyInfo`, `CopyInfoSourcePath`, `CopyInfoDestinationPath`, `PrepareArchiveCopy`, `CopyResource`, `CopyTo`, `ResolveHostSourcePath`, `RebaseArchiveEntries`.
- **Dependencies:** `TarWithOptions`/`Untar`, `fileutils`, stdlib path/symlink APIs.
- **Integration role:** Emulates `cp`-style behavior on top of archive streaming; used for host/container copy-like operations.
- **Risks:** Complex path semantics around trailing `/.` and separators; symlink loop cap fixed at 10; malformed/empty destination string edge cases can panic in unrelated callers.
- **Study notes:** `PrepareArchiveCopy` switch matrix is the policy core for source/destination type interactions.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/copy_unix.go`
- **Purpose:** Unix path normalization for copy APIs.
- **Important symbols/config:** `normalizePath` uses `filepath.ToSlash`.
- **Integration role:** Keeps copy-path logic in slash-normalized form on Unix.
- **Risks:** Must align with other functions expecting platform separators.
- **Study notes:** Tiny but central for consistent comparisons.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/copy_windows.go`
- **Purpose:** Windows path normalization for copy APIs.
- **Important symbols/config:** `normalizePath` uses `filepath.FromSlash`.
- **Integration role:** Mirrors Unix counterpart with Windows semantics.
- **Risks:** Mixed slash inputs rely on normalization correctness.
- **Study notes:** Supports shared logic in `copy.go`.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/diff.go`
- **Purpose:** Apply layer diffs (`ApplyLayer`, `UnpackLayer`) including whiteout handling and metadata restore.
- **Important symbols/config:** `UnpackLayer`, `ApplyLayer`, `ApplyUncompressedLayer`, immutable reset hooks, AUFS hardlink tempdir logic.
- **Dependencies:** `tar`, `fileutils`, `idtools`, `system`, `pools`, `logrus`.
- **Integration role:** Core layer-application path in storage driver workflows.
- **Risks:** Whiteout handling is correctness-critical; immutable-flag resets and removals are destructive if path-safety fails; Windows colon-name skips can hide content.
- **Study notes:** Distinct from generic `Unpack`: this one applies diff semantics (deletes/opaque dirs), not simple extraction.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/fflags_bsd.go`
- **Purpose:** FreeBSD file-flag roundtrip between filesystem and tar PAX metadata.
- **Important symbols/config:** `SCHILY.fflags` key, parse/format maps, `ReadFileFlagsToTarHeader`, `WriteFileFlagsFromTarHeader`, `resetImmutable`.
- **Dependencies:** `system` flag constants and `Lchflags`.
- **Integration role:** Preserves BSD-specific immutable/append/etc flags across archive operations.
- **Risks:** Unknown flag tokens fail parsing; wrong flag application can block later writes/removals.
- **Study notes:** Important for accurate restores on FreeBSD; no effect elsewhere.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/fflags_unsupported.go`
- **Purpose:** Non-FreeBSD no-op fflags implementation.
- **Important symbols/config:** Stubbed read/write/reset functions.
- **Integration role:** Keeps call sites platform-agnostic.
- **Risks:** Flag metadata silently ignored off FreeBSD.
- **Study notes:** Expected portability compromise.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/filter.go`
- **Purpose:** Optional external-process compression/decompression filter execution.
- **Important symbols/config:** cached `getFilterPath`, `tryProcFilter`, `errorRecordingReader`.
- **Dependencies:** `os/exec`, `io.Pipe`, `sync.Map`.
- **Integration role:** Fast-path use of system tools (`pigz`, `zstd`) when available.
- **Risks:** External binary behavior/version differences; stderr wrapping can surface tool-specific errors; async goroutine lifecycle must be respected.
- **Study notes:** Fallbacks in `archive.go` ensure in-process codecs still work.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/time_linux.go`
- **Purpose:** Linux `Timespec` conversion with `UTIME_OMIT` support for zero times.
- **Important symbols/config:** `timeToTimespec` sets special nsec value for omit.
- **Integration role:** Used for symlink timestamp updates (`LUtimesNano`) in extraction.
- **Risks:** Linux-specific magic constants; portability handled elsewhere.
- **Study notes:** Helps avoid unintentionally overwriting unset times.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/time_unsupported.go`
- **Purpose:** Non-Linux `Timespec` conversion fallback.
- **Important symbols/config:** zero time maps to epoch nsec 0.
- **Integration role:** Cross-platform compile support.
- **Risks:** Semantics differ from Linux `UTIME_OMIT`.
- **Study notes:** Accepts reduced fidelity/behavior where omit isn’t available.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/whiteouts.go`
- **Purpose:** Whiteout constant definitions and semantics doc.
- **Important symbols/config:** `WhiteoutPrefix`, `WhiteoutMetaPrefix`, `WhiteoutLinkDir`, `WhiteoutOpaqueDir`.
- **Integration role:** Shared constants used by tar export/import, diff/apply, and converter logic.
- **Risks:** Any mismatch with overlay/AUFS conventions breaks deletion semantics.
- **Study notes:** This file is the vocabulary for all layer-deletion handling.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/archive/wrap.go`
- **Purpose:** Utility to generate tiny in-memory tar archives from string pairs.
- **Important symbols/config:** `Generate`, `parseStringPairs`.
- **Dependencies:** `archive/tar`, `bytes`.
- **Integration role:** Convenience helper (likely tests/small tooling), not core storage path.
- **Risks:** Fully buffered in memory; no metadata controls beyond name/size.
- **Study notes:** Useful for quick fixtures; not suitable for large payloads.

