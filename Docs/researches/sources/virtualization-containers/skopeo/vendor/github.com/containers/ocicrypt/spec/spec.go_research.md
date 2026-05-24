# Research: sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/spec/spec.go

Source group: `group-037267-ea5d162c175f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/spec/spec.go`

**Purpose**
- Defines canonical OCI media type string constants for **encrypted container layers** (regular and non-distributable, across uncompressed/gzip/zstd variants).
- Acts as a shared spec-facing constant source to avoid hardcoded MIME strings across ocicrypt-integrated code.

**Important symbols / configuration**
- `MediaTypeLayerEnc`: encrypted uncompressed tar layer.
- `MediaTypeLayerGzipEnc`: encrypted gzip-compressed layer.
- `MediaTypeLayerZstdEnc`: encrypted zstd-compressed layer.
- `MediaTypeLayerNonDistributableEnc`: encrypted non-distributable uncompressed layer.
- `MediaTypeLayerNonDistributableGzipEnc`: encrypted non-distributable gzip layer.
- `MediaTypeLayerNonDistributableZstdEnc`: encrypted non-distributable zstd layer.
- `MediaTypeLayerNonDistributableZsdtEnc`: deprecated alias (typo form `Zsdt`) mapped to the correct `...Zstd...` constant for compatibility.

**Dependencies**
- No imports; pure constant declarations in package `spec`.
- Semantic dependency on OCI media type conventions and downstream consumers that parse/emit manifest layer media types.

**Integration role**
- Used by encryption/decryption and manifest-handling paths to identify encrypted layer payloads.
- Helps keep producer/consumer behavior consistent across vendored `ocicrypt` and tooling like `skopeo`/containers ecosystem components.

**Risks**
- Media type drift: if OCI/implementation expectations change, stale constants can break interoperability.
- Typo legacy (`Zsdt`) may perpetuate confusion if referenced in new code despite deprecation.
- Stringly-typed protocol surface: any manual string mismatch in other modules causes detection failures.

**Study notes**
- Treat this file as protocol constants, not business logic.
- Prefer `MediaTypeLayerNonDistributableZstdEnc`; avoid introducing new references to deprecated alias.
- When researching encryption flow, trace callsites that compare layer `mediaType` against these constants to understand behavior gates.

