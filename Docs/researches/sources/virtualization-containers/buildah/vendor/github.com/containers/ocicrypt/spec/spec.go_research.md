# Research: sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/spec/spec.go

Source group: `group-027655-cf9a90f15d19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/spec/spec.go`

**Purpose**
Defines canonical OCI media-type constants for encrypted container image layers, including compressed (`gzip`, `zstd`) and non-distributable variants. This is a shared spec surface for consistent MIME-type tagging.

**Important symbols / configuration**
- `MediaTypeLayerEnc`: encrypted uncompressed layer MIME.
- `MediaTypeLayerGzipEnc`: encrypted gzip layer MIME.
- `MediaTypeLayerZstdEnc`: encrypted zstd layer MIME.
- `MediaTypeLayerNonDistributableEnc`: encrypted non-distributable uncompressed layer MIME.
- `MediaTypeLayerNonDistributableGzipEnc`: encrypted non-distributable gzip MIME.
- `MediaTypeLayerNonDistributableZstdEnc`: encrypted non-distributable zstd MIME.
- `MediaTypeLayerNonDistributableZsdtEnc`: deprecated alias (typo-preserving legacy name) mapped to `...ZstdEnc` for compatibility.

**Dependencies**
- No imports; pure constant declarations.
- Indirect dependency on OCI/distribution tooling that matches media types exactly as strings.

**Integration role**
- Acts as a single source of truth for encrypted-layer media types used by `ocicrypt` consumers in Buildah/vendor code.
- Prevents string drift across producer/consumer code paths (manifest creation, transport, layer handling).

**Risks**
- MIME strings are protocol identifiers; any typo or mismatch can break interop with registries/runtimes.
- Deprecated typo alias (`Zsdt`) can perpetuate incorrect naming if used in new code.
- Vendored copy may lag upstream spec changes.

**Study notes**
- The deprecated alias indicates historical API stability concerns; callers should migrate to `MediaTypeLayerNonDistributableZstdEnc`.
- Useful checkpoint file when tracing why encrypted layers are accepted/rejected by media-type validation logic.

