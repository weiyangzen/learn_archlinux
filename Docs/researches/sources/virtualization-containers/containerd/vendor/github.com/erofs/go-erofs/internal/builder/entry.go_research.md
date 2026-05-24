# Research: sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/internal/builder/entry.go

Source group: `group-028854-bdeae8143c5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/internal/builder/entry.go`

### Purpose
Defines core metadata/data carrier types used by EROFS image-building code (`builder` package). It centralizes per-entry metadata (`Entry`) and chunk-to-device block mapping (`Chunk`) so mkfs sub-packages can share one representation.

### Important symbols and configuration
- `type Entry struct`
- `UID, GID uint32`: ownership metadata.
- `Mtime uint64`, `MtimeNs uint32`: timestamp split into seconds + nanoseconds.
- `Nlink uint32`: hard-link count.
- `Rdev uint32`: device number for special files.
- `Xattrs map[string]string`: extended attributes.
- `LinkTarget string`: symlink destination.
- `Data io.Reader`: full-image mode content stream.
- `Chunks []Chunk`: metadata-only mode block references.
- `Contiguous bool`: hint that blocks are contiguous and simple flat-plain layout is enough.
- `MetadataOnly bool`: forces chunk-based layout behavior even if no chunks are listed.
- `type Chunk struct`
- `PhysicalBlock uint64`: physical block start.
- `Count uint16`: number of contiguous blocks.
- `DeviceID uint16`: device selector (`0` primary, `1+` extra devices).

### Dependencies
- Standard library only: `io` (for `io.Reader` content abstraction).
- No direct external calls; acts as a shared schema layer.

### Integration role
- Sits at the boundary between filesystem-walk metadata collection and image layout/writer logic.
- Supports two data paths in one type:
- Streamed content path (`Data`) for full image construction.
- Pre-mapped block/chunk path (`Chunks`/`MetadataOnly`) for metadata-only or externally placed data scenarios.
- `Chunk.DeviceID` enables multi-device image layouts.

### Risks and edge cases
- Mode ambiguity: `Data`, `Chunks`, `MetadataOnly`, and `Contiguous` can be inconsistently combined if callers do not enforce invariants.
- `Xattrs map[string]string` cannot represent binary xattr values safely; string-only storage may be lossy for non-text attrs.
- Size limits: `Chunk.Count` and `DeviceID` are `uint16`, which constrains maximum contiguous span and device index per chunk record.
- `Data io.Reader` is single-pass by default; retries/re-reads require buffering or a re-creatable reader.
- Time split (`Mtime` + `MtimeNs`) requires careful normalization to avoid invalid nanosecond ranges.

### Study notes
- This file is intentionally minimal and declarative; behavior/invariants are enforced elsewhere.
- When tracing bugs, inspect constructors/populators of `Entry` to learn which field combinations are considered valid in each build mode.
- Focus follow-up on code paths deciding between `Data` and `Chunks` handling, and how `Contiguous` changes encoder selection.

