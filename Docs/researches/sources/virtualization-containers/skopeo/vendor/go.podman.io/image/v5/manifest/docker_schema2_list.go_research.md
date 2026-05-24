# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/manifest/docker_schema2_list.go

Source group: `group-037505-4bd864ea5a83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Work Item `group-037505-4bd864ea5a83`

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/manifest/common.go`
- **Purpose:** Shared manifest utilities for layer-to-inspect conversion and compression MIME-type transitions.
- **Important symbols/configuration:** `compressionMIMETypeSet`, `mtsUncompressed`, `mtsUnsupportedMIMEType`, `compressionVariantMIMEType`, `updatedMIMEType`, `ManifestLayerCompressionIncompatibilityError`, `layerInfosToStrings`, `imgInspectLayersFromLayerInfos`.
- **Dependencies:** `compressiontypes` (algorithm naming), `types.BlobInfo`/`types.ImageInspectLayer`, `logrus` for debug fallback.
- **Integration role:** Central decision engine used by schema-specific `UpdateLayerInfos` implementations to keep compression/media-type behavior consistent.
- **Risks:** Empty-string sentinel is reused for both “uncompressed key” and “unsupported MIME value”; `types.Compress` without algorithm silently keeps original MIME type (debug log only); callers must distinguish typed incompatibility errors from generic unsupported MIME errors.
- **Study notes:** Track call sites that branch on `ManifestLayerCompressionIncompatibilityError` and verify fallback behavior in conversion flows.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/manifest/docker_schema1.go`
- **Purpose:** Docker schema1 manifest model, parser, validator/normalizer, inspector, and schema1->schema2 config conversion.
- **Important symbols/configuration:** `Schema1`, `Schema1V1Compatibility`, `Schema1FromManifest`, `initialize`, `fixManifestLayers`, `UpdateLayerInfos`, `ToSchema2Config`, `ImageID`, `schema1CompressionMIMETypeSets` with `fakeSchema1MIMEType`.
- **Dependencies:** `internal/manifest` validation helpers, Docker `reference`, `versions` comparison, `set` for duplicate-ID detection, `regexp` for v1 ID format, shared `updatedMIMEType`.
- **Integration role:** Legacy-format support path for read/inspect/update/serialize; bridges schema1 history into schema2-compatible config+ID logic.
- **Risks:** Tight coupling between `History` and `ExtractedV1Compatibility`; strict parent/ID validation may reject malformed historical images; layer order reversal logic is easy to misuse; encryption mutation explicitly unsupported.
- **Study notes:** Focus on duplicate-ID handling semantics (consecutive vs non-consecutive), and on assumptions around `diffIDs` count vs non-empty layers in `ToSchema2Config`.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/manifest/docker_schema2.go`
- **Purpose:** Docker schema2 manifest structures and operations (parse, validate, mutate layers, inspect, compute image ID).
- **Important symbols/configuration:** `Schema2`, `Schema2Descriptor`, `Schema2FromManifest`, `schema2CompressionMIMETypeSets`, `UpdateLayerInfos`, `Inspect`, `ImageID`, `CanChangeLayerCompression`.
- **Dependencies:** `internal/manifest` format checks, `SupportedSchema2MediaType`, shared compression logic from `common.go`, `types` inspect/blob types.
- **Integration role:** Primary Docker v2s2 path for manifest manipulation and inspection with config blob lookup.
- **Risks:** Compression support intentionally limited (zstd mapped unsupported); `UpdateLayerInfos` depends on original layer media type validity; crypto operation changes are rejected.
- **Study notes:** Compare media-type policy here vs OCI implementation, especially if conversion pipelines request zstd or encrypted layers.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/manifest/docker_schema2_list.go`
- **Purpose:** Public wrapper/alias layer for Docker schema2 manifest list types.
- **Important symbols/configuration:** `Schema2PlatformSpec`, `Schema2ManifestDescriptor`, `Schema2List`, `Schema2ListFromComponents`, `Schema2ListClone`, `Schema2ListFromManifest`.
- **Dependencies:** `internal/manifest` list-public constructors/cloners/parsers.
- **Integration role:** Stable external API shim; defers all real behavior to internal package.
- **Risks:** Semantics and validation are opaque here; behavior drift is possible if internal types change.
- **Study notes:** For behavioral analysis, inspect corresponding `internal/manifest` implementations.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/manifest/list.go`
- **Purpose:** Generic manifest-list API surface and supported list MIME-type declaration.
- **Important symbols/configuration:** `SupportedListMIMETypes`, `List` alias, `ListUpdate` alias, `ListFromBlob`, `ConvertListToMIMEType`.
- **Dependencies:** OCI image-spec media type constant, `internal/manifest` list public API.
- **Integration role:** Entry point for callers that handle multi-arch lists without format-specific branching.
- **Risks:** Supported type list is explicit and must be maintained; relies on internal parser/converter for correctness and error detail.
- **Study notes:** Validate how callers select `manifestMIMEType` when blobs are ambiguous or normalized upstream.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/manifest/manifest.go`
- **Purpose:** Core manifest package facade: constants, MIME helpers, digest/signature helpers, interface definitions, top-level manifest dispatch.
- **Important symbols/configuration:** MIME type constants, `SupportedSchema2MediaType`, `DefaultRequestedManifestMIMETypes`, `Manifest` interface, `FromBlob`, `AddDummyV2S1Signature`, `MIMETypeIsMultiImage`, `MIMETypeSupportsEncryption`.
- **Dependencies:** `internal/manifest` for heavy lifting, `libtrust` for dummy schema1 signatures, digest/image-spec/types packages.
- **Integration role:** Main public contract used across transports/conversion code; normalizes format handling and utility behavior.
- **Risks:** Strict whitelist in `SupportedSchema2MediaType` may reject future/extension media types; `FromBlob` intentionally refuses list-as-manifest use; schema1 dummy signature introduces non-deterministic signing data.
- **Study notes:** Map `FromBlob` callers to ensure list MIME types are routed to list APIs, not single-manifest APIs.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/manifest/oci.go`
- **Purpose:** OCI image manifest implementation with layer updates supporting compression and encryption media-type transitions.
- **Important symbols/configuration:** `OCI1`, `OCI1FromManifest`, `oci1CompressionMIMETypeSets`, `UpdateLayerInfos`, `getEncryptedMediaType`, `getDecryptedMediaType`, `Inspect`, `ImageID`, `CanChangeLayerCompression`.
- **Dependencies:** OCI image-spec types, ocicrypt media-type constants, `internal/manifest` for non-image artifact errors, shared compression logic.
- **Integration role:** OCI-native path for inspect/update/serialize; includes artifact-aware safeguards.
- **Risks:** Encryption/decryption mapping is suffix-based and limited to specific base media types; non-image artifacts are rejected for `Inspect`/`ImageID`/compression-change checks; caller sequencing of crypto vs compression flags matters.
- **Study notes:** Examine conversion callers that set both compression and crypto operations to confirm intended order (decrypt -> recompress -> encrypt).

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/manifest/oci_index.go`
- **Purpose:** Public wrapper/alias layer for OCI image index types.
- **Important symbols/configuration:** `OCI1Index`, `OCI1IndexFromComponents`, `OCI1IndexClone`, `OCI1IndexFromManifest`.
- **Dependencies:** `internal/manifest` OCI index public helpers; OCI descriptor type.
- **Integration role:** Exposes OCI index creation/clone/parse through stable manifest package API.
- **Risks:** No local validation logic; all correctness and compatibility behavior is delegated internally.
- **Study notes:** Pair with internal OCI index update/selection logic when researching platform resolution behavior.

