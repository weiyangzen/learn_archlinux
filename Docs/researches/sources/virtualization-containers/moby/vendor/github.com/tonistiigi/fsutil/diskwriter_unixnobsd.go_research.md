# Research: sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/diskwriter_unixnobsd.go

Source group: `group-034037-11a4a63cc49b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/.gitignore`
- Purpose: Ignores local build/tool artifacts in this vendored module.
- Important config: `bin/` and `vendor/` are excluded.
- Dependencies: None (Git behavior only).
- Integration role: Keeps local module dev noise out of commits.
- Risks/study notes: Ignoring `vendor/` here supports local Go module workflows, but in vendored copies this can hide accidental local edits if not careful.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/.golangci.yml`
- Purpose: Defines lint policy for fsutil.
- Important config: Enables `gofmt`, `govet`, `goimports`, `ineffassign`, `misspell`, `unused`, `staticcheck`, `typecheck`; `disable-all: true`; timeout `30m`; excludes `.*\.pb\.go$`; denies deprecated `io/ioutil` via `depguard`.
- Dependencies: `golangci-lint`, `depguard`.
- Integration role: Enforces style/safety for CI and local lint targets.
- Risks/study notes: Strict linter set can fail on tool-version differences; depguard rule indicates modern Go baseline.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/Dockerfile`
- Purpose: Multi-stage build/test image for cross-platform Go builds with `xx`.
- Important symbols/config: `GO_VERSION`, `XX_VERSION`; stages `build`, `test`, `test-noroot`, coverage export stages.
- Dependencies: `tonistiigi/xx`, `golang:*-alpine`, BuildKit mount cache features.
- Integration role: Used by bake targets/CI for compile and test (including non-root behavior).
- Risks/study notes: `xx-go test`/build behavior depends on cross toolchain image versions; non-root path/cache handling is explicitly validated.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/LICENSE`
- Purpose: MIT license text for upstream fsutil.
- Important config: Permissive reuse, attribution required, no warranty.
- Dependencies: Legal metadata only.
- Integration role: Governs redistribution in vendored Moby tree.
- Risks/study notes: Standard MIT; downstream must preserve copyright notice.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/buffer.go`
- Purpose: Simple chunked in-memory buffer optimized for append/write-out.
- Important symbols: `chunkSize=32KiB`, `buffer.alloc`, `buffer.WriteTo`.
- Dependencies: `io.Writer`.
- Integration role: Used in metadata transfer path (`receive.go`) to stage framed stat payloads.
- Risks/study notes: `WriteTo` does not handle short writes (`m < len(c)` with nil error), assuming normal writer semantics.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/chtimes_linux.go`
- Purpose: Linux-specific timestamp update preserving symlink behavior.
- Important symbols: `chtimes(path, un)`, `unix.UtimesNanoAt(..., AT_SYMLINK_NOFOLLOW)`.
- Dependencies: `golang.org/x/sys/unix`, `pkg/errors`.
- Integration role: Metadata rewrite path in disk writer.
- Risks/study notes: Correctly avoids following symlinks; failure wraps syscall error context.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/chtimes_nolinux.go`
- Purpose: Non-Linux timestamp fallback.
- Important symbols: `os.Lstat`, symlink early-return, `os.Chtimes`.
- Dependencies: `os`, `time`, `pkg/errors`.
- Integration role: Cross-platform metadata compatibility where `UtimesNanoAt` is unavailable.
- Risks/study notes: Symlink times are skipped entirely on non-Linux.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/codecov.yml`
- Purpose: Coverage reporting policy.
- Important config: `project.target:auto`, `threshold:1%`, `patch:off`, disable PR comments/annotations.
- Dependencies: Codecov service.
- Integration role: CI quality signal tuning.
- Risks/study notes: Patch coverage disabled may miss small regressions in changed lines.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/diff.go`
- Purpose: Diff API surface and walker helpers.
- Important symbols: `walkerFn`, `Changes(...)`, `HandleChangeFn`, `ContentHasher`, `getWalkerFn`, `emptyWalker`.
- Dependencies: `Walk` and `types.Stat`.
- Integration role: Bridges FS walk output into diff engine.
- Risks/study notes: `Changes` is currently stubbed (`return nil`), so callers must use other diff paths (e.g., `doubleWalkDiff` via receiver flow).

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/diff_containerd.go`
- Purpose: Core directory diff algorithm (copied from containerd/fs).
- Important symbols: `ChangeKind`, `ChangeFunc`, `doubleWalkDiff`, `pathChange`, `sameFile`, `compareStat`, `compareFileContent`.
- Dependencies: `errgroup`, `types.Stat`, filesystem reads for content compare.
- Integration role: Computes add/modify/delete stream consumed by `DiskWriter`.
- Risks/study notes: `compareFileContent` opens `p1/p2` directly from OS paths (assumes path values map to local filesystem roots); code duplication note indicates potential drift from upstream containerd fixes.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/diskwriter.go`
- Purpose: Applies change stream to destination filesystem with metadata and async/sync content modes.
- Important symbols: `DiskWriter`, `DiskWriterOpt`, `HandleChange`, `Wait`, `processChange`, `hashedWriter`, `lazyFileWriter`, temp `nextSuffix`.
- Dependencies: `errgroup`, `types.Stat`, OS file ops, digest hashing.
- Integration role: Execution engine for receiving diffs/transfers (`receive.go`).
- Risks/study notes: `dirModTimes` map is mutated during `HandleChange` and read in `Wait` without explicit locking (assumes call sequencing); async path spawns unbounded goroutines (`todo` present).

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/diskwriter_freebsd.go`
- Purpose: FreeBSD-specific special file creation.
- Important symbols: `createSpecialFile`, `mkdev` returning `uint64`.
- Dependencies: `x/sys/unix`, `types.Stat`.
- Integration role: Supports block/char/fifo restoration on FreeBSD.
- Risks/study notes: Platform split exists because device number types differ by OS.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/diskwriter_unix.go`
- Purpose: Non-Windows metadata rewrite and device file handling.
- Important symbols: `rewriteMetadata`, `handleTarTypeBlockCharFifo`, `renameFile`.
- Dependencies: `continuity/sysx` (xattrs), `os/shell syscalls`, `types.Stat`.
- Integration role: Shared Unix backend for disk apply logic.
- Risks/study notes: `Setxattr` errors are ignored (no return check), so xattr failures can be silent.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/diskwriter_unixnobsd.go`
- Purpose: Unix (except FreeBSD) special file creation implementation.
- Important symbols: `createSpecialFile` using `unix.Mknod`, `mkdev` returns `int`.
- Dependencies: `x/sys/unix`.
- Integration role: OS-specific backing for `handleTarTypeBlockCharFifo`.
- Risks/study notes: Distinct `mkdev` signature shows per-platform syscall ABI nuance.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/diskwriter_windows.go`
- Purpose: Windows-specific metadata/rename behavior, especially reparse points.
- Important symbols: `rewriteMetadata` (mtime only), `renameFile`, `getReparsePoint`, `handleTarTypeBlockCharFifo` unsupported.
- Dependencies: `go-winio`, Windows syscalls.
- Integration role: Safe replacement semantics when destination is symlink/mount-point-like.
- Risks/study notes: Device/fifo restoration unsupported on Windows; mount-point protection can block rename by design.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/docker-bake.hcl`
- Purpose: Buildx Bake orchestration for build/test/lint/validation/cross targets.
- Important config: `_platforms` matrix, `test-root`/`test-noroot` coverage outputs, lint and generated-file validation targets.
- Dependencies: Docker Buildx Bake, Dockerfiles under `hack/dockerfiles`.
- Integration role: CI/local task entrypoint covering multi-arch and policy checks.
- Risks/study notes: Broad platform matrix increases CI cost/time; Go-version variability called out for `go mod` validation.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/filter.go`
- Purpose: Filtered FS wrapper with include/exclude patterns, symlink-follow expansion, and map-based mutation/pruning.
- Important symbols: `FilterOpt`, `MapFunc/MapResult`, `NewFilterFS`, `filterFS.Walk`, `Walk`, `WalkDir`.
- Dependencies: `moby/patternmatcher`, `types.Stat`, `FollowLinks`.
- Integration role: Central selection layer used before walking/sending/applying trees.
- Risks/study notes: Complex parent-dir replay logic can be subtle; optimization flags (`onlyPrefix*`) change traversal pruning behavior and should be validated with tricky glob/exclusion combinations.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/followlinks.go`
- Purpose: Resolves include paths through symlinks (and wildcard segments) into concrete path set.
- Important symbols: `FollowLinks`, `symlinkResolver.append/readSymlink`, `statFile`, `readDir`, `dedupePaths`.
- Dependencies: FS abstraction walk semantics, `types.Stat.Linkname`.
- Integration role: Preprocesses `FilterOpt.FollowPaths` for deterministic include expansion.
- Risks/study notes: Windows absolute-path normalization is special-cased; wildcard handling depends on `readDir` behavior and may be expensive on wide directories.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/followlinks_unix.go`
- Purpose: Unix not-found predicate.
- Important symbols: `isNotFound(err)` checks `os.ErrNotExist`.
- Dependencies: `pkg/errors`.
- Integration role: Shared error normalization for symlink resolution.
- Risks/study notes: Minimal and straightforward.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/followlinks_windows.go`
- Purpose: Windows-specific not-found predicate.
- Important symbols: Treats `windows.ERROR_INVALID_NAME` as not-found in addition to `os.ErrNotExist`.
- Dependencies: `x/sys/windows`.
- Integration role: Prevents hard failure on invalid path-name forms during resolution.
- Risks/study notes: Behavior broadens “not found” class; useful for cross-platform path inputs.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/fs.go`
- Purpose: Core FS abstraction and implementations (`NewFS`, host-backed `fs`, composed `SubDirFS`), plus stat/direntry adapters.
- Important symbols: `FS` interface, `fs.Walk/Open`, `SubDirFS`, `StatInfo`, `DirEntryInfo.Info`.
- Dependencies: `mkstat`, `types.Stat`, `filepath.WalkDir`.
- Integration role: Foundation layer consumed by send/filter/tar/followlinks subsystems.
- Risks/study notes: `NewFS` resolves symlinks on root at creation; `SubDirFS` rewrites link targets/paths and must preserve semantics across nested trees.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/hardlinks.go`
- Purpose: Hardlink validation and normalization utilities.
- Important symbols: `Hardlinks.HandleChange`, `WithHardlinkReset`, `hardlinkFilter.Walk`.
- Dependencies: `types.Stat.Linkname`, FS walk contracts.
- Integration role: Ensures transfer stream hardlinks refer to known emitted sources; sender wraps FS with reset logic.
- Risks/study notes: Filtered trees can drop original hardlink source; reset wrapper converts first seen link into regular source to keep stream valid.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/readme.md`
- Purpose: High-level project description and benchmark snapshot.
- Important content: “Incremental file directory sync tools in golang”; comparative benchmark table across methods.
- Dependencies: Informational only.
- Integration role: Documents performance intent and project scope.
- Risks/study notes: Benchmark numbers are environment-dependent and likely historical.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/receive.go`
- Purpose: Receiver side of fsutil wire protocol; applies streamed tree into local destination.
- Important symbols: `ReceiveOpt`, `Receive`, `receiver.run`, `dynamicWalker`, metadata-only transfer via `.fsutil-metadata`, `DiffType`.
- Dependencies: `DiskWriter`, `doubleWalkDiff`, packet types, validators (`Validator`, `Hardlinks`).
- Integration role: Main ingest pipeline: read STAT/DATA/FIN, request required file data, apply filesystem changes concurrently.
- Risks/study notes: Concurrency-heavy maps guarded by mutexes; metadata buffering can grow in-memory; metadata-only mode replays parent dirs and writes framed proto sidecar file.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/send.go`
- Purpose: Sender side of protocol; walks FS, sends metadata, serves content on demand.
- Important symbols: `Send`, `sender.run`, `walk`, `queue`, `sendFile`, `fileCanRequestData`, `syncStream`.
- Dependencies: `WithHardlinkReset`, packet protocol, `errgroup`, buffer pool.
- Integration role: Produces ordered STAT stream then parallel DATA replies to REQ packets.
- Risks/study notes: `sendpipeline` has fixed worker count (4); protocol correctness depends on sender/receiver both using same `fileCanRequestData` rule.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/stat.go`
- Purpose: Builds portable `types.Stat` from native `os.FileInfo`.
- Important symbols: `mkstat`, `Stat`; mode normalization for Windows executable bits; clears socket bit.
- Dependencies: `setUnixOpt`, `loadXattr`.
- Integration role: Canonical metadata representation used across walk/send/tar/diff.
- Risks/study notes: Hardlink mapping relies on caller-provided inode map; Windows permission normalization is lossy by design.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/stat_unix.go`
- Purpose: Unix-specific metadata enrichment (uid/gid, device majors/minors, xattrs, hardlink source tracking).
- Important symbols: `loadXattr`, `setUnixOpt`, `major/minor`, `skipXattr`.
- Dependencies: `continuity/sysx`, `syscall.Stat_t`.
- Integration role: Supplies rich Unix metadata for transfer/replay/tar.
- Risks/study notes: Apple xattrs are skipped intentionally; xattr read failures per key are ignored unless list call fails.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/stat_windows.go`
- Purpose: Windows no-op stubs for Unix-specific stat hooks.
- Important symbols: `loadXattr` no-op, `setUnixOpt` no-op.
- Dependencies: `types.Stat`.
- Integration role: Keeps cross-platform build by providing platform-specific implementations.
- Risks/study notes: Windows metadata fidelity is intentionally reduced (no xattrs/uid/gid/dev).

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/tarwriter.go`
- Purpose: Serializes `FS` contents to tar stream with fsutil stat metadata.
- Important symbols: `WriteTar`, tar header synthesis, xattrs via `SCHILY.xattr.*`, hardlink/symlink handling.
- Dependencies: `archive/tar`, FS abstraction, `types.Stat`.
- Integration role: Alternate export path from the same FS/stat model.
- Risks/study notes: Relies on `entry.Info().Sys()` being `*types.Stat`; non-conforming FS implementations will fail with `EBADMSG`.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/validator.go`
- Purpose: Validates ordered, safe path stream semantics.
- Important symbols: `Validator.HandleChange`, `ComparePath`.
- Dependencies: `filepath`, `sort`, syscall/path errors.
- Integration role: Receiver-side guardrail against malformed or malicious change ordering/path traversal.
- Risks/study notes: Enforces clean relative paths and lexicographic parent ordering; helps prevent `../` escapes and inconsistent stream sequencing.

