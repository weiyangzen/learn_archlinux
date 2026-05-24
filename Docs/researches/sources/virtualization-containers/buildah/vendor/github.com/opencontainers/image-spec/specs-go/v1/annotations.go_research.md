# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/image-spec/specs-go/v1/annotations.go

Source group: `group-027791-a90a6a5dbab5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/image-spec/specs-go/v1/annotations.go`
- **Purpose**: Canonical OCI annotation key constants (`org.opencontainers.image.*`) used in manifests/descriptors/config metadata.
- **Important symbols/configuration**:
  - Build/provenance metadata: `AnnotationCreated`, `AnnotationAuthors`, `AnnotationSource`, `AnnotationRevision`.
  - Distribution/docs metadata: `AnnotationURL`, `AnnotationDocumentation`, `AnnotationVendor`, `AnnotationLicenses`.
  - UX metadata: `AnnotationTitle`, `AnnotationDescription`, `AnnotationVersion`.
  - Base-image traceability: `AnnotationBaseImageDigest`, `AnnotationBaseImageName`.
  - Reference naming: `AnnotationRefName` (comment notes intended use on `index.json` descriptors).
- **Dependencies**: None (pure constants).
- **Integration role**: Shared vocabulary preventing key drift across producers/consumers (Buildah, registries, runtimes, tooling).
- **Risks**:
  - No compile-time validation of value formats (e.g., RFC3339/SPDX/URL) here.
  - Misuse scope risk for `ref.name` outside intended descriptor context.
- **Study notes**: Treat as normative key registry; semantic enforcement happens in higher-level validation code.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/image-spec/specs-go/v1/config.go`
- **Purpose**: Core OCI image config schema (`Image`, `ImageConfig`, `RootFS`, `History`) for `application/vnd.oci.image.config.v1+json`.
- **Important symbols/configuration**:
  - Runtime defaults: `ImageConfig` (`User`, `Env`, `Entrypoint`, `Cmd`, `Volumes`, `WorkingDir`, `StopSignal`, etc.).
  - Root filesystem integrity chain: `RootFS{Type, DiffIDs}`.
  - Build timeline: `History` with optional `Created`, `CreatedBy`, `EmptyLayer`.
  - Top-level config object: `Image` embeds `Platform`, includes `Config`, required `RootFS`, optional `History`.
  - Legacy compatibility flag: `ArgsEscaped` explicitly deprecated (Docker/Windows legacy behavior).
- **Dependencies**:
  - `time.Time` pointers for optional timestamps.
  - `github.com/opencontainers/go-digest` for typed digests in `DiffIDs`.
  - Local `Platform` type (from same package).
- **Integration role**: Serialization contract between builders and runtimes; manifest `config` descriptor points to this JSON blob.
- **Risks**:
  - Field permissiveness can allow inconsistent command semantics (`Entrypoint`/`Cmd`/`ArgsEscaped` combinations).
  - `map[string]struct{}` sets (`ExposedPorts`, `Volumes`) rely on caller-side normalization.
  - Timestamp/digest/string constraints are documentation-driven, not enforced in this file.
- **Study notes**: Understand this as “container launch defaults + layer lineage metadata,” separate from layer blobs themselves.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/image-spec/specs-go/v1/descriptor.go`
- **Purpose**: Generic OCI content descriptor schema and platform tuple; foundational reference object across index/manifest graphs.
- **Important symbols/configuration**:
  - `Descriptor{MediaType, Digest, Size}` are core required identity fields.
  - Optional retrieval/metadata: `URLs`, `Annotations`, embedded `Data`.
  - Target platform scoping: optional `Platform` (intended for manifest references).
  - Artifact support: `ArtifactType`.
  - `DescriptorEmptyJSON`: precomputed descriptor for `{}` using `MediaTypeEmptyJSON`.
- **Dependencies**: `github.com/opencontainers/go-digest`; internal media type constants.
- **Integration role**: Link node for config, layers, manifests, subject references, and index entries.
- **Risks**:
  - `Data` can bypass fetch path; consumers must reconcile embedded bytes with digest/size trust model.
  - Optional `URLs` may introduce mirror/provenance policy concerns.
  - No intrinsic validation of digest/mediaType/size coherence here.
- **Study notes**: Descriptor is the OCI graph edge; most higher-level correctness checks reduce to descriptor validation.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/image-spec/specs-go/v1/index.go`
- **Purpose**: OCI image index (multi-platform manifest list / artifact collection root).
- **Important symbols/configuration**:
  - Embeds `specs.Versioned` for schema versioning.
  - `MediaType` for explicit document typing.
  - `ArtifactType` for artifact-oriented use.
  - `Manifests []Descriptor` is the core payload.
  - Optional `Subject` for associating this index to another manifest.
  - Optional freeform `Annotations`.
- **Dependencies**: `github.com/opencontainers/image-spec/specs-go` (`Versioned`); local `Descriptor`.
- **Integration role**: Entry object that selects per-platform manifests and supports artifact/referrer-style relationships.
- **Risks**:
  - Empty/incorrect `Manifests` set breaks pull resolution.
  - Weak constraints in struct allow invalid cross-field combinations unless validated elsewhere.
- **Study notes**: Compare with Docker manifest list concept; structurally similar but with OCI annotation/artifact extensions.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/image-spec/specs-go/v1/layout.go`
- **Purpose**: OCI image-layout filesystem naming constants and `oci-layout` file schema.
- **Important symbols/configuration**:
  - Path constants: `ImageLayoutFile` (`oci-layout`), `ImageIndexFile` (`index.json`), `ImageBlobsDir` (`blobs`).
  - Layout version constant: `ImageLayoutVersion = "1.0.0"`.
  - `ImageLayout{Version}` maps to `imageLayoutVersion` JSON field.
- **Dependencies**: None.
- **Integration role**: Defines on-disk OCI layout contract used by local image stores/export/import flows.
- **Risks**:
  - Version constant drift vs consuming tools can cause compatibility mismatches.
  - File/path names are strict; typos break discoverability.
- **Study notes**: Small but critical glue between JSON metadata model and directory layout semantics.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/image-spec/specs-go/v1/manifest.go`
- **Purpose**: OCI image manifest schema for `application/vnd.oci.image.manifest.v1+json`.
- **Important symbols/configuration**:
  - Embeds `specs.Versioned`.
  - Optional explicit `MediaType`.
  - `ArtifactType` for non-container artifact usage.
  - Required `Config Descriptor` and `Layers []Descriptor`.
  - Optional `Subject` association and `Annotations`.
- **Dependencies**: `github.com/opencontainers/image-spec/specs-go`; local `Descriptor`.
- **Integration role**: Primary object tying runtime config blob to ordered layer descriptors; directly consumed during pull/unpack.
- **Risks**:
  - Layer ordering errors change filesystem result.
  - Missing/mismatched config descriptor breaks runtime configuration.
  - Struct alone does not enforce media-type suitability of descriptors.
- **Study notes**: Think of manifest as “execution metadata pointer + ordered content recipe.”

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/image-spec/specs-go/v1/mediatype.go`
- **Purpose**: Central registry of OCI media-type string constants for descriptors, indexes, manifests, configs, layers.
- **Important symbols/configuration**:
  - Document media types: `MediaTypeDescriptor`, `MediaTypeImageIndex`, `MediaTypeImageManifest`, `MediaTypeImageConfig`, `MediaTypeLayoutHeader`, `MediaTypeEmptyJSON`.
  - Layer media types: uncompressed/gzip/zstd (`MediaTypeImageLayer*`).
  - Deprecated non-distributable layer types retained for compatibility (`MediaTypeImageLayerNonDistributable*`), with deprecation notes.
- **Dependencies**: None.
- **Integration role**: Ensures producer/consumer agreement on blob interpretation and content negotiation.
- **Risks**:
  - Incorrect media-type assignment causes pull/unpack or validation failures.
  - Deprecated non-distributable types can create interoperability/policy friction if newly emitted.
- **Study notes**: High-value constants for audits; mismatched media types are a common OCI integration failure mode.

