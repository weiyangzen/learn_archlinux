# Research: sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/spec/spec.go

Source group: `group-035168-26395cc1eb01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/spec/spec.go`

**Purpose**
- Defines canonical OCI media-type string constants for **encrypted container image layers**, including compressed (`gzip`, `zstd`) and non-distributable variants.
- Acts as a shared spec surface so encryption-aware code can match/emit stable MIME types.

**Important symbols / configuration**
- `MediaTypeLayerEnc`: encrypted uncompressed layer.
- `MediaTypeLayerGzipEnc`: encrypted gzip-compressed layer.
- `MediaTypeLayerZstdEnc`: encrypted zstd-compressed layer.
- `MediaTypeLayerNonDistributableEnc`: encrypted non-distributable uncompressed layer.
- `MediaTypeLayerNonDistributableGzipEnc`: encrypted non-distributable gzip layer.
- `MediaTypeLayerNonDistributableZstdEnc`: encrypted non-distributable zstd layer.
- `MediaTypeLayerNonDistributableZsdtEnc`: deprecated alias of `...ZstdEnc` (kept for compatibility; typo in name).

**Dependencies**
- No imports and no runtime dependencies in this file.
- Depends only on Go constant semantics and upstream OCI/ocicrypt media-type conventions.

**Integration role**
- Used by manifest/layer handling paths (encryption/decryption, media-type detection, conversion) to avoid hardcoded strings.
- Vendor location indicates Podman consumes upstream `ocicrypt` definitions as-is for interoperability.

**Risks**
- String-constant mismatch anywhere else in code can break encrypted layer recognition.
- Deprecated typo alias (`Zsdt`) can propagate confusion if used in new code.
- Any upstream media-type evolution requires synchronized updates across producers/consumers.

**Study notes**
- Treat this as a compatibility/spec constants file, not business logic.
- Prefer `MediaTypeLayerNonDistributableZstdEnc`; avoid introducing new references to deprecated alias.
- When tracing encryption behavior, search for these constants’ usages to map decision points in image pull/push/decrypt flows.

