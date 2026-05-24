# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/internal/minimal/compression.go

Source group: `group-035757-d06ed87c9e13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/internal/minimal/compression.go`

### Purpose
Implements the minimal zstd:chunked metadata/manifest writer and related schema/types used to describe tar contents for partial-pull/container layer reuse workflows, without depending on heavier storage/graph-driver code.

### Important symbols and configuration
- `TOC`, `FileMetadata`: JSON schema for zstd:chunked table-of-contents; includes tar-like metadata plus chunk metadata (`ChunkSize`, `ChunkOffset`, `ChunkDigest`, `ChunkType`).
- Type constants:
  - Tar entry types: `TypeReg`, `TypeDir`, `TypeSymlink`, etc.
  - Chunk types: `ChunkTypeData` (`""`) and `ChunkTypeZeros`.
- Annotation keys:
  - `ManifestChecksumKey`, `ManifestInfoKey`, `TarSplitInfoKey`.
  - Deprecated: `TarSplitChecksumKey`.
- Format/version constants:
  - `ManifestTypeCRFS = 1`
  - `FooterSizeSupported = 64`
  - `ZstdChunkedFrameMagic` trailer marker.
- `WriteZstdChunkedManifest(...)`: core function that:
  1. Builds TOC JSON
  2. Compresses it with provided zstd writer factory
  3. Emits skippable zstd frame for manifest
  4. Emits skippable frame for tar-split data
  5. Emits footer frame containing fixed-width LE footer blob
  6. Updates `outMetadata` annotations with offsets/lengths/checksum.
- `NewFileMetadata(hdr *tar.Header)`: maps tar header into `FileMetadata`, including xattrs extracted from PAX records and base64-encoded.
- `ZstdWriterWithLevel`: adapter to create zstd writer by numeric level.

### Dependencies
- External:
  - `github.com/klauspost/compress/zstd` (compression)
  - `github.com/opencontainers/go-digest` (digesting manifest/tarsplit)
  - `github.com/vbatts/tar-split/archive/tar` (tar headers/types)
  - `github.com/json-iterator/go` (JSON marshal)
- Internal:
  - `go.podman.io/storage/pkg/archive` for `PaxSchilyXattr` prefix parsing.

### Integration role
This file is a low-level serialization/format boundary for zstd:chunked layers: it defines metadata shape and writes embedded manifest/tarsplit/footer frames plus OCI-style annotation values consumed by higher-level image tooling (notably callers outside full `containers/storage`).

### Risks and edge cases
- Offset/length correctness is critical; any miscalc breaks random access/validation.
- `FooterSizeSupported` fixed at 64: incompatible future footer expansion is intentionally rejected elsewhere.
- No guard here for `tarSplitData == nil`; caller must ensure non-nil.
- `GetType` errors on unknown tar typeflags, so uncommon tar entries fail fast.
- Xattrs are base64-encoded string values; consumers must decode consistently.
- Manifest checksum covers **compressed** manifest, not raw JSON.

### Study notes
- Skippable-frame layout is central: magic + 4-byte LE size + payload.
- TOC metadata is authoritative for zstd:chunked-aware clients; tar stream metadata/content may be bypassed in that mode.
- Footer exists for self-description, but comment notes current implementation relies on annotations for security/path decisions (TOC digest).

