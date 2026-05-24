# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/toc/toc.go

Source group: `group-035759-5ebc2deb4571`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/toc/toc.go`

**Purpose**
- Provides small TOC-annotation utilities for chunked container layer formats in vendored Podman storage code.
- Centralizes which annotations should be treated as “chunked-related” and offers one helper to extract TOC digest metadata.

**Important symbols / configuration**
- `ChunkedAnnotations map[string]struct{}`
  - Set of annotation keys tied to chunked compression metadata.
  - Includes keys from `minimal` package plus local `tocJSONDigestAnnotation`.
  - Comment clarifies intended API: primarily for cleanup when converting to non-chunked compression.
- `const tocJSONDigestAnnotation = "containerd.io/snapshot/stargz/toc.digest"`
  - Local copy of containerd estargz TOC digest annotation key to avoid importing stargz package.
- `GetTOCDigest(annotations map[string]string) (*digest.Digest, error)`
  - Reads TOC digest from either:
    - eStargz key (`tocJSONDigestAnnotation`), or
    - zstd:chunked key (`minimal.ManifestChecksumKey`).
  - Returns error if both are present.
  - Returns parsed digest pointer, or `nil,nil` if no known key exists.

**Dependencies**
- `github.com/opencontainers/go-digest` for digest parsing/typing.
- `go.podman.io/storage/pkg/chunked/internal/minimal` for chunked annotation key constants.
- Standard `errors` package.

**Integration role**
- Acts as a compatibility bridge between chunked formats (eStargz and zstd:chunked) at annotation level.
- Likely used by higher-level layer handling code to:
  - detect TOC metadata,
  - validate/compare digests,
  - remove stale chunked annotations during recompression/format conversion.

**Risks / edge cases**
- Ambiguous metadata (`both ... TOC found`) is treated as hard error; callers must handle this path.
- `GetTOCDigest` trusts annotation source and only validates syntax via `digest.Parse`; semantic verification must happen elsewhere.
- `ChunkedAnnotations` includes deprecated `minimal.TarSplitChecksumKey`; useful for cleanup, but signals legacy compatibility burden.
- Minor comment typo (`compressionn`) suggests low-impact docs drift in vendored code.

**Study notes**
- Distinguish intent: this file does not define full chunked-format semantics, only annotation hygiene and TOC digest extraction.
- Pointer return (`*digest.Digest`) + `nil,nil` no-data pattern is important for callers to distinguish “not present” vs “invalid/conflicting.”

