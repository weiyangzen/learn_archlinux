# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/types/types.go

Source group: `group-035734-0ed515bc9f38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/types/types.go`

### Purpose
Defines the core contracts and shared data types for container image handling in `go.podman.io/image/v5`: transport abstraction, source/destination streaming APIs, manifest/layer update semantics, policy identity, auth/system context, and copy progress reporting.

### Important symbols and configuration
- `ImageTransport`, `ImageReference`: top-level naming and parsing model for image locations; policy scope validation and canonical identity hooks.
- `ImageSource`, `ImageDestination`: low-level pull/push interfaces with explicit lifecycle (`Close`) and ordering constraints (`PutBlob`/`TryReusingBlob` before `PutManifest`, signatures after manifest, then `Commit`).
- `Image`, `UnparsedImage`, `ImageCloser`: higher-level inspected/parsed view vs raw/cached manifest+signatures for pre-verification workflows.
- `BlobInfo`, `BlobInfoCache`, `BICTransportScope`, `BICLocationReference`: blob metadata + reuse cache interfaces for dedup/substitution and cross-transport reuse hints.
- `ManifestUpdateOptions`, `ManifestUpdateInformation`: mutation path for rewritten manifests/layer metadata, including compression and embedded docker reference.
- `SystemContext`: very large runtime override surface for policy paths, registries config, auth files, platform selection, TLS/proxy, compression, per-transport behavior.
- `OptionalBool`, `ShortNameMode`: tri-state input semantics and short-name resolution policy controls.
- `DockerAuthConfig`: username/password vs identity token auth fields.
- `ProgressEvent`, `ProgressProperties`: structured copy/pull/push progress events.

### Dependencies
- Standard lib: `context`, `crypto/tls`, `io`, `net/url`, `time`.
- OCI/opencontainers: `go-digest`, OCI image-spec `v1.Image`.
- Internal image library deps: docker `reference`, compression algorithm types.

### Integration role
- Acts as the stable interface boundary between:
  - transport implementations (`docker`, `oci`, `dir`, daemon, etc.),
  - copy/verification logic,
  - higher-level Podman/image operations.
- `SystemContext` is the central wiring point for runtime behavior across the whole stack (auth, trust, TLS, platform selection, compression).
- Vendor placement indicates Podman pins this API surface for internal compatibility.

### Risks and sharp edges
- Digest safety is caller-sensitive: several methods explicitly return raw data without enforcing digest match.
- `BlobInfoCache` poisoning risk if unverified digest-pairs are recorded (explicit warning in comments).
- Complex operation ordering in `ImageDestination`; violating sequence can break pushes/signatures.
- `SystemContext` has many mutually affecting fields (e.g., auth-path precedence, proxy override function precedence, TLS semantics), easy to misconfigure.
- Deprecated fields/interfaces remain for compatibility (`BlobInfoCache` guidance, `DockerDisableV1Ping`, OSTree comments), increasing maintenance ambiguity.
- Compression/encryption edits are embedded in `BlobInfo` despite design note saying this is architectural debt.

### Study notes
- Trace implementations of `ImageSource`/`ImageDestination` in specific transports to see real behavior against these contracts.
- Follow copy pipeline code to understand where digest verification and blob reuse decisions are actually enforced.
- Build a precedence matrix for `SystemContext` auth/TLS/proxy fields before changing runtime config behavior.
- Pay attention to manifest-list vs single-manifest handling (`instanceDigest` rules) when reviewing bugs in multi-arch flows.

