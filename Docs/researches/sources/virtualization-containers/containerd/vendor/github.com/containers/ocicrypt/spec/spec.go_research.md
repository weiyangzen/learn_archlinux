# Research: sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/spec/spec.go

Source group: `group-028825-5467d6d62a65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/spec/spec.go`

### Purpose
Defines canonical OCI media-type string constants for **encrypted container image layers** (regular and non-distributable, with gzip/zstd variants). This is a small compatibility/spec-binding file used as a shared source of truth.

### Important symbols / configuration
- `MediaTypeLayerEnc`  
- `MediaTypeLayerGzipEnc`  
- `MediaTypeLayerZstdEnc`  
- `MediaTypeLayerNonDistributableEnc`  
- `MediaTypeLayerNonDistributableGzipEnc`  
- `MediaTypeLayerNonDistributableZstdEnc`  
- `MediaTypeLayerNonDistributableZsdtEnc` (deprecated alias; typo kept for backward compatibility, mapped to `...ZstdEnc`)

No runtime configuration; only compile-time constants.

### Dependencies
- No imports, no code-level dependencies.
- Semantic dependency on OCI image media-type conventions and on downstream consumers matching these MIME strings exactly.

### Integration role
Acts as a shared constants module in vendored `ocicrypt` code so other components (manifest/layer handling, encryption/decryption paths, validation, registry interactions) can detect and emit correct encrypted-layer media types without hardcoding literals repeatedly.

### Risks
- **String exactness risk**: any mismatch breaks media-type matching/interoperability.
- **Backward-compatibility risk**: removing deprecated typo alias (`Zsdt`) could break older callers.
- **Spec drift risk**: if OCI/media-type conventions evolve, stale constants may cause incompatibility.

### Study notes
- The deprecated `Zsdt` alias indicates historical typo preservation strategy; good signal to search for both spellings in callers.
- Useful anchor file when tracing how encrypted layers are recognized across pull/push/decrypt flows.
- Since this is vendored, updates come from upstream dependency sync rather than local feature edits.

