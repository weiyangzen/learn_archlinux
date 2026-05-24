# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/image-spec/specs-go/v1/annotations.go

Source group: `group-035421-9c8591daf2af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `annotations.go`
- **Purpose:** Defines canonical OCI annotation key constants under `org.opencontainers.image.*` for metadata on images and descriptors.
- **Important symbols/config:** `AnnotationCreated`, `AnnotationAuthors`, `AnnotationSource`, `AnnotationVersion`, `AnnotationRevision`, `AnnotationLicenses`, `AnnotationRefName`, `AnnotationBaseImageDigest`, `AnnotationBaseImageName`.
- **Dependencies:** None (pure constants).
- **Integration role:** Shared vocabulary for producers/consumers of image metadata so tooling can parse labels consistently across manifests/index descriptors.
- **Risks:** Values are spec identifiers; changing strings would break interoperability. Some semantics are context-sensitive (for example `AnnotationRefName` intended for descriptors in `index.json`).
- **Study notes:** Treat as authoritative key registry; validation/parsing logic lives elsewhere.

## `config.go`
- **Purpose:** Defines OCI image configuration model: runtime config, filesystem identity, build history, and top-level image config JSON shape.
- **Important symbols/config:** `ImageConfig`, `RootFS`, `History`, `Image`; JSON tags and optionality (`omitempty`) control serialized form; `ArgsEscaped` is explicitly deprecated/legacy.
- **Dependencies:** `time.Time` for RFC3339 timestamps; `github.com/opencontainers/go-digest` for `RootFS.DiffIDs`.
- **Integration role:** This struct is the payload for `application/vnd.oci.image.config.v1+json`, referenced by manifest `config` descriptor.
- **Risks:** Mismatch between `RootFS.DiffIDs` and actual layer chain breaks integrity assumptions; legacy `ArgsEscaped` handling can cause command-escaping bugs on Windows-oriented paths.
- **Study notes:** `Platform` is embedded into `Image`, so arch/OS fields are inherited from `descriptor.go`’s `Platform` type.

## `descriptor.go`
- **Purpose:** Defines `Descriptor` (content-addressed reference primitive) and `Platform` selector used across OCI manifests/indexes.
- **Important symbols/config:** `Descriptor.MediaType`, `Digest`, `Size`, `URLs`, `Annotations`, `Data`, `Platform`, `ArtifactType`; `DescriptorEmptyJSON` singleton for `{}` blob.
- **Dependencies:** `github.com/opencontainers/go-digest`; `MediaTypeEmptyJSON` constant from `mediatype.go`.
- **Integration role:** Core linking mechanism between OCI objects (manifest -> config/layers, index -> manifests, subject links, artifact typing).
- **Risks:** Incorrect digest/size invalidates pull/verification; inline `Data` can increase memory/transport costs if misused; platform fields must match actual binaries to avoid wrong-image selection.
- **Study notes:** `Descriptor` is effectively the contract boundary for registry/content-store operations.

## `index.go`
- **Purpose:** Defines OCI image index (multi-platform or multi-manifest entry document).
- **Important symbols/config:** `Index` with `specs.Versioned`, `MediaType`, `ArtifactType`, `Manifests []Descriptor`, optional `Subject`, `Annotations`.
- **Dependencies:** `github.com/opencontainers/image-spec/specs-go` for `Versioned`; local `Descriptor`.
- **Integration role:** Top-level fan-out object mapping to per-platform manifests; also used in artifact association workflows via `Subject`.
- **Risks:** Wrong descriptor set or missing platform metadata leads to resolver choosing incorrect image variant.
- **Study notes:** `MediaType` is optional in JSON but semantically expected for robust interop.

## `layout.go`
- **Purpose:** Defines OCI image-layout filesystem constants and the `oci-layout` file schema.
- **Important symbols/config:** `ImageLayoutFile`, `ImageLayoutVersion` (`1.0.0`), `ImageIndexFile`, `ImageBlobsDir`, and `ImageLayout{Version}`.
- **Dependencies:** None.
- **Integration role:** Provides canonical filenames/dirs for on-disk OCI layout implementations (`index.json` entrypoint + `blobs/` CAS storage).
- **Risks:** Hardcoded path/name deviations break compatibility with OCI layout readers.
- **Study notes:** Minimal but foundational for tarball/export/import tooling.

## `manifest.go`
- **Purpose:** Defines OCI image manifest model (single-image metadata linking config and layers).
- **Important symbols/config:** `Manifest` with `specs.Versioned`, `MediaType`, `ArtifactType`, `Config Descriptor`, `Layers []Descriptor`, optional `Subject`, `Annotations`.
- **Dependencies:** `github.com/opencontainers/image-spec/specs-go`; local `Descriptor`.
- **Integration role:** Central object consumed by runtimes/registries to locate config JSON and ordered filesystem layers.
- **Risks:** Layer order is semantically significant; bad descriptors cause fetch/verify failures; incorrect `ArtifactType` can confuse artifact consumers.
- **Study notes:** Struct aligns directly to `application/vnd.oci.image.manifest.v1+json`.

## `mediatype.go`
- **Purpose:** Enumerates OCI media type constants for descriptors, manifests/index/config, layers, and deprecated non-distributable layers.
- **Important symbols/config:** `MediaTypeDescriptor`, `MediaTypeImageIndex`, `MediaTypeImageManifest`, `MediaTypeImageConfig`, `MediaTypeEmptyJSON`, `MediaTypeImageLayer*`, deprecated `MediaTypeImageLayerNonDistributable*`.
- **Dependencies:** None.
- **Integration role:** Shared identifiers used in descriptors and content negotiation across registry/storage/runtime components.
- **Risks:** Using wrong media type leads to parsing/dispatch failures; deprecated non-distributable types should not be emitted by new producers.
- **Study notes:** This file is a compatibility map; code elsewhere should branch behavior by these exact strings.

