# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/manifest/docker_schema2_list.go

Source group: `group-035695-292a11ae738e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/manifest/common.go`
- **Purpose:** Shared helpers for manifest implementations (schema1/schema2/OCI) around layer inspection shaping and compression media-type transitions.
- **Important symbols/config:**
  - `layerInfosToStrings`, `imgInspectLayersFromLayerInfos`: normalize `LayerInfo` into inspect outputs.
  - `compressionMIMETypeSet`, `mtsUncompressed`, `mtsUnsupportedMIMEType`: table-driven mapping from compression algorithm name to MIME variant.
  - `compressionVariantMIMEType`, `updatedMIMEType`: core logic for applying `types.BlobInfo` compression edits.
  - `ManifestLayerCompressionIncompatibilityError`: typed error used to signal “format supports variants, but requested variant is invalid”.
- **Dependencies:** `compressiontypes.Algorithm` naming (`BaseVariantName`), `types.BlobInfo` compression ops (`PreserveOriginal`, `Compress`, `Decompress`), `logrus` for debug fallback.
- **Integration role:** Central policy layer used by schema-specific `UpdateLayerInfos` to keep behavior consistent across manifest formats.
- **Risks:** dual use of `""` for both `mtsUncompressed` and `mtsUnsupportedMIMEType` is subtle; handling relies on map key vs map value context. Missing compression algorithm on `Compress` silently falls back to original MIME type (debug log only).
- **Study notes:** trace callers of `updatedMIMEType` to understand per-format compatibility boundaries and where typed incompatibility errors are intentionally propagated.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/manifest/docker_schema1.go`
- **Purpose:** Docker schema1 manifest model, parsing/validation, layer update rules, inspect projection, schema1->schema2 config conversion, and image ID derivation.
- **Important symbols/config:**
  - Types: `Schema1`, `Schema1FSLayers`, `Schema1History`, `Schema1V1Compatibility`.
  - `Schema1FromManifest` + `initialize` + `fixManifestLayers`: enforce invariants and collapse consecutive duplicate IDs.
  - `LayerInfos`: returns reverse `FSLayers` order (root-first) and preserves semantic duplicates/empty layers.
  - `schema1CompressionMIMETypeSets`: fake schema2 layer MIME mapping used solely to validate allowed compression operations (gzip only; zstd unsupported).
  - `ToSchema2Config` / `ImageID`: convert compat config + history/rootfs and hash resulting config.
- **Dependencies:** `internal/manifest` validation, `reference.Named`, `set`, `regexp` for 64-hex ID checks, Docker version compare (`moby/.../versions`), common compression helper.
- **Integration role:** Legacy manifest compatibility path, especially for pull/push conversion workflows and inspection.
- **Risks:** schema1 quirks are high-fragility (history/layer length coupling, parent chain correctness, duplicate ID handling). Update rejects crypto changes entirely. Conversion assumes caller-supplied `diffIDs` correctness.
- **Study notes:** verify assumptions around `fixManifestLayers` and index alignment with `ExtractedV1Compatibility` when debugging schema1 conversion bugs.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/manifest/docker_schema2.go`
- **Purpose:** Docker schema2 manifest representation and operations (parse, validate, layer mutation, inspect, image ID).
- **Important symbols/config:**
  - `Schema2` struct (`ConfigDescriptor`, `LayersDescriptors`).
  - `Schema2FromManifest`: JSON parse + field-shape validation + media type whitelist check for manifest and each layer.
  - `schema2CompressionMIMETypeSets`: allowed MIME transitions; gzip supported, zstd marked unsupported for schema2 layers/foreign layers.
  - `UpdateLayerInfos`: enforces count stability, media-type validity, compression compatibility, and forbids crypto-operation change.
  - `ImageID`: returns config digest encoded.
- **Dependencies:** `internal/manifest.Schema2Descriptor`, `SupportedSchema2MediaType` from package, shared `updatedMIMEType`, config parsing into `Schema2Image`.
- **Integration role:** Main Docker v2s2 single-image manifest implementation used by copy/inspect/update flows.
- **Risks:** strict MIME whitelist can reject non-standard but seen-in-wild media types; crypto ops unsupported here (must use OCI for encryption workflows).
- **Study notes:** compare with OCI path to understand where compression/encryption capabilities diverge by format.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/manifest/docker_schema2_list.go`
- **Purpose:** Thin public wrappers/aliases for Docker schema2 manifest list operations implemented in `internal/manifest`.
- **Important symbols/config:** `Schema2PlatformSpec`, `Schema2ManifestDescriptor`, `Schema2List` aliases; constructors/cloners/from-manifest functions delegate directly.
- **Dependencies:** `go.podman.io/image/v5/internal/manifest`.
- **Integration role:** API-surface adapter exposing list functionality without duplicating implementation.
- **Risks:** behavior is almost entirely opaque here; correctness depends on internal package.
- **Study notes:** for functional behavior, read `internal/manifest` list public type methods rather than this file.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/manifest/list.go`
- **Purpose:** Format-agnostic manifest-list entrypoints and supported MIME declarations.
- **Important symbols/config:**
  - `SupportedListMIMETypes`: Docker list + OCI index.
  - Type aliases: `List`, `ListUpdate`.
  - `ListFromBlob`, `ConvertListToMIMEType`: public helpers forwarding to internal implementation.
- **Dependencies:** OCI image-spec media type constants; `internal/manifest` list-public API.
- **Integration role:** Unified interface used by higher layers for multi-arch/multi-platform list handling.
- **Risks:** conversion semantics and validation are hidden behind internal package; caller must provide correct MIME context.
- **Study notes:** map where `ListUpdate` is consumed to understand per-instance update capabilities and constraints.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/manifest/manifest.go`
- **Purpose:** Central manifest package API: constants, interfaces, MIME helpers, digest helpers, and `FromBlob` dispatcher across schema1/schema2/OCI.
- **Important symbols/config:**
  - Media type constants re-exported from `internal/manifest`.
  - `Manifest` interface (`ConfigInfo`, `LayerInfos`, `UpdateLayerInfos`, `ImageID`, `Inspect`, `Serialize`).
  - `SupportedSchema2MediaType` whitelist includes zstd media type with partial-support warning.
  - `DefaultRequestedManifestMIMETypes` request priority order.
  - `FromBlob`: normalizes MIME then constructs concrete manifest type; rejects list types as single manifests.
  - `MIMETypeSupportsEncryption`: only OCI image manifest returns true.
- **Dependencies:** `internal/manifest` for normalization/digest/mime guessing; `libtrust` for schema1 dummy signature.
- **Integration role:** Primary external contract and router for all manifest operations in this vendor module.
- **Risks:** whitelist maintenance burden; mismatch between server-reported MIME and normalized MIME can alter dispatch path; schema1 dummy signing uses transient key (acceptable by design but non-verifying).
- **Study notes:** this file is the best starting point for call-graph entry and capability checks by format.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/manifest/oci.go`
- **Purpose:** OCI image manifest implementation, including layer updates with compression + encryption/decryption media-type handling.
- **Important symbols/config:**
  - `OCI1` wraps `imgspecv1.Manifest`.
  - `oci1CompressionMIMETypeSets`: supports uncompressed/gzip/zstd for distributable and nondistributable layers.
  - `UpdateLayerInfos`: applies decrypt -> compression transition -> encrypt pipeline based on `types.BlobInfo.CryptoOperation` and compression fields.
  - `getEncryptedMediaType`/`getDecryptedMediaType`: suffix-based `+encrypted` handling with constrained allowed base media types.
  - `Inspect`/`ImageID` guard against non-image artifacts (`Config.MediaType != image config`) via `NonImageArtifactError`.
- **Dependencies:** OCI image spec types, ocicrypt media type constants, shared compression helper, internal manifest validation/error type.
- **Integration role:** Feature-rich manifest path for OCI (especially encryption support unavailable in Docker schema2 path).
- **Risks:** encryption media-type logic is string/suffix based and intentionally narrow; unsupported combinations fail late during update. Non-image artifact behavior intentionally errors in inspect/imageID flows.
- **Study notes:** pay attention to artifact-vs-image branching; many callers may incorrectly assume all OCI manifests are inspectable images.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/manifest/oci_index.go`
- **Purpose:** Thin public wrappers/aliases for OCI index operations from `internal/manifest`.
- **Important symbols/config:** `OCI1Index` alias and simple constructor/clone/parser forwarding helpers.
- **Dependencies:** OCI descriptor type + `internal/manifest` OCI index public API.
- **Integration role:** Public façade for OCI multi-image index handling.
- **Risks:** minimal local logic; behavior/risk concentrated in internal implementation.
- **Study notes:** inspect `internal/manifest` OCI index methods for selection/update/conversion semantics.

