# Research: sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/mkfs_darwin.go

Source group: `group-028853-03c1c6b45ec9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/.golangci.yml`
- Purpose: Lint/format policy for `go-erofs`.
- Important config: `timeout: 5m`; enabled linters `misspell`, `gocritic`, `revive`, `unconvert`, `unparam`; `revive` exported-doc rule disabled; formatter `goimports` with local prefix `github.com/erofs/go-erofs`.
- Dependencies: `golangci-lint`, `goimports`.
- Integration role: Keeps vendored library style and static checks consistent with upstream.
- Risks: Relaxing `revive` exported rule may allow less-documented public API growth.
- Study notes: Good signal for upstream coding standards and expected CI gates.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/LICENSE`
- Purpose: Apache-2.0 license grant and redistribution conditions.
- Important points: Copyright/patent grants, NOTICE handling, modification notice requirements, warranty disclaimer.
- Dependencies: Legal/compliance workflows.
- Integration role: Defines legal terms for containerd vendoring/redistribution.
- Risks: Downstream redistribution must preserve required notices and license text.
- Study notes: Standard Apache-2.0; no project-specific license deviations visible.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/README.md`
- Purpose: Public capability summary and usage examples.
- Important symbols/features: `Open`, `Create`, `Writer.CopyFrom`, `Merge()`, `MetadataOnly()`, `fs.FS`-based read/write; compression read marked unsupported.
- Dependencies: Go `io/fs`; EROFS on-disk format.
- Integration role: Documents container-layer-oriented workflows (merge + metadata-only indexing).
- Risks: Users may assume full EROFS coverage; compressed inode support is explicitly missing.
- Study notes: Examples map directly to main API paths in `erofs.go` and `mkfs.go`.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/block.go`
- Purpose: Small block helper abstraction and block-count calculation.
- Important symbols: `block{buf,offset,end}`, `(*block).bytes()`, `calculateBlocks(blockBits,size)`.
- Dependencies: Used by read path in `erofs.go`.
- Integration role: Central utility for bounded block slicing and inode/file block iteration.
- Risks: Sentinel `offset == -1` semantics require callers to maintain invariants carefully.
- Study notes: Minimal but performance-critical helper around pooled buffers.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/erofs.go`
- Purpose: Core EROFS reader implementation exposing `fs.FS` plus `ReadFile/ReadDir/Stat/Lstat/ReadLink`.
- Important symbols/configuration: `Open`, `WithExtraDevices`, `ErrInvalid*`, `image` struct, `resolve` symlink/path walker, `loadBlock` for `FlatPlain/FlatInline/ChunkBased`, xattr long-prefix loading, directory binary-search lookup, `maxReadFileSize=128MiB`, `maxSymlinks=255`.
- Dependencies: `internal/disk` structs/constants, Go `io/fs`, `binary`, `sync.Pool`; xattr logic in `xattr.go`.
- Integration role: Runtime read side for container images and metadata extraction; supports multi-device chunk mappings and chunk index parsing.
- Risks: Compression layouts intentionally unsupported (`ErrNotImplemented`); many corruption/error checks are strict and can reject malformed images; buffer-pool lifecycle correctness is critical.
- Study notes: Key flow is `Open -> resolve -> file.readInfo/loadBlock`; fast path `openDirect` optimizes contiguous reads; device-table and chunk-device mapping are central for metadata-only layer use cases.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/format.go`
- Purpose: Format/encoding helpers for xattrs, inode format bits, and mode/filetype conversions.
- Important symbols: `xattrPrefixes`, `xattrSplit`, `xattrEntrySize`, `calcXattrSize`, `xattrCount`, `inodeFormat`, `goModeToUnixMode`, `modeToFileType`.
- Dependencies: `internal/disk` mode/xattr constants.
- Integration role: Shared writer-side canonical encoding and deterministic xattr serialization.
- Risks: Prefix-table mismatch with kernel expectations would break xattr names; mode conversion must stay aligned with disk constants.
- Study notes: Deterministic sort (`sortedXattrKeys`) supports reproducible images.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/layout.go`
- Purpose: Plans inode IDs/layout and trailing data sizing before serialization.
- Important symbols: `planLayout`, `calcTrailingSize`, `direntNames`, `direntDataSize`.
- Dependencies: `erofsWriter` and `internal/disk` layout constants.
- Integration role: Produces deterministic DFS-ordered inode placement and inline-vs-plain/chunked decisions used by `writer.go`.
- Risks: Inline boundary math must remain exact; fallback from inline to plain avoids block-crossing corruption.
- Study notes: NID is byte-offset/32; compact-vs-extended inode choice impacts space and reproducibility.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/mkfs.go`
- Purpose: Main write/build API (`Writer`, `File`) and high-level filesystem construction logic.
- Important symbols/configuration: `Create`, `CopyFrom`, `MetadataOnly`, `Merge`, `WithBuildTime`, `WithDataFile`, whiteout handling (`.wh.*`, `.wh..wh..opq`), spool-vs-datafile modes, path normalization, tree mutation, chunk remapping across devices.
- Dependencies: `internal/builder` chunk metadata, `internal/disk`, platform `entryFromSys` variants, `mkfs_image.go` fast path.
- Integration role: Converts generic `fs.FS` (or EROFS source) into EROFS image with optional overlay-merge and external-device chunk indexing.
- Risks: Duplicate-path overwrite semantics in merges can hide earlier entries; block-size conflicts across sources error out; metadata-only correctness depends on chunk/device metadata fidelity.
- Study notes: `Close()` resolves block size, finalizes device table, builds `erofsEntry` tree, calls layout + writer serializer.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/mkfs_darwin.go`
- Purpose: Darwin-specific metadata extraction from `fs.FileInfo.Sys()`.
- Important symbols: `entryFromSys` mapping `syscall.Stat_t` to `builder.Entry`.
- Dependencies: `syscall.Stat_t`, `internal/builder`.
- Integration role: Preserves UID/GID/mtime/nlink/rdev when packing from macOS hosts.
- Risks: Platform struct field changes would affect mapping correctness.
- Study notes: Fallback returns `nil` to let caller use defaults.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/mkfs_image.go`
- Purpose: Optimized `CopyFrom` path when source is an in-memory/opened EROFS `*image`.
- Important symbols: `copyFromImage`, `newMetaReader`, BFS queue (`imgQEntry`), `parseDirBlock`, `parseChunks`, `parseXattrsFromBuf`, `xattrName`.
- Dependencies: `image` reader internals, `internal/disk`, `internal/builder`.
- Integration role: Avoids expensive `fs.WalkDir`+per-inode reads by bulk metadata parsing; critical for fast metadata-only layer transformations.
- Risks: Buffer-bound checks must remain strict to avoid malformed-image panics/data leaks; assumes compatible on-disk layout features.
- Study notes: Also applies whiteout merge logic and DeviceID remapping in this fast path.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/mkfs_other.go`
- Purpose: Non-Linux/non-Darwin fallback for metadata extraction.
- Important symbols: `entryFromSys` only accepts prebuilt `*builder.Entry`.
- Dependencies: `internal/builder`.
- Integration role: Keeps portability while avoiding OS-specific stat parsing.
- Risks: On unsupported OSes, UID/GID/time metadata may be absent unless caller injects `builder.Entry`.
- Study notes: Intentional minimal behavior.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/mkfs_unix.go`
- Purpose: Linux-specific metadata extraction from `syscall.Stat_t`.
- Important symbols: `entryFromSys` mapping `Uid/Gid/Mtim/Nlink/Rdev`.
- Dependencies: `syscall`, `internal/builder`.
- Integration role: Preserves Unix metadata during pack on Linux (containerd’s common host path).
- Risks: Assumes Linux `Stat_t` fields (`Mtim`) availability.
- Study notes: Preferred metadata source when not already given as `*builder.Entry`.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/writer.go`
- Purpose: Low-level serializer that writes block0/superblock, data blocks, metadata in EROFS-compliant layout.
- Important symbols/configuration: `erofsWriter`, `assignDataBlocks`, `writeSeekable` (data-first layout), `writeBlock0`, `writeMetadataInodes`, `writeInode`, `writeXattrs`, `writeChunkIndexes`, `writeDirents`, `maxBlockSize`.
- Dependencies: `internal/disk`, layout results from `layout.go`, input tree from `mkfs.go`.
- Integration role: Final emit stage that enforces deterministic encoding and on-disk structure.
- Risks: Offset/accounting mistakes would corrupt images; device block counts are 32-bit bounded in superblock slots; chunk index packing must match chunk bits exactly.
- Study notes: Uses shared buffers and `onlyWriter` wrapper to control `io.CopyBuffer` behavior/perf.

## `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/xattr.go`
- Purpose: Runtime xattr decoding from inode-local and shared xattr areas.
- Important symbols: `xattrIndex.String()`, `loadXattrs`, long-prefix handling via `getLongPrefix`.
- Dependencies: `internal/disk`, `image.loadAt`, `file` inode cache.
- Integration role: Populates `Stat.Xattrs` exposed via `fs.FileInfo.Sys()` and accessor methods.
- Risks: Complex cross-block parsing/reload logic is easy to regress; shared xattr blocks currently not cached (performance note in TODO).
- Study notes: Handles both standard and long-prefix name indexes; validates bounds extensively for corruption resistance.

