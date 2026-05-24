# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/manifest/docker_schema2_list.go

Source group: `group-027960-8140bf524c61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/manifest/common.go`

- **Purpose**: Defensive ambiguity check for manifest JSON. `ValidateUnambiguousManifestFormat` rejects payloads that contain “essential” fields from formats other than the caller-expected one.
- **Important symbols/config**:
  - `AllowedManifestFields` bitmask (`AllowedFieldConfig`, `AllowedFieldFSLayers`, `AllowedFieldHistory`, `AllowedFieldLayers`, `AllowedFieldManifests`).
  - `AllowedFieldFirstUnusedBit` sentinel for internal validity check.
- **Dependencies**: `encoding/json`, `fmt`.
- **Integration role**: Called by format-specific parsers (e.g., Schema2 list / OCI index loaders) after top-level format checks to catch mixed/ambiguous blobs.
- **Risks**:
  - Field list is manual; adding new manifest formats/critical fields requires updating this struct and checks.
  - Relies on caller doing non-heuristic/type/version checks first; otherwise errors may be less user-friendly.
- **Study notes**: The private decode struct is intentional to avoid Go’s case-insensitive matching masking ambiguity.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/manifest/docker_schema2.go`

- **Purpose**: Defines Docker schema2 descriptor model.
- **Important symbols/config**:
  - `Schema2Descriptor` fields: `MediaType`, `Size`, `Digest`, optional `URLs`.
- **Dependencies**: `github.com/opencontainers/go-digest`.
- **Integration role**: Embedded by schema2 list descriptor types and conversion paths between OCI index and schema2 list.
- **Risks**: Minimal; pure data type.
- **Study notes**: Marked as publicly mirrored type in external API layer.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/manifest/docker_schema2_list.go`

- **Purpose**: Full implementation of Docker v2 schema2 manifest list behavior (parse, inspect, edit, select platform instance, serialize, convert).
- **Important symbols/config**:
  - Types: `Schema2PlatformSpec`, `Schema2ManifestDescriptor`, `Schema2ListPublic`, `Schema2List`.
  - Key methods: `ChooseInstance`, `UpdateInstances`, `EditInstances`, `ConvertToMIMEType`, `ToOCI1Index`, constructors/cloners/from-manifest.
  - Uses `DockerV2ListMediaType` and `ValidateUnambiguousManifestFormat(..., AllowedFieldManifests)`.
- **Dependencies**:
  - OCI types (`imgspecv1`), digest, internal platform matcher, compression types, `types.SystemContext`, `slices`.
- **Integration role**:
  - One branch of the polymorphic `List`/`ListPublic` abstraction.
  - Interoperates with OCI index conversion and shared list-edit pipeline (`ListEdit`, `ListOp*`).
- **Risks**:
  - `UpdateInstances` assumes update slice aligns by index with current manifests; no explicit length check before indexing.
  - `ListOpAdd` rejects nil platform; behavior depends on callers preparing platform data.
  - Schema2 compression handling is simplified (`Instance` reports gzip).
- **Study notes**: `cannotModifyManifest` currently unused in schema2 edits (all edits treated as unavoidable).

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/manifest/errors.go`

- **Purpose**: Defines artifact-vs-image specific error surface for image-only operations.
- **Important symbols/config**:
  - `NonImageArtifactError` (type-detectable via `errors.As`).
  - `NewNonImageArtifactError` picks message type from `ArtifactType`, fallback `Config.MediaType`.
  - Special-case constant `dockerV2Schema2ConfigMediaType` for mixed invalid OCI+Docker config.
- **Dependencies**: `imgspecv1.Manifest`, `fmt`.
- **Integration role**: Lets callers distinguish non-image artifacts from generic failures when attempting image-specific logic.
- **Risks**:
  - Duplicate config media type constant (explicit FIXME).
  - Error carries only one string (`mimeType`), limited structured diagnostics.
- **Study notes**: Comments document known ecosystem edge cases (artifacts using image config media type).

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/manifest/list.go`

- **Purpose**: Defines manifest-list abstraction interfaces and shared edit/update data structures; dispatches parsing by MIME type.
- **Important symbols/config**:
  - Interfaces: `ListPublic`, `List`.
  - Mutation models: `ListUpdate`, `ListEdit`, `ListOp` (`Add`, `Update`, `Delete`).
  - Parsers: `ListPublicFromBlob`, `ListFromBlob` with `NormalizedMIMEType` dispatch.
- **Dependencies**: digest, OCI platform type, compression types, system context.
- **Integration role**: Core polymorphic contract implemented by `Schema2List` and `OCI1Index`.
- **Risks**:
  - `ListFromBlob` treats unknown/normalized non-list types as errors; behavior depends heavily on upstream MIME normalization.
  - Delete operations require caller ordering (high-to-low index) to avoid shifting bugs.
- **Study notes**: `ChooseInstanceByCompression` is part of internal `List` but not public subset, preserving API stability.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/manifest/manifest.go`

- **Purpose**: Shared manifest utilities/constants: media types, MIME guessing/normalization, digesting, compression capability checks, reuse-condition matching.
- **Important symbols/config**:
  - MIME constants for Docker schema1/schema2/list and layer/config types.
  - `GuessMIMEType`, `NormalizedMIMEType`, `Digest`, `DigestWithAlgorithm`, `MatchesDigest`.
  - Compression helpers: `MIMETypeSupportsCompressionAlgorithm`, `CompressionAlgorithmIsUniversallySupported`.
  - Reuse filter: `ReuseConditions`, `CandidateCompressionMatchesReuseConditions`.
- **Dependencies**: `libtrust` (schema1 signed payload extraction), OCI v1 types, digest, compression types, `slices`.
- **Integration role**:
  - Central compatibility/heuristic logic used by list/image loaders and layer-reuse decision paths.
  - Normalization affects parser selection in `ListFromBlob`.
- **Risks**:
  - `GuessMIMEType` uses heuristics and can classify artifacts as image manifests in ambiguous cases.
  - `NormalizedMIMEType` defaults unknown values to schema1 signed type for compatibility; may mask upstream content-type issues.
  - Compression support matrix is intentionally narrow (gzip universal, zstd OCI-manifest-specific).
- **Study notes**: Several FIXMEs indicate known architectural debt (media-type packaging, mixed media-type handling).

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/manifest/oci_index.go`

- **Purpose**: OCI image index implementation parallel to schema2 list, with richer annotation/compression-aware selection and edits.
- **Important symbols/config**:
  - Types: `OCI1IndexPublic`, `OCI1Index`, `instanceCandidate`.
  - Annotation constants: `OCI1InstanceAnnotationCompressionZSTD`, value `"true"`.
  - Key methods: `chooseInstance` (platform + compression preference), `EditInstances`, conversion to/from schema2 list, deep clone helpers.
  - Utility helpers: `annotationsToCompressionAlgorithmNames`, `addCompressionAnnotations`, `instanceIsZstd`, platform/descriptor clone converters.
- **Dependencies**:
  - OCI specs (`imgspec`, `imgspecv1`), digest, platform matcher, compression types, `types.SystemContext`, `maps`, `slices`, `runtime`, `math`.
- **Integration role**:
  - Second concrete `List` implementation; used when MIME resolves to OCI index.
  - Bridges OCI and Docker list formats (`ToSchema2List`, `ToOCI1Index` identity clone).
  - Implements compression preference semantics (`preferGzip`) not present in schema2 selection.
- **Risks**:
  - Annotation update path notes FIXME: compression annotation changes may not trigger re-sort in some update scenarios.
  - `UpdateInstances` indexes `index.Manifests[i]` without explicit length precheck.
  - Conversion to schema2 injects host `GOOS/GOARCH` when descriptor platform is nil, which may be surprising.
- **Study notes**:
  - Sorting keeps non-zstd before zstd after add/annotation updates; selection logic can still prefer zstd unless `preferGzip=true`.
  - Clone functions are deliberately deep to avoid shared backing arrays/maps in mutable API flows.

