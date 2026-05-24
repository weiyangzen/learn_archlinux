# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/manifest/docker_schema2_list.go

Source group: `group-037491-65aea2a74acf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/manifest/common.go`
- **Purpose:** Provides ambiguity-guard validation for manifest JSON by checking presence of “essential” fields against an allowed bitmask.
- **Important symbols/config:**
  - `AllowedManifestFields` bitmask enum (`AllowedFieldConfig`, `AllowedFieldFSLayers`, `AllowedFieldHistory`, `AllowedFieldLayers`, `AllowedFieldManifests`).
  - `ValidateUnambiguousManifestFormat(manifest, expectedMIMEType, allowed)` rejects manifests containing disallowed essential fields.
- **Dependencies:** `encoding/json`, `fmt`.
- **Integration role:** Called by format-specific parsers (e.g., schema2 list / OCI index loaders) after primary format checks to reject data that could be interpreted as another known format.
- **Risks/edge cases:**
  - Manual field list requires maintenance; new essential fields must be added here or ambiguity checks weaken.
  - JSON unmarshal behavior is intentionally case-sensitive via typed struct; protects against Go decoder case-insensitive matching surprises.
- **Study notes:** This is a defensive “second-pass” heuristic validator, not a full type detector.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/manifest/docker_schema2.go`
- **Purpose:** Defines Docker schema2 descriptor shape.
- **Important symbols/config:**
  - `Schema2Descriptor { MediaType, Size, Digest, URLs }`.
- **Dependencies:** `github.com/opencontainers/go-digest`.
- **Integration role:** Embedded by schema2 manifest-list descriptor types and used during list conversions/cloning.
- **Risks/edge cases:** Struct-only file; correctness depends on upstream JSON contract and digest validation by callers.
- **Study notes:** Publicly mirrored API type (`c/image/manifest.Schema2Descriptor`), so field compatibility is stable-sensitive.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/manifest/docker_schema2_list.go`
- **Purpose:** Implements Docker v2 schema2 manifest list model, parsing, editing, platform selection, cloning, and conversion to OCI index.
- **Important symbols/config:**
  - Data types: `Schema2PlatformSpec`, `Schema2ManifestDescriptor`, `Schema2ListPublic`, internal wrapper `Schema2List`.
  - Core methods: `Instances`, `Instance`, `UpdateInstances`, `EditInstances`, `ChooseInstance`, `Serialize`, `ConvertToMIMEType`, `Schema2ListPublicFromManifest`.
  - Conversion helpers: `ociPlatformFromSchema2PlatformSpec`, `schema2PlatformSpecFromOCIPlatform` (defined in OCI file).
  - Compression behavior: schema2 list reports gzip in `Instance()` and `ChooseInstanceByCompression` delegates to `ChooseInstance`.
- **Dependencies:** `encoding/json`, `fmt`, `slices`, `go-digest`, OCI spec v1, internal `platform` matching, compression types, `types.SystemContext`.
- **Integration role:** One of two concrete `List/ListPublic` implementations selected by `ListFromBlob`; interoperates with OCI implementation through conversion methods.
- **Risks/edge cases:**
  - `UpdateInstances` assumes update slice aligns with existing manifest order/length; mismatch risks incorrect target mapping.
  - Add operation currently requires non-nil platform; comments indicate expected but implicit invariants.
  - Error text in one path references `list.Manifests[i].MediaType` while editing by located index.
- **Study notes:** Uses deep-copy patterns (`slices.Clone`) to prevent shared backing-array mutation from external callers.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/manifest/errors.go`
- **Purpose:** Defines typed error for non-image OCI artifacts when image-specific operations are requested.
- **Important symbols/config:**
  - `NonImageArtifactError` (detected via `errors.As`).
  - `NewNonImageArtifactError(manifest *imgspecv1.Manifest)` chooses `ArtifactType` first, falls back to `Config.MediaType`.
  - Special constant `dockerV2Schema2ConfigMediaType` and special-case message for invalid mixed OCI+Docker config.
- **Dependencies:** `fmt`, OCI manifest spec types.
- **Integration role:** Error classification for callers needing to distinguish unsupported artifact-vs-image operations.
- **Risks/edge cases:**
  - Contains TODO/FIXME around duplicate media-type constant and uncertain long-term discrimination strategy.
  - Only stores `mimeType`, not richer context.
- **Study notes:** Intent is API-safe typing without exposing constructor publicly outside package boundaries.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/manifest/list.go`
- **Purpose:** Defines abstraction layer for manifest lists/indexes and dispatches parsing by MIME type.
- **Important symbols/config:**
  - Interfaces: `ListPublic` (stable public subset), `List` (internal superset).
  - Edit/update models: `ListUpdate`, `ListEdit`, `ListOp{Add,Update,Delete}`.
  - Parsers: `ListPublicFromBlob`, `ListFromBlob` with `NormalizedMIMEType` routing.
- **Dependencies:** `fmt`, `go-digest`, OCI spec v1, compression types, `types.SystemContext`.
- **Integration role:** Central contract binding OCI index and Docker schema2 list implementations under one polymorphic API.
- **Risks/edge cases:**
  - Unsupported single-image MIME types return explicit “not implemented as list” errors.
  - Unknown MIME falls through to unimplemented error with normalized type detail.
- **Study notes:** Interface comments document behavioral guarantees (e.g., `Serialize` not guaranteed byte-identical round-trip).

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/manifest/manifest.go`
- **Purpose:** Shared manifest utilities: MIME constants, MIME inference/normalization, digest handling, compression capability checks, reuse-condition matching.
- **Important symbols/config:**
  - MIME constants for Docker schema1/schema2/list and layer/config media types.
  - `GuessMIMEType`, `NormalizedMIMEType`, `Digest`, `DigestWithAlgorithm`, `MatchesDigest`.
  - Compression helpers: `CompressionAlgorithmIsUniversallySupported`, `MIMETypeSupportsCompressionAlgorithm`.
  - Reuse logic: `ReuseConditions`, `CandidateCompressionMatchesReuseConditions`.
- **Dependencies:** `encoding/json`, `slices`, `libtrust` (schema1 signature payload extraction), `go-digest`, OCI spec v1, compression types.
- **Integration role:** Foundational utility module used by list/image code for type routing, digest correctness (notably schema1 signed manifests), and compression-aware reuse decisions.
- **Risks/edge cases:**
  - `NormalizedMIMEType` defaults unknown values to schema1-signed for compatibility; may over-assume type.
  - `GuessMIMEType` includes heuristic branches for missing `mediaType` and OCI artifacts; comments acknowledge imperfect mixing of config/manifest media-type semantics.
  - Schema1 signature path depends on `libtrust` parsing behavior.
- **Study notes:** Compatibility-first design prioritizes surviving real-world registry quirks over strict typing.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/manifest/oci_index.go`
- **Purpose:** Implements OCI image index model with instance selection (platform + compression preference), edit/update operations, clone/serialize, and conversion to/from Docker schema2 list.
- **Important symbols/config:**
  - `OCI1InstanceAnnotationCompressionZSTD` annotation key/value.
  - Types: `OCI1IndexPublic` (wraps `imgspecv1.Index`), internal `OCI1Index`, `instanceCandidate`.
  - Key methods: `Instance`, `UpdateInstances`, `EditInstances`, `ChooseInstance`, `ChooseInstanceByCompression`, `Serialize`, `ConvertToMIMEType`, `OCI1IndexPublicFromManifest`.
  - Helper logic: annotation-to-compression mapping, `addCompressionAnnotations`, `instanceIsZstd`, `chooseInstance` ranking.
- **Dependencies:** `bytes`, `encoding/json`, `fmt`, `maps`, `math`, `runtime`, `slices`, OCI spec packages, internal `platform`, compression types, `types.SystemContext`.
- **Integration role:** Peer to schema2 list implementation under `List` interface; primary richer implementation supporting annotations/artifact type and compression-aware selection.
- **Risks/edge cases:**
  - Commented FIXME: compression annotation updates may not trigger resort in some update paths.
  - Sorting strategy currently binary (zstd vs non-zstd), not extensible to broader algorithm preference without refactor.
  - Conversion to schema2 list fills missing platform with `runtime.GOOS/GOARCH`, which is a host-default inference.
- **Study notes:** Strong defensive copying (`maps.Clone`, `slices.Clone`, `bytes.Clone`) prevents aliasing bugs; ambiguity validation is applied on parse via `ValidateUnambiguousManifestFormat`.

