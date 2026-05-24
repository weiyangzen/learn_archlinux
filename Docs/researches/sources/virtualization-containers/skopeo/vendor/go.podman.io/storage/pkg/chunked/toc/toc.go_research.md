# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/toc/toc.go

Source group: `group-037567-02adbbd6a167`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/toc/toc.go`

### Purpose
Defines TOC-related annotation handling for chunked container layer formats, and provides a helper to extract the TOC digest from image annotations in a format-agnostic way (`zstd:chunked` vs `eStargz`).

### Important symbols / configuration
- `ChunkedAnnotations map[string]struct{}`
  - Canonical set of annotation keys associated with chunked-compression metadata.
  - Intended usage is explicitly narrow: when converting away from chunked formats, callers should remove these keys.
  - Includes:
    - `minimal.ManifestChecksumKey`
    - `minimal.ManifestInfoKey`
    - `minimal.TarSplitInfoKey`
    - `minimal.TarSplitChecksumKey` (deprecated upstream, but still removed for cleanup)
    - `tocJSONDigestAnnotation`
- `const tocJSONDigestAnnotation = "containerd.io/snapshot/stargz/toc.digest"`
  - Local duplicate of containerd estargz constant to avoid direct dependency.
- `GetTOCDigest(annotations map[string]string) (*digest.Digest, error)`
  - Reads TOC digest from annotations.
  - Conflict case: both estargz and zstd:chunked TOC annotations present -> error.
  - Valid single-source case: parses digest string with `digest.Parse`.
  - No TOC annotation case: returns `nil, nil`.

### Dependencies
- Standard library: `errors`.
- External:
  - `github.com/opencontainers/go-digest` for strict digest parsing/representation.
  - `go.podman.io/storage/pkg/chunked/internal/minimal` for chunked annotation key constants.

### Integration role
- Sits at the boundary between generic image-annotation maps and chunked-layer logic.
- Provides a normalization point for TOC digest lookup so upstream code can avoid format-specific key branching.
- Supports annotation hygiene during compression-format transformations via `ChunkedAnnotations`.

### Risks / edge cases
- Ambiguous metadata (`both ... TOC found`) is treated as hard error; callers must handle this explicitly.
- Returns pointer to local digest value; safe in Go (escapes), but API requires pointer-aware nil checks.
- `nil, nil` for “not present” can be misread if caller only checks error.
- Annotation semantics are intentionally non-public/unstable per comments; external reliance beyond cleanup/extraction may be brittle.

### Study notes
- This file is intentionally small and policy-focused: key-set definition + digest extraction.
- Useful follow-up reading for full behavior context:
  - Call sites of `GetTOCDigest`.
  - Where `ChunkedAnnotations` is consumed during recompression/conversion paths.
  - Definitions in `internal/minimal` to understand zstd:chunked key meanings.

