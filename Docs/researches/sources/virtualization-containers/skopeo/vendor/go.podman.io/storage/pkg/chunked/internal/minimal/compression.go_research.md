# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/internal/minimal/compression.go

Source group: `group-037565-3c1349b48af7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/internal/minimal/compression.go`

### Purpose
Defines the minimal zstd:chunked metadata/compression primitives used to build chunked-layer manifests and related frames without depending on heavier storage/graph-driver code. It models TOC/file metadata, writes skippable zstd frames (manifest, tar-split, footer), and provides tar-header-to-metadata conversion.

### Important Symbols / Configuration
- `TOC`, `FileMetadata`: Core manifest schema (version, entries, tar-split digest, file/chunk metadata).
- Type constants:
  - Chunk: `ChunkTypeData`, `ChunkTypeZeros`
  - Tar entry types: `TypeReg`, `TypeDir`, `TypeSymlink`, `TypeChunk`, etc.
- Annotation keys:
  - `ManifestChecksumKey`
  - `ManifestInfoKey` (`<offset>:<length>:<uncompressed>:<type>`)
  - `TarSplitInfoKey` (`<offset>:<length>:<uncompressed>`)
  - Legacy `TarSplitChecksumKey` (deprecated)
- Format constants:
  - `ManifestTypeCRFS = 1`
  - `FooterSizeSupported = 64`
  - `skippableFrameMagic`, `ZstdChunkedFrameMagic`
- Write path:
  - `WriteZstdChunkedManifest(...)` orchestrates manifest/tar-split/footer emission.
  - `appendZstdSkippableFrame(...)` writes RFC8478-style skippable frame envelope.
  - `footerDataToBlob(...)` serializes fixed-size LE footer fields.
- Compression abstraction:
  - `ZstdWriter` + `CreateZstdWriterFunc` for pluggable/reusable encoders.
  - `ZstdWriterWithLevel(...)` convenience factory using klauspost zstd.
- Metadata creation:
  - `NewFileMetadata(...)` maps tar header to TOC record, base64-encodes xattrs.
  - `timeIfNotZero(...)` omits zero timestamps.

### Dependencies
- Standard: `bytes`, `encoding/base64`, `encoding/binary`, `fmt`, `io`, `strings`, `time`
- External:
  - `github.com/json-iterator/go` (JSON marshal)
  - `github.com/klauspost/compress/zstd` (compression)
  - `github.com/opencontainers/go-digest` (checksums/digests)
  - `github.com/vbatts/tar-split/archive/tar` (tar header/types)
  - `go.podman.io/storage/pkg/archive` (PAX xattr prefix)

### Integration Role
Sits as a low-level vendored helper in `pkg/chunked/internal/minimal`, intended for use by callers (including `containers/image`) that need zstd:chunked metadata generation and annotation population while avoiding full `containers/storage` stack coupling. It bridges tar metadata -> TOC JSON -> compressed skippable frames + annotation strings used by registries/clients for partial-pull/indexed access.

### Risks / Edge Cases
- `GetType` rejects unknown tar typeflags; unsupported entries fail metadata generation.
- Footer is written but explicitly “never read” by this implementation; correctness relies on annotations/TOC digest path.
- `FooterSizeSupported` is fixed; newer format revisions may require explicit rejection/handling elsewhere.
- `appendZstdSkippableFrame` size field is `uint32`; oversized frame payloads would overflow practical format limits.
- `NewFileMetadata` only captures xattrs via `archive.PaxSchilyXattr` prefix; other PAX records are ignored.
- Empty file digest behavior is documented as empty string; callers must set digest/offset/chunk fields correctly after `NewFileMetadata`.

### Study Notes
- Trace consumers of `ManifestInfoKey`/`TarSplitInfoKey` to understand reader-side trust model.
- Compare TOC fields with any validator (`ensureFileMetadataMatches` mentioned in comment, defined elsewhere).
- Verify interoperability expectations around `TypeChunk` sequencing and chunk boundary heuristics (writer-side likely in other files).
- If researching security posture, follow how `ManifestChecksumKey` is checked during pull/partial extraction.

