# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/internal/minimal/compression.go

Source group: `group-028028-f3e17c6ade06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/internal/minimal/compression.go`

**Purpose**
- Defines the minimal zstd:chunked data model and serialization helpers used to build chunked-image metadata without depending on full storage/graph-driver stacks.
- Encodes TOC (table of contents), tar-split frame, and footer into zstd skippable frames, plus OCI-layer annotation values needed by consumers.

**Important symbols and configuration**
- Core types:
  - `TOC`: manifest (`Version`, `Entries`, `TarSplitDigest`).
  - `FileMetadata`: per-entry tar metadata plus chunk fields (`ChunkSize`, `ChunkOffset`, `ChunkDigest`, `ChunkType`).
  - `TarSplitData`: raw tar-split bytes + digest + uncompressed size.
  - `ZstdChunkedFooterData`: binary footer layout fields.
- Interfaces/functions:
  - `ZstdWriter`, `CreateZstdWriterFunc`: compressor abstraction/reuse.
  - `WriteZstdChunkedManifest(...)`: main writer for manifest frame, tar-split frame, and footer frame.
  - `NewFileMetadata(...)`: converts `tar.Header` to normalized metadata (including xattrs handling).
  - `ZstdWriterWithLevel(...)`: zstd writer factory with explicit level.
- Constants/keys:
  - Annotation keys: `ManifestChecksumKey`, `ManifestInfoKey`, `TarSplitInfoKey` (plus deprecated `TarSplitChecksumKey`).
  - Format identifiers: `ManifestTypeCRFS=1`, `FooterSizeSupported=64`, `ZstdChunkedFrameMagic`.
  - File/chunk type enums: `TypeReg`, `TypeChunk`, `ChunkTypeZeros`, etc.
- Binary layout details:
  - Skippable frame header assumed `8` bytes (`magic + uint32 size`).
  - Footer is fixed 64 bytes, little-endian packed 8-byte fields with trailing frame magic.

**Dependencies**
- Compression: `github.com/klauspost/compress/zstd`.
- Digesting: `github.com/opencontainers/go-digest`.
- Tar model: `github.com/vbatts/tar-split/archive/tar`.
- Xattr prefix constant: `go.podman.io/storage/pkg/archive` (`PaxSchilyXattr`).
- JSON: `github.com/json-iterator/go` in stdlib-compatible mode.
- Standard libs: `bytes`, `encoding/base64`, `encoding/binary`, `fmt`, `io`, `strings`, `time`.

**Integration role**
- Acts as a shared low-level format utility vendored into Buildah/containers ecosystem.
- Produces both:
  - In-band blob metadata (skippable frames + footer), and
  - Out-of-band annotation map entries required by registry/manifests for discovery and verification.
- Bridges tar header semantics to chunked TOC semantics for partial-pull-aware clients.

**Risks and edge cases**
- Type mapping strictness: unknown tar `Typeflag` fails `NewFileMetadata`.
- Annotation/frame offset correctness is critical; malformed lengths/offsets can break readers.
- `WriteZstdChunkedManifest` assumes non-nil `tarSplitData`; caller must satisfy.
- Footer versioning is rigid (`FooterSizeSupported=64`); future format changes require explicit support.
- Xattrs are base64-encoded from PAX records; consumers must decode correctly.
- Comment notes security trust is TOC digest via annotations, not footer parsing; annotation integrity is therefore essential.

**Study notes**
- Verify reader-side expectations for `ManifestInfoKey`/`TarSplitInfoKey` numeric tuple formats.
- Trace where `ensureFileMetadataMatches` is implemented (referenced in comments) to understand metadata validation guarantees.
- Compare TOC-vs-tar precedence behavior in consuming code paths (comment states TOC metadata overrides tar stream for aware clients).


