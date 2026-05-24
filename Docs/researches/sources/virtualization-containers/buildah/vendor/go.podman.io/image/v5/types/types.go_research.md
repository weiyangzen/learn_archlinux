# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/types/types.go

Source group: `group-028005-cfa194ddc78c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/types/types.go`

### Purpose
Core API contract file for `containers/image` types used by Buildah/Podman image copy, inspect, pull/push, and policy flows. It defines transport/reference abstractions, source/destination/image lifecycle interfaces, blob reuse cache interfaces, update options, auth/config structs, and progress reporting primitives.

### Important symbols and configuration
- `ImageTransport`, `ImageReference`: transport namespace + parse/identity/policy semantics; key boundary between user-facing image naming and backend storage implementation.
- `ImageSource`, `ImageDestination`, `Image`, `UnparsedImage`, `ImageCloser`: layered read/write/inspect pipeline.
  - `UnparsedImage` explicitly supports verify-before-parse workflows.
  - `ImageDestination` call ordering is contractually strict (`PutBlob`/`TryReusingBlob` -> `PutManifest` -> `PutSignatures` -> `Commit`).
- `BlobInfo` + `LayerCompression`/`LayerCrypto`: blob metadata plus mutation hints for copy/update; includes legacy design debt noted in comments.
- `BlobInfoCache` (+ `BICTransportScope`, `BICLocationReference`): digest mapping and transport-scoped blob location reuse; marked deprecated for external custom implementations.
- `ManifestUpdateOptions` / `ManifestUpdateInformation`: controls manifest/layer rewrites and carries optional expensive context (e.g., `LayerDiffIDs`).
- `SystemContext`: large runtime override surface for policy paths, auth files, architecture selection, TLS/proxy, per-transport behaviors, compression settings.
- `DockerAuthConfig`, `OptionalBool`, `ShortNameMode`: auth and resolution policy helpers.
- `ManifestTypeRejectedError`: typed signal enabling manifest format fallback logic.
- `ProgressEvent`, `ProgressProperties`: transfer telemetry contract.

### Dependencies
- Standard library: `context`, `crypto/tls`, `io`, `net/url`, `time`.
- OCI/opencontainers: `go-digest`, OCI image-spec `v1.Image`.
- Internal containers/image packages: Docker reference parsing and compression algorithm types.

### Integration role
This file is the interface backbone across transports (`docker`, `oci`, `dir`, `daemon`, etc.) and copy logic. Concrete implementations in other packages must satisfy these contracts; higher-level tools rely on these stable types to:
- resolve references and policy scopes,
- stream blobs/manifests/signatures safely,
- choose architecture/OS and auth/TLS behavior through `SystemContext`,
- optimize copies via cache-driven blob reuse,
- update manifests/layer metadata with compatibility checks.

### Risks and sharp edges
- Digest trust boundaries are caller-sensitive: many methods return raw data and require caller-side digest verification.
- `SystemContext` is broad and easy to misconfigure (conflicting auth paths, insecure TLS flags, proxy precedence).
- `BlobInfo` contains both state and edit intents (acknowledged technical debt), increasing misuse risk.
- `BlobInfoCache` poisoning risk if unverified digest pairs are recorded (explicit warning in comments).
- Destination commit semantics are non-transactional; partial visibility/cleanup ambiguity can surprise integrators.
- Thread-safety is opt-in via `HasThreadSafeGetBlob/PutBlob`; misuse can introduce races/perf regressions.
- Several deprecated fields/interfaces remain for compatibility, so behavior may be subtle across versions.

### Study notes
- Read this file as contracts-first: comments are normative and often stronger than function names.
- Focus on lifecycle/state machine:
  1. Parse reference -> create source/destination
  2. Fetch/verify unparsed content
  3. Copy/reuse blobs
  4. Write manifest/signatures
  5. Commit
- For debugging copy issues, inspect:
  - `SystemContext` effective overrides,
  - manifest MIME compatibility (`ManifestTypeRejectedError`),
  - blob cache reuse and compression-operation propagation in `BlobInfo`.
- Treat `UnparsedImage` vs `Image` distinction as security-critical in signature verification paths.

