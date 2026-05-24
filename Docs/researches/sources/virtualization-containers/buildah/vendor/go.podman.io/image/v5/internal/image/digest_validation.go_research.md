# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/image/digest_validation.go

Source group: `group-027952-322032bde660`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/image/digest_validation.go`
- **Purpose:** Central digest guard for fetched blobs; ensures bytes match an expected digest before trust/use.
- **Important symbols/config:** `validateBlobAgainstDigest(blob, expectedDigest)` checks non-empty digest, format (`Validate()`), algorithm support (`Available()`), and exact computed match.
- **Dependencies:** `github.com/opencontainers/go-digest`, `fmt`.
- **Integration role:** Used by manifest handlers (`schema2`/`oci1`) when loading config blobs from remote sources.
- **Risks:** Rejects unsupported algorithms outright; any caller depending on non-supported digest types fails hard.
- **Study notes:** Good security boundary; digest verification is explicit and reusable.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/image/docker_list.go`
- **Purpose:** Resolve Docker schema2 manifest list into a concrete platform manifest instance.
- **Important symbols/config:** `manifestSchema2FromManifestList` parses list, `ChooseInstance(sys)`, fetches selected manifest, re-validates digest via `manifest.MatchesDigest`.
- **Dependencies:** `internal/manifest`, `types.ImageSource`, `types.SystemContext`.
- **Integration role:** Called from MIME dispatcher when top-level manifest is Docker list media type.
- **Risks:** Platform selection errors bubble up; digest mismatch indicates tampering or registry inconsistency.
- **Study notes:** Mirrors OCI index flow in `oci_index.go`; both enforce post-fetch digest verification.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/image/docker_schema1.go`
- **Purpose:** Schema1 manifest implementation of `genericManifest`, including update and conversion paths.
- **Important symbols/config:** `manifestSchema1` wrapper; `UpdatedImage`; `convertToManifestSchema2`; `convertToManifestOCI1`; `UpdatedImageNeedsLayerDiffIDs` true for schema2/OCI conversion.
- **Dependencies:** `manifest` package schema1 helpers, `reference`, `types`, OCI image-spec types, `go-digest`.
- **Integration role:** Handles legacy Docker v2s1 images while enabling conversion to modern formats.
- **Risks:** Legacy quirks (embedded name/tag, duplicated layers, throwaway layers) can cause subtle mapping bugs; conversion depends on layer/history count consistency and optional `LayerDiffIDs`.
- **Study notes:** Conversion loop reverses schema1 history/fslayers into schema2 order and synthesizes config descriptor digest from generated config JSON.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/image/docker_schema2.go`
- **Purpose:** Schema2 manifest implementation, config retrieval/validation, inspect, and conversion to OCI/schema1.
- **Important symbols/config:** `manifestSchema2` struct (`src`, cached `configBlob`, parsed manifest); `ConfigBlob` reads with `iolimits.MaxConfigBodySize` and digest validation; constants `GzippedEmptyLayer` and `GzippedEmptyLayerDigest`; conversion helpers `convertToManifestOCI1`, `convertToManifestSchema1`, `v1IDFromBlobDigestAndComponents`, `v1ConfigFromConfigJSON`.
- **Dependencies:** `manifest`, `types`, `none.NoCache`, `iolimits`, `reference`, `logrus`, `go-digest`, OCI spec.
- **Integration role:** Main Docker v2s2 path for parse/edit/convert; transitive bridge between OCI and schema1.
- **Risks:** Schema1 conversion may upload an empty layer to destination; assumes history/layer relationships are coherent; unknown media types fail conversion.
- **Study notes:** Uses `memoryImageFromManifest` for immutable-style updates; `UpdatedImage` performs conversion first, then re-applies edits.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/image/manifest.go`
- **Purpose:** Defines internal manifest abstraction and dispatch/conversion utilities shared across formats.
- **Important symbols/config:** `genericManifest` interface; `manifestInstanceFromBlob` MIME switch; `manifestConvertFn`; `convertManifestIfRequiredWithUpdate`.
- **Dependencies:** `manifest` MIME normalization, `types`, `reference`, OCI spec.
- **Integration role:** Core orchestration layer that unifies schema1/schema2/OCI/index/list behavior under one interface.
- **Risks:** Unsupported `ManifestMIMEType` yields hard error; recursive `UpdatedImage` re-application relies on converters adjusting options correctly.
- **Study notes:** Conversion helper clones `options`, converts once, then clears `ManifestMIMEType` and re-runs updates on converted image.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/image/memory.go`
- **Purpose:** In-memory `types.Image` wrapper for updated/converted manifests.
- **Important symbols/config:** `memoryImage` embeds `genericManifest`; cached `serializedManifest`; `Signatures()` intentionally unsupported.
- **Dependencies:** `types`, `context`, `errors`.
- **Integration role:** Return type for `UpdatedImage` operations across manifest implementations.
- **Risks:** Not a full image container (no blob access, no reference identity); callers expecting source-backed behaviors can fail.
- **Study notes:** `Manifest()` lazily serializes once; `LayerInfosForCopy()` returns nil (no override data).

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/image/oci.go`
- **Purpose:** OCI image manifest implementation with update and conversion to Docker schemas.
- **Important symbols/config:** `manifestOCI1` (`src`, cached `configBlob`, `m`); `ConfigBlob` with size+digest checks; `OCIConfig` rejects non-image artifacts; `layerEditsOfOCIOnlyFeatures`; `convertToManifestSchema2`; `convertToManifestSchema1`; `SupportsEncryption` true.
- **Dependencies:** OCI spec + encrypted media types (`ocicrypt/spec`), `internal/manifest` non-image artifact error, `manifest`, `types`, `iolimits`, `none.NoCache`, `slices`.
- **Integration role:** Canonical OCI path and compatibility bridge to Docker formats.
- **Risks:** Docker conversion rejects encrypted and zstd-only OCI layer media types unless pre-edited/decrypted; artifact manifests cannot be treated as images.
- **Study notes:** Pre-conversion OCI-only edits are a key design: decrypt/zstd normalization happens before Docker conversion, then remaining edits are deferred.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/image/oci_index.go`
- **Purpose:** Resolve OCI image index into selected platform manifest.
- **Important symbols/config:** `manifestOCI1FromImageIndex` parse index, `ChooseInstance(sys)`, fetch by digest, verify digest match.
- **Dependencies:** `internal/manifest`, `types.ImageSource`, `types.SystemContext`.
- **Integration role:** Dispatcher target for OCI index media type; parallels Docker list resolver.
- **Risks:** Wrong/missing platform variant or digest mismatch aborts image resolution.
- **Study notes:** Security model is consistent with list handling: fetched child manifest is always digest-checked.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/image/sourced.go`
- **Purpose:** High-level constructors and wrappers tying `ImageSource`/`UnparsedImage` to parsed, typed image operations.
- **Important symbols/config:** `FromReference`, `FromSource`, `FromUnparsedImage`; `imageCloser`; `SourcedImage` (stores original manifest blob+MIME and parsed `genericManifest`).
- **Dependencies:** `types`, internal `UnparsedImage` and manifest parser flow.
- **Integration role:** Main entry points for callers that want a `types.Image`/`types.ImageCloser`; maintains manifest consistency for signature-sensitive flows.
- **Risks:** `FromReference`/`FromSource` bypass signature verification unless caller explicitly uses verify-first path documented in comments.
- **Study notes:** `SourcedImage.Manifest()` intentionally returns previously fetched original manifest blob rather than reserialized parsed structure.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/image/unparsed.go`
- **Purpose:** Cached unparsed image representation with enforced manifest digest validation and signature retrieval.
- **Important symbols/config:** `UnparsedImage` caches manifest MIME/signatures; `UnparsedInstance`; `Manifest()` validates against expected digest; `expectedManifestDigest()` derives digest from instance or canonical reference; `UntrustedSignatures`.
- **Dependencies:** `internal/imagesource`, `internal/private`, `internal/signature`, `manifest.MatchesDigest`, Docker `reference` canonical type.
- **Integration role:** Trust boundary before parsed image construction; feeds `FromUnparsedImage`.
- **Risks:** If callers skip this layer and use raw source APIs, they lose digest-validation guarantees provided here.
- **Study notes:** Digest expectation precedence is explicit: instance digest > canonical reference digest; non-simple signatures are filtered out by `Signatures()`.

