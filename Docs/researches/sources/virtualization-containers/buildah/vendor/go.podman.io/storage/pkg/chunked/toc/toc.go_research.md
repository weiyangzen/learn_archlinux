# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/toc/toc.go

Source group: `group-028030-1d2118ce8c1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/toc/toc.go`

### Purpose
Provides minimal TOC-annotation handling for chunked container layer formats (notably `zstd:chunked` and `eStargz`), with a helper to extract the TOC digest from image annotations.

### Important symbols / configuration
- `ChunkedAnnotations map[string]struct{}`
  - Canonical set of annotation keys associated with chunked formats.
  - Intended use is cleanup: when converting away from chunked compression, callers should remove these keys.
  - Includes:
    - `minimal.ManifestChecksumKey`
    - `minimal.ManifestInfoKey`
    - `minimal.TarSplitInfoKey`
    - `minimal.TarSplitChecksumKey` (deprecated upstream, still explicitly removed)
    - `tocJSONDigestAnnotation`
- `const tocJSONDigestAnnotation = "containerd.io/snapshot/stargz/toc.digest"`
  - Local duplicate of containerd estargz key to avoid importing stargz-snapshotter.
- `GetTOCDigest(annotations map[string]string) (*digest.Digest, error)`
  - Reads TOC digest from either estargz annotation (`tocJSONDigestAnnotation`) or zstd:chunked annotation (`minimal.ManifestChecksumKey`).
  - Errors if both are present.
  - Parses with `digest.Parse`, returns `nil,nil` if neither exists.

### Dependencies
- Standard: `errors`
- External:
  - `github.com/opencontainers/go-digest` for digest parsing/typing.
  - `go.podman.io/storage/pkg/chunked/internal/minimal` for chunked annotation keys.

### Integration role
- Acts as a small compatibility bridge in vendored storage code:
  - Normalizes TOC digest discovery across two chunked ecosystems.
  - Centralizes chunked-annotation key list for downstream annotation stripping during compression transformations.

### Risks / edge cases
- Ambiguous metadata state: both estargz and zstd:chunked TOC keys cause hard error (`both zstd:chunked and eStargz TOC found`).
- Strict parsing: malformed digest strings propagate parse errors.
- API intentionally narrow: comments explicitly say annotation semantics are not public API; consumers should avoid assuming more than key removal / TOC lookup behavior.

### Study notes
- `GetTOCDigest` preference is not “first wins”; it enforces mutual exclusivity.
- `ChunkedAnnotations` is semantically a set (`map[string]struct{}`), optimized for membership/removal workflows.
- Vendoring note: duplicated estargz key is a deliberate dependency-minimization pattern.

