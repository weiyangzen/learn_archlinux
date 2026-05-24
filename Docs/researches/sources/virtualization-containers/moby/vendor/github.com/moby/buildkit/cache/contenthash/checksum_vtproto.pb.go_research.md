# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/contenthash/checksum_vtproto.pb.go

Source group: `group-033535-dc5ad7a4b2f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/contenthash/checksum.go`

- **Purpose**: Core content-hash engine for BuildKit cache keys. Maintains a per-reference path tree of `CacheRecord`s and computes deterministic digests for files/dirs, with support for symlinks, wildcards, include/exclude filters, and incremental updates.
- **Important symbols/config**:
  - `ChecksumOpts` controls behavior: `FollowLinks`, `Wildcard`, `IncludePatterns`, `ExcludePatterns`, `RequiredPaths`.
  - `cacheManager` is a process-wide singleton (`defaultManager`) with LRU (`20` contexts) and per-ref locking.
  - `cacheContext` holds mutable state: immutable-radix `tree`, pending `txn`, `dirtyMap`, hardlink `linkMap`.
  - Metadata key `buildkit.contenthash.v0` persists serialized tree (`CacheRecords`) on `cache.RefMetadata`.
  - Path-key encoding uses NUL separators (`convertPathToKey`) and dual dir records: `"/dir"` for recursive dir digest, `"/dir/"` (NUL-suffixed key) for dir header.
- **Dependencies**:
  - BuildKit internals: `cache`, `snapshot`, `session`, `cachedigest`, `pools`.
  - Data structures: `go-immutable-radix`, `golang-lru`.
  - Pattern/filtering: `moby/patternmatcher`.
  - Filesystem change model: `fsutil`, `fstypes.Stat`.
- **Integration role**:
  - Called by higher-level BuildKit operations to hash source paths for cache resolution.
  - Works with `HandleChange` to avoid full rescans when fsutil emits deltas.
  - Mount abstraction (`mount`) lazily mounts snapshots only when hashing/scanning requires IO.
- **Key behavior details**:
  - Fast path: `lazyChecksum` returns cached digest when present.
  - Missing/uncertain state triggers `scanPath` + `checksum` recursion.
  - Symlink resolution split between cache-tree resolver (`getFollowLinks*`) and filesystem resolver (`rootPath`).
  - Directory digest is a hash of sorted subtree key fragments + child digests (`cachedigest.TypeFileList`).
- **Risks / edge cases**:
  - Background persistence (`go cc.save()`) is async; abrupt process exit can lose recent in-memory updates.
  - Large trees + wildcard/pattern scans can be expensive due to full-prefix iteration.
  - Correctness depends on consistent `fstypes.Stat` and `Hashed`-aware `os.FileInfo` in `HandleChange`.
  - Symlink-heavy paths can hit `maxSymlinkLimit`; expected failure path is `errTooManyLinks`.
- **Study notes**:
  - Read together with `path.go` and `filehash*.go` to understand full digest semantics.
  - Track distinction between `DIR_HEADER` (metadata node) vs `DIR` (recursive content node); many subtle branches depend on it.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/contenthash/checksum.pb.go`

- **Purpose**: Standard `protoc-gen-go` output for checksum protobuf schema.
- **Important symbols/config**:
  - Enum `CacheRecordType`: `FILE`, `DIR`, `DIR_HEADER`, `SYMLINK`.
  - Messages: `CacheRecord`, `CacheRecordWithPath`, `CacheRecords`.
  - Descriptor plumbing (`File_github_com_moby_buildkit_cache_contenthash_checksum_proto`) for reflection.
- **Dependencies**: `google.golang.org/protobuf` runtime (`protoreflect`, `protoimpl`), `unsafe` for descriptor byte slice construction.
- **Integration role**:
  - Supplies type definitions used by `checksum.go` tree persistence and digest record storage.
  - Paired with vtproto file for faster marshal/unmarshal paths.
- **Risks / notes**:
  - Generated file: should not be hand-edited.
  - Runtime version guards (`EnforceVersion`) can fail build if protobuf runtime/toolchain diverges too far.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/contenthash/checksum.proto`

- **Purpose**: Source schema for serialized content-hash cache tree.
- **Important symbols/config**:
  - `CacheRecord` stores `digest`, `type`, `linkname`.
  - `CacheRecordWithPath` binds a tree key path to one record.
  - `CacheRecords.paths` is flat repeated list (tree rebuilt on load).
  - `option go_package = "github.com/moby/buildkit/cache/contenthash"`.
- **Dependencies**: Proto3 toolchain (`protoc`, go plugins, vtproto plugin in this repo workflow).
- **Integration role**:
  - Contract between persisted metadata bytes and in-memory radix tree state.
- **Risks / notes**:
  - Schema changes require coordinated regeneration and compatibility review for existing metadata blobs.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/contenthash/checksum_unix.go`

- **Purpose**: Non-Windows platform bindings for directory walk and privilege hooks.
- **Important symbols/config**:
  - Build tag `//go:build !windows`.
  - `walk` delegates to `filepath.Walk`.
  - `enableProcessPrivileges` / `disableProcessPrivileges` are no-ops.
- **Dependencies**: Go stdlib `path/filepath`.
- **Integration role**:
  - Selected at build time for Unix-like targets; keeps cross-platform API uniform with Windows variant.
- **Risks / notes**:
  - No privilege elevation on Unix; behavior relies on process/container filesystem permissions.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/contenthash/checksum_vtproto.pb.go`

- **Purpose**: `vtprotobuf`-generated fast-path serialization helpers for the checksum protobuf types.
- **Important symbols/config**:
  - Clone/equality methods: `CloneVT`, `EqualVT`.
  - Binary codec methods: `MarshalVT`, `MarshalToSizedBufferVT`, `SizeVT`, `UnmarshalVT`.
  - Unknown-field preservation retained.
- **Dependencies**: `github.com/planetscale/vtprotobuf/protohelpers`, protobuf runtime.
- **Integration role**:
  - Used in hot paths (`cc.load`, `cc.save`, `CloneVT` in hardlink handling) to reduce allocation/CPU versus reflection-heavy generic protobuf operations.
- **Risks / notes**:
  - Generated file; regeneration required when schema changes.
  - Manual edits will be lost and may break codec correctness.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/contenthash/checksum_windows.go`

- **Purpose**: Windows-specific walk and privilege management to access restricted filesystem entries while scanning.
- **Important symbols/config**:
  - Uses `winio.SeBackupPrivilege`.
  - Ref-counted privilege toggling (`privilegeRefCount`) guarded by `privilegeLock`.
  - `walk` executes `filepath.Walk` under `RunWithPrivileges`.
- **Dependencies**: `github.com/Microsoft/go-winio`, stdlib `sync`, `path/filepath`.
- **Integration role**:
  - Complements generic checksum logic by ensuring scans/checksums can traverse protected paths on Windows.
- **Risks / notes**:
  - Privilege enable/disable errors are ignored (`_ = ...`), so failures may surface later as access errors.
  - Global refcount implies process-wide side effects; correctness depends on balanced calls.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/contenthash/filehash.go`

- **Purpose**: Defines per-file digest construction used by checksum engine, combining tar-header metadata and file content.
- **Important symbols/config**:
  - `NewFileHash(path, fi)` builds hash seed from `fstypes.Stat` (+ symlink target).
  - `NewFromStat` normalizes mode bits, builds `tar.Header`, injects uid/gid/dev/xattrs, then returns `tarsumHash`.
  - `tarsumHash` wraps `cachedigest.Hash` and writes V1 tarsum headers on reset.
- **Dependencies**:
  - `archive/tar`, `cachedigest`, `fstypes.Stat`, `setUnixOpt` platform hooks.
  - `WriteV1TarsumHeaders` from `tarsum.go`.
- **Integration role**:
  - Used by `prepareDigest` in `checksum.go`; for regular files, header hash is extended with file bytes.
  - Encodes metadata-sensitive semantics for cache keys.
- **Risks / notes**:
  - Hash includes modtime and metadata, so metadata-only changes invalidate cache.
  - Symlink mode normalization (`| 0777`) is intentional; subtle if comparing with other hashers.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/contenthash/filehash_unix.go`

- **Purpose**: Unix metadata enrichment for file hash input.
- **Important symbols/config**:
  - Build tag `!windows`.
  - `setUnixOpt` populates `Uid/Gid`, device major/minor for block/char devices, and xattrs via `sysx`.
- **Dependencies**: `syscall.Stat_t`, `golang.org/x/sys/unix`, `containerd/continuity/sysx`.
- **Integration role**:
  - Called by `NewFileHash`; ensures Unix ownership/dev/xattr participate in digest.
- **Risks / notes**:
  - Xattr read failures for individual attrs are swallowed (only successful reads stored), which can create environment-dependent hash differences.
  - Assumes `fi.Sys().(*syscall.Stat_t)`; incompatible fileinfo implementations would panic if contract violated.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/contenthash/filehash_windows.go`

- **Purpose**: Windows stub for Unix metadata hook.
- **Important symbols/config**:
  - Build tag `windows`.
  - `setUnixOpt` is no-op and returns `nil`.
- **Dependencies**: minimal (`os`, `fstypes` for signature compatibility).
- **Integration role**:
  - Keeps cross-platform `NewFileHash` call path uniform while omitting Unix-only fields.
- **Risks / notes**:
  - Digest parity across OSes is not expected for metadata-sensitive cases.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/contenthash/path.go`

- **Purpose**: Secure-ish path resolution helper (`rootPath`) adapted from `filepath-securejoin`, with symlink callback support for cache population.
- **Important symbols/config**:
  - `maxSymlinkLimit = 255`, `errTooManyLinks`.
  - `rootPath(root, unsafePath, followTrailing, cb)` resolves path components within root, handling absolute symlink resets and optional trailing-link behavior.
  - Callback `onSymlinkFunc` reports each resolved symlink (`nextPath`, destination).
- **Dependencies**: stdlib `os`, `filepath`, `strings`; errors via `pkg/errors`.
- **Integration role**:
  - Used in `scanPath` to resolve and record symlinks before walking directories.
  - Aligns mount scanning behavior with secure join semantics.
- **Risks / notes**:
  - Non-existent path components are treated as non-symlink; this is pragmatic but can defer some errors.
  - Behavior differs subtly based on `followTrailing`, critical for link-vs-target checksum semantics.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/contenthash/tarsum.go`

- **Purpose**: Implements legacy Docker V1 tarsum header canonicalization used as metadata preimage for file hashing.
- **Important symbols/config**:
  - `WriteV1TarsumHeaders` writes ordered key/value header stream.
  - `v0TarHeaderSelect` and `v1TarHeaderSelect` choose and order fields.
  - V1 excludes `mtime` and appends sorted allowed xattrs (`SCHILY.xattr.*`, with filtering rules).
- **Dependencies**: stdlib `archive/tar`, `io`, `slices`, `strconv`, `strings`.
- **Integration role**:
  - Called by `tarsumHash.Reset()` in `filehash.go`; directly shapes digest determinism/compatibility with historical Docker behavior.
- **Risks / notes**:
  - Comment explicitly calls this legacy with no technical reason to keep, but compatibility likely blocks removal.
  - Any field-order/selection change is a cache-key breaking change across builders.

