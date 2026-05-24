# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/manifest/docker_schema2_list.go

Source group: `group-027974-324bba5f25ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/manifest/common.go`
- **Purpose:** Shared helpers for manifest implementations: layer formatting for inspect output and MIME-type transitions for compression/decompression edits.
- **Key symbols/config:** `compressionMIMETypeSet`, `mtsUncompressed`, `mtsUnsupportedMIMEType`, `updatedMIMEType`, `compressionVariantMIMEType`, `ManifestLayerCompressionIncompatibilityError`.
- **Dependencies:** `types.BlobInfo` compression fields (`CompressionOperation`, `CompressionAlgorithm`), `compressiontypes.Algorithm`, `logrus` (debug fallback logging).
- **Integration role:** Central policy engine used by schema-specific `UpdateLayerInfos` implementations to map media types across compression operations consistently.
- **Risks:** Sentinel values use empty string for both special key/value; guards prevent accidental matches, but this is subtle and easy to misuse in future tables. `Compress` with nil algorithm silently preserves original MIME (debug only), which may mask caller bugs.
- **Study notes:** Track all call sites of `updatedMIMEType` and confirm callers handle `ManifestLayerCompressionIncompatibilityError` distinctly from generic errors.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/manifest/docker_schema1.go`
- **Purpose:** Docker schema1 manifest model + parse/validate/normalize/update/inspect/convert logic.
- **Key symbols/config:** `Schema1`, `Schema1V1Compatibility`, `Schema1FromManifest`, `fixManifestLayers`, `UpdateLayerInfos`, `ToSchema2Config`, `ImageID`, `schema1CompressionMIMETypeSets` (gzip-only behavior via fake MIME type).
- **Dependencies:** Internal `manifest.ValidateUnambiguousManifestFormat`, Docker reference parsing, `versions.LessThan`, `set` for duplicate checks, custom regex validator for v1 IDs.
- **Integration role:** Legacy format support; normalizes schema1 history/layers, supports manifest updates, and bridges schema1 metadata into schema2-style config for stable ID computation.
- **Risks:** Layer/history ordering is inverted in multiple paths (`slices.Backward`, reverse indexing in updates), making off-by-one/order regressions likely. Non-consecutive duplicate IDs are hard-failed. Encryption mutations are explicitly unsupported.
- **Study notes:** Verify assumptions around `History[0]` as canonical config source and confirm downstream behavior when diffID count mismatches non-empty layers (not enforced here).

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/manifest/docker_schema2.go`
- **Purpose:** Docker schema2 manifest structs and behavior (parse, validate, mutate layers, inspect, compute image ID).
- **Key symbols/config:** `Schema2`, `Schema2Descriptor`, `Schema2Image`/config structs, `Schema2FromManifest`, `UpdateLayerInfos`, `schema2CompressionMIMETypeSets` (gzip supported, zstd marked unsupported), `CanChangeLayerCompression`.
- **Dependencies:** Internal manifest validation, shared MIME transition logic in `common.go`, schema2 media-type gate `SupportedSchema2MediaType`.
- **Integration role:** Main Docker v2s2 path for manifest-level edits and inspection; feeds config digest as image identity.
- **Risks:** Strict media-type validation can reject nonstandard-but-seen media types. Encryption operation changes are rejected entirely. Layer count must remain identical.
- **Study notes:** Compare this with OCI path to understand why OCI allows encryption mutations but schema2 does not.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/manifest/docker_schema2_list.go`
- **Purpose:** Public wrapper/alias layer for Docker manifest list operations.
- **Key symbols/config:** `Schema2List`, `Schema2ManifestDescriptor`, `Schema2ListFromComponents`, `Schema2ListFromManifest`, `Schema2ListClone`.
- **Dependencies:** `go.podman.io/image/v5/internal/manifest` public adapter types/functions.
- **Integration role:** Thin compatibility façade so callers use `manifest` package API without importing internal packages.
- **Risks:** Almost no local logic; behavior/risk lives in internal implementation.
- **Study notes:** For actual list mutation semantics, inspect `internal/manifest` equivalents (`Schema2ListPublic*`).

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/manifest/list.go`
- **Purpose:** Format-agnostic API surface for multi-image indexes/lists.
- **Key symbols/config:** `SupportedListMIMETypes` (Docker list + OCI index), `List` alias, `ListFromBlob`, `ConvertListToMIMEType`.
- **Dependencies:** OCI media-type constant from image-spec, internal list implementation.
- **Integration role:** Entry point for callers handling manifest lists generically and converting between Docker list and OCI index representations.
- **Risks:** MIME-type handling correctness depends on `manifestMIMEType` passed in; wrong type can route to wrong parser path.
- **Study notes:** Check how callers determine MIME type (header vs guess) before invoking `ListFromBlob`.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/manifest/manifest.go`
- **Purpose:** Central manifest package contract: constants, shared helpers, `Manifest` interface, and MIME-type dispatch.
- **Key symbols/config:** media-type constants, `Manifest` interface, `DefaultRequestedManifestMIMETypes`, `SupportedSchema2MediaType`, `FromBlob`, digest helpers, `AddDummyV2S1Signature`.
- **Dependencies:** internal `manifest` package for most heavy lifting, `libtrust` for schema1 dummy signature, OCI image-spec constants.
- **Integration role:** Primary public API for single-manifest operations and format routing (`Schema1`, `OCI1`, `Schema2`).
- **Risks:** `FromBlob` explicitly rejects list/index types as individual manifests. `SupportedSchema2MediaType` is named narrowly but accepts many Docker-related media types, which may confuse usage.
- **Study notes:** Trace callers of `NormalizedMIMEType` + `FromBlob` to ensure list types are routed to `list.go` API, not this path.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/manifest/oci.go`
- **Purpose:** OCI image manifest implementation with layer update logic including compression and optional encryption/decryption media-type transforms.
- **Key symbols/config:** `OCI1`, `OCI1FromManifest`, `UpdateLayerInfos`, `oci1CompressionMIMETypeSets` (gzip + zstd supported), `getEncryptedMediaType`, `getDecryptedMediaType`, `Inspect`, `ImageID`, `CanChangeLayerCompression`.
- **Dependencies:** OCI image-spec types, ocicrypt media-type constants, shared compression-MIME logic, internal non-image artifact error.
- **Integration role:** OCI equivalent of schema2 path, with extra cryptographic media-type transitions at manifest descriptor level.
- **Risks:** Encryption/decryption relies on string suffix conventions (`+encrypted`); unexpected vendor MIME extensions may fail. Non-image OCI artifacts are intentionally rejected for `Inspect`/`ImageID`.
- **Study notes:** Validate caller sequencing assumptions: decrypt adjustment, compression MIME update, then encrypt adjustment occurs in that fixed order.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/manifest/oci_index.go`
- **Purpose:** Public wrapper/alias for OCI index operations.
- **Key symbols/config:** `OCI1Index`, `OCI1IndexFromComponents`, `OCI1IndexFromManifest`, `OCI1IndexClone`.
- **Dependencies:** internal `manifest.OCI1IndexPublic*` APIs, OCI descriptor type.
- **Integration role:** Stable public API boundary over internal OCI index implementation.
- **Risks:** No local algorithmic logic; any behavioral issues are in internal implementation.
- **Study notes:** Read `internal/manifest` index methods for platform selection, instance updates, and serialization details.

