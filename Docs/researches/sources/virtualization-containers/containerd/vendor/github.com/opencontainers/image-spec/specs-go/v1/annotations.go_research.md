# Research: sources/virtualization-containers/containerd/vendor/github.com/opencontainers/image-spec/specs-go/v1/annotations.go

Source group: `group-028934-c79566314a62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/image-spec/specs-go/v1/annotations.go`
- **Purpose:** Defines canonical OCI annotation key constants for image/descriptor metadata.
- **Important symbols/configuration:** `AnnotationCreated`, `AnnotationAuthors`, `AnnotationSource`, `AnnotationVersion`, `AnnotationRevision`, `AnnotationLicenses`, `AnnotationRefName`, `AnnotationBaseImageDigest`, `AnnotationBaseImageName`, etc.
- **Dependencies:** None (pure constants).
- **Integration role:** Shared key vocabulary used in `Annotations map[string]string` fields across `Manifest`, `Index`, and `Descriptor` to keep metadata interoperable.
- **Risks:** Keys are stringly-typed; typos or non-standard keys silently reduce interoperability. `AnnotationRefName` validity is context-specific (descriptor in `index.json`).
- **Study notes:** Treat these as normative defaults; avoid inventing near-duplicate custom keys unless required.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/image-spec/specs-go/v1/config.go`
- **Purpose:** Models OCI image config payload (`application/vnd.oci.image.config.v1+json`) and related runtime/build metadata.
- **Important symbols/configuration:**
  - `ImageConfig`: runtime defaults (`User`, `Env`, `Entrypoint`, `Cmd`, `WorkingDir`, `Labels`, `StopSignal`, etc.).
  - `ArgsEscaped` is explicitly deprecated/legacy (Docker Windows compatibility).
  - `RootFS`: `Type` + ordered `DiffIDs []digest.Digest`.
  - `History`: layer provenance (`Created`, `CreatedBy`, `Author`, `Comment`, `EmptyLayer`).
  - `Image`: top-level config object embedding `Platform`, plus `Config`, `RootFS`, `History`.
- **Dependencies:** `time`, `github.com/opencontainers/go-digest`; uses `Platform` type from same package.
- **Integration role:** Referenced by manifest `Config Descriptor`; provides the data runtime/build tools consume after pulling config blob.
- **Risks:** Mismatch between `RootFS.DiffIDs` and actual layers/history can break validation/reproducibility. Pointer times can be absent. Deprecated `ArgsEscaped` may cause cross-platform command parsing edge cases.
- **Study notes:** Distinguish compressed layer digests in manifests vs uncompressed `DiffIDs` here.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/image-spec/specs-go/v1/descriptor.go`
- **Purpose:** Defines generic content address descriptor and platform selector used throughout OCI graphs.
- **Important symbols/configuration:**
  - `Descriptor`: `MediaType`, `Digest`, `Size` are core identity/integrity fields.
  - Optional transport/metadata fields: `URLs`, `Annotations`, `Data`, `Platform`, `ArtifactType`.
  - `Platform`: `Architecture`, `OS`, plus optional `OSVersion`, `OSFeatures`, `Variant`.
  - `DescriptorEmptyJSON`: predefined descriptor for `{}` blob with fixed digest/size.
- **Dependencies:** `github.com/opencontainers/go-digest`; `MediaTypeEmptyJSON` constant from package.
- **Integration role:** Fundamental reference node type used by `Manifest` (`Config`, `Layers`) and `Index` (`Manifests`, `Subject`).
- **Risks:** Integrity failures if `Size`/`Digest` mismatch blob content. Optional `Data` embedding may increase payload size or bypass expected fetch paths. Platform scoping should only be used where spec allows.
- **Study notes:** This is the key “content address pointer” abstraction across OCI artifacts, not just container images.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/image-spec/specs-go/v1/index.go`
- **Purpose:** Defines OCI image index (multi-manifest entry point).
- **Important symbols/configuration:** `Index` with embedded `specs.Versioned`, optional `MediaType`/`ArtifactType`, required `Manifests []Descriptor`, optional `Subject`, `Annotations`.
- **Dependencies:** `github.com/opencontainers/image-spec/specs-go` (`Versioned`).
- **Integration role:** Top-level fan-out for multi-platform images/artifacts; each child manifest selected via descriptor (often with `Platform` set).
- **Risks:** Empty or malformed `Manifests` breaks discoverability. Incorrect media/artifact typing can confuse clients. Subject links can form relationships clients may ignore if unsupported.
- **Study notes:** Index is the dispatch document; manifest selection logic lives in consumers, not this type.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/image-spec/specs-go/v1/layout.go`
- **Purpose:** Defines OCI image layout filesystem constants and `oci-layout` file schema.
- **Important symbols/configuration:** `ImageLayoutFile` (`oci-layout`), `ImageLayoutVersion` (`1.0.0`), `ImageIndexFile` (`index.json`), `ImageBlobsDir` (`blobs`), struct `ImageLayout{Version}`.
- **Dependencies:** None.
- **Integration role:** Normalizes on-disk OCI layout paths/names used by tooling reading/writing image-layout directories.
- **Risks:** Hardcoded layout version may need updates as spec evolves; path/name deviations break compatibility with standard layout readers.
- **Study notes:** This file captures layout contract, not network registry behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/image-spec/specs-go/v1/manifest.go`
- **Purpose:** Defines OCI image manifest structure (`application/vnd.oci.image.manifest.v1+json`).
- **Important symbols/configuration:** `Manifest` with embedded `specs.Versioned`; optional `MediaType`/`ArtifactType`; required `Config Descriptor` and `Layers []Descriptor`; optional `Subject`, `Annotations`.
- **Dependencies:** `github.com/opencontainers/image-spec/specs-go` (`Versioned`), `Descriptor` from same package.
- **Integration role:** Primary per-image document binding config blob and ordered layer blobs; referenced by index descriptors.
- **Risks:** Wrong layer order or config mismatch causes runtime/build breakage. `ArtifactType`/`Subject` semantics depend on consumer support.
- **Study notes:** Manifest is the immutable content map; actual runtime parameters are in the referenced config object.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/image-spec/specs-go/v1/mediatype.go`
- **Purpose:** Centralizes OCI media type string constants for descriptors, manifests, configs, indexes, layers, and special empty JSON.
- **Important symbols/configuration:** 
  - Core: `MediaTypeDescriptor`, `MediaTypeImageIndex`, `MediaTypeImageManifest`, `MediaTypeImageConfig`, `MediaTypeEmptyJSON`.
  - Layers: uncompressed/gzip/zstd (`MediaTypeImageLayer*`).
  - Deprecated non-distributable layer media types (`MediaTypeImageLayerNonDistributable*`).
- **Dependencies:** None.
- **Integration role:** Canonical values used in `Descriptor.MediaType` and document `MediaType` fields across OCI serialization/validation paths.
- **Risks:** Media type mismatch is a common interoperability failure. Deprecated non-distributable types may still appear in legacy content but should not be newly produced.
- **Study notes:** Keep producer/consumer logic aligned with these constants to avoid subtle cross-tool incompatibility.

