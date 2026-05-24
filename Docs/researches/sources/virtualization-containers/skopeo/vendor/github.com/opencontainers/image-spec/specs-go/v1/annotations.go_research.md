# Research: sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/specs-go/v1/annotations.go

Source group: `group-037371-06967672fb6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/specs-go/v1/annotations.go`
- **Purpose:** Defines canonical OCI annotation key strings (`org.opencontainers.image.*`) used in manifests/descriptors/config metadata.
- **Important symbols/config:** `AnnotationCreated`, `AnnotationSource`, `AnnotationVersion`, `AnnotationRevision`, `AnnotationRefName`, `AnnotationBaseImageDigest`, `AnnotationBaseImageName`, etc.
- **Dependencies:** None (constant-only file).
- **Integration role:** Shared vocabulary for producers/consumers so metadata is machine-recognizable and portable across registries/tools.
- **Risks:** Annotation values are mostly freeform; malformed timestamps/licenses/URLs reduce interoperability. `AnnotationRefName` has scope guidance (descriptor in `index.json`) that can be misapplied.
- **Study notes:** Treat these as spec-level keys; avoid inventing near-duplicate keys unless vendor-specific namespace is intentional.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/specs-go/v1/config.go`
- **Purpose:** Defines OCI image configuration model (`Image`, `ImageConfig`, `RootFS`, `History`) for `application/vnd.oci.image.config.v1+json`.
- **Important symbols/config:** Runtime defaults in `ImageConfig` (`User`, `Env`, `Entrypoint`, `Cmd`, `Volumes`, `Labels`, `StopSignal`), content graph in `RootFS.DiffIDs`, provenance in `History`, top-level `Image` embedding `Platform`.
- **Dependencies:** `time.Time`; `github.com/opencontainers/go-digest` (`digest.Digest`); local `Platform` type from `descriptor.go`.
- **Integration role:** Connects manifest `config` descriptor payload to runtime/container setup and layer provenance.
- **Risks:** `ArgsEscaped` is deprecated legacy Windows behavior; misuse can break command parsing. `created`/history timestamps are optional pointers, so nil handling matters. JSON tag `config,omitzero` requires awareness of serializer behavior.
- **Study notes:** Understand distinction: `RootFS.DiffIDs` are uncompressed layer content hashes, not registry blob digests.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/specs-go/v1/descriptor.go`
- **Purpose:** Core content-addressed reference type (`Descriptor`) plus platform tuple (`Platform`).
- **Important symbols/config:** `Descriptor` fields (`MediaType`, `Digest`, `Size`, optional `URLs`, `Annotations`, inline `Data`, optional `Platform`, `ArtifactType`); `DescriptorEmptyJSON` predefined `{}` blob descriptor.
- **Dependencies:** `github.com/opencontainers/go-digest`; `MediaTypeEmptyJSON` from `mediatype.go`.
- **Integration role:** Fundamental edge type used by manifests/indexes/config references and artifact associations.
- **Risks:** Digest/size/mediaType mismatches are integrity failures. `Data` embedding can bypass fetch path; consumers must still validate digest. `Platform` should only accompany manifest references.
- **Study notes:** `DescriptorEmptyJSON` is a canonical utility for “empty content” links (size `2`, digest fixed).

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/specs-go/v1/index.go`
- **Purpose:** Defines OCI image index (multi-platform manifest list / artifact index).
- **Important symbols/config:** `Index` with embedded `specs.Versioned`, `MediaType`, `ArtifactType`, `Manifests []Descriptor`, optional `Subject`, optional `Annotations`.
- **Dependencies:** `github.com/opencontainers/image-spec/specs-go` (`Versioned`); local `Descriptor`.
- **Integration role:** Top-level entry for selecting platform-specific manifests and linking related artifacts.
- **Risks:** Wrong `Manifests` descriptors (platform/mediaType/digest) break pulls/resolution. `Subject` semantics can be misused if association graph is not understood.
- **Study notes:** This is the structure behind OCI “manifest lists” behavior.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/specs-go/v1/layout.go`
- **Purpose:** Defines OCI image layout filesystem constants and layout file structure.
- **Important symbols/config:** `ImageLayoutFile` (`oci-layout`), `ImageLayoutVersion` (`1.0.0`), `ImageIndexFile` (`index.json`), `ImageBlobsDir` (`blobs`), and `ImageLayout{Version}`.
- **Dependencies:** None.
- **Integration role:** Maps spec objects to on-disk OCI layout directory format.
- **Risks:** Hardcoded paths/version must match actual layout; mismatch causes tooling to reject layout roots.
- **Study notes:** Minimal file but operationally critical for local OCI artifacts/tarball unpacking.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/specs-go/v1/manifest.go`
- **Purpose:** Defines OCI image manifest schema (`application/vnd.oci.image.manifest.v1+json`).
- **Important symbols/config:** `Manifest` with `Versioned`, `MediaType`, `ArtifactType`, required `Config Descriptor`, required `Layers []Descriptor`, optional `Subject`, optional `Annotations`.
- **Dependencies:** `github.com/opencontainers/image-spec/specs-go` (`Versioned`); local `Descriptor`.
- **Integration role:** Primary document binding config object and ordered layer descriptors into a runnable image or artifact envelope.
- **Risks:** Layer ordering errors change filesystem result. Incorrect `Config` descriptor invalidates runtime config lookup. `ArtifactType` vs image semantics must be consistent.
- **Study notes:** Closely coupled with `config.go` and `mediatype.go`; digest correctness is the trust boundary.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/specs-go/v1/mediatype.go`
- **Purpose:** Central registry of OCI media type string constants for descriptors, manifests, indexes, configs, and layer compressions.
- **Important symbols/config:** `MediaTypeImageManifest`, `MediaTypeImageIndex`, `MediaTypeImageConfig`, layer types (`...tar`, `...tar+gzip`, `...tar+zstd`), deprecated nondistributable variants, `MediaTypeEmptyJSON`.
- **Dependencies:** None.
- **Integration role:** Ensures all descriptors/manifests declare spec-compliant content types for dispatch/validation.
- **Risks:** Wrong media type selection causes consumer incompatibility. Deprecated nondistributable types are still parsed but should not be newly produced.
- **Study notes:** Media type drives downstream behavior (decompression, parsing, policy), so constant choice is not cosmetic.

