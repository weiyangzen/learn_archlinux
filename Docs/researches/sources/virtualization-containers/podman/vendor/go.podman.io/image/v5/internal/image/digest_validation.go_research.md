# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/image/digest_validation.go

Source group: `group-035673-ae2a462d883e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/image/digest_validation.go`
- **Purpose:** Central helper to verify a blob matches an expected OCI digest.
- **Important symbols/config:**
  - `validateBlobAgainstDigest(blob, expectedDigest)`:
    - Rejects empty digest.
    - Validates digest syntax (`Validate()`).
    - Ensures algorithm is supported (`Algorithm().Available()`).
    - Recomputes digest from bytes and compares exact value.
- **Dependencies:** `github.com/opencontainers/go-digest`, `fmt`.
- **Integration role:** Used by manifest handlers before trusting config blobs read from registries/storage.
- **Risks:** Strict equality means any mismatch immediately fails; callers must ensure they pass the exact expected descriptor digest.
- **Study notes:** This is a trust boundary function; follow all call sites where config blobs are fetched.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/image/docker_list.go`
- **Purpose:** Resolve Docker schema2 manifest lists (multi-arch) to one concrete manifest instance.
- **Important symbols/config:**
  - `manifestSchema2FromManifestList(...)`:
    - Parse list, choose platform (`ChooseInstance(sys)`), fetch selected manifest.
    - Re-verify fetched manifest bytes against selected digest (`manifest.MatchesDigest`).
    - Dispatch to `manifestInstanceFromBlob`.
- **Dependencies:** internal `manifest` package, `types.ImageSource`, `types.SystemContext`.
- **Integration role:** Multi-arch entry point for Docker list media type in manifest parsing pipeline.
- **Risks:** Platform selection errors or digest mismatch stop processing; relies on source providing correct manifests.
- **Study notes:** Compare with OCI index path (`oci_index.go`) since logic is parallel.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/image/docker_schema1.go`
- **Purpose:** Implement `genericManifest` for legacy Docker schema1 and conversions to newer formats.
- **Important symbols/config:**
  - `manifestSchema1` struct wraps `*manifest.Schema1`.
  - `ConfigBlob` always `nil,nil` (schema1 has no separate config object).
  - `EmbeddedDockerReferenceConflicts` checks embedded repo/tag vs destination.
  - `UpdatedImageNeedsLayerDiffIDs` true when converting to schema2/OCI.
  - `UpdatedImage` handles no-op schema1 mime variants, layer updates, embedded ref updates, optional conversion.
  - `convertToManifestSchema2`:
    - Validates history/layer consistency and optional `InformationOnly` lengths.
    - Drops throwaway layers, builds schema2 descriptors and diffID list, produces schema2 config JSON + digest.
    - Rewrites `options.LayerInfos` ordering to match converted layers.
  - `convertToManifestOCI1` via schema2 bridge.
- **Dependencies:** `manifest`, `types`, OCI image-spec, docker `reference`, go-digest.
- **Integration role:** Legacy compatibility adapter; key for copy/convert flows involving old registries/images.
- **Risks:** Complex index reversal between v1/v2 layer order; throwaway-layer handling can cause subtle mapping bugs if assumptions drift.
- **Study notes:** Focus on layer index math (`v1Index`/`v2Index`) and how `options.InformationOnly` is consumed.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/image/docker_schema2.go`
- **Purpose:** Implement `genericManifest` for Docker schema2, including conversion to OCI/schema1 and config validation.
- **Important symbols/config:**
  - `manifestSchema2` holds `src`, optional cached `configBlob`, and parsed schema2 manifest.
  - `GzippedEmptyLayer` and `GzippedEmptyLayerDigest`: canonical empty layer blob used during schema1 conversion.
  - `ConfigBlob` fetches descriptor blob via `GetBlob`, size-limited read, digest validation.
  - `UpdatedImage` supports conversion to schema1 or OCI; otherwise applies layer edits.
  - `convertToManifestOCI1` remaps descriptor media types Docker→OCI, errors on unknown types.
  - `convertToManifestSchema1`:
    - Reconstructs schema1 fsLayers/history from schema2 config history.
    - Uploads empty layer blob once to destination when needed.
    - Builds deterministic v1 IDs via `v1IDFromBlobDigestAndComponents`.
  - `v1ConfigFromConfigJSON` preserves unknown config fields while patching schema1-required metadata.
- **Dependencies:** Docker/OCI manifest packages, `iolimits`, `none.NoCache`, `logrus`, `types`.
- **Integration role:** Main path for Docker v2 image metadata inspection, mutation, and cross-format migration.
- **Risks:** Conversion correctness depends on history/layer alignment; destination writes occur during schema1 conversion (side effects); compression constraints can fail updates.
- **Study notes:** Examine schema1 conversion side effects (`dest.PutBlob`) and how `options.LayerInfos` is transformed.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/image/manifest.go`
- **Purpose:** Define the internal manifest abstraction and common conversion/dispatch utilities.
- **Important symbols/config:**
  - `genericManifest` interface: serialization, config/layer access, inspect, update, conversion-related capability methods.
  - `manifestInstanceFromBlob(...)`: MIME-based dispatch for schema1/schema2/OCI/list/index.
  - `convertManifestIfRequiredWithUpdate(...)`:
    - Applies format conversion if requested.
    - Re-runs `UpdatedImage` on converted image with `ManifestMIMEType` cleared to apply remaining edits.
- **Dependencies:** `manifest` package MIME normalization, `types`, OCI spec.
- **Integration role:** Core polymorphic contract and conversion orchestration point used by all concrete manifest types.
- **Risks:** Unsupported MIME conversion map entries produce hard failures; conversion then update pattern requires converters to correctly adjust options.
- **Study notes:** This is the central mental model file; understand it before per-format implementations.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/image/memory.go`
- **Purpose:** Lightweight in-memory `types.Image` wrapper for modified manifests.
- **Important symbols/config:**
  - `memoryImage` embeds `genericManifest` + cached serialized manifest.
  - `Manifest` serializes once and caches.
  - `Signatures` intentionally unsupported after in-memory modification.
  - `Reference` returns `nil`; `Size` unknown; `LayerInfosForCopy` returns `nil,nil`.
- **Dependencies:** `types`, `context`, `errors`.
- **Integration role:** Return type for `UpdatedImage` workflows where manifest metadata changes but no full storage backing is carried.
- **Risks:** Not a full image object (no source reference/layer retrieval), so misuse by callers expecting full capabilities can break flows.
- **Study notes:** Treat as metadata carrier, not transport-backed image.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/image/oci.go`
- **Purpose:** Implement `genericManifest` for OCI image manifests, including conversion and OCI-specific pre-conversion edits.
- **Important symbols/config:**
  - `manifestOCI1` (`src`, optional cached `configBlob`, parsed OCI manifest).
  - `OCIConfig` enforces config media type is image config; rejects artifacts (`NonImageArtifactError`).
  - `ConfigBlob` uses bounded read + digest validation.
  - `UpdatedImage` supports conversion to schema2/schema1 or in-place layer edits.
  - `layerEditsOfOCIOnlyFeatures`:
    - Detects edits required before Docker conversion (decrypt, zstd handling).
    - Splits edits into pre-conversion OCI-only edits and deferred edits.
  - `convertToManifestSchema2`:
    - Applies OCI-only edits first when needed.
    - Maps OCI media types to Docker equivalents; rejects encrypted/zstd layer types for Docker.
  - `SupportsEncryption` returns true for OCI.
- **Dependencies:** OCI image spec + ocicrypt media types, internal manifest errors, `slices`, `types`.
- **Integration role:** OCI-native mutation/inspection path and critical bridge to Docker formats with compatibility checks.
- **Risks:** Media type mapping is strict; encrypted/zstd layers can block Docker conversions unless properly transformed first.
- **Study notes:** Key logic is staged conversion (`layerEditsOfOCIOnlyFeatures` then format conversion).

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/image/oci_index.go`
- **Purpose:** Resolve OCI image indexes (multi-arch) to a selected concrete manifest.
- **Important symbols/config:**
  - `manifestOCI1FromImageIndex(...)`:
    - Parse index, choose instance via system context, fetch selected manifest.
    - Verify selected manifest digest matches bytes.
    - Dispatch to generic parser.
- **Dependencies:** internal `manifest` package, `types`.
- **Integration role:** OCI counterpart to Docker manifest-list resolution.
- **Risks:** Same as Docker list flow: platform selection or digest mismatch aborts.
- **Study notes:** Behavior symmetry with `docker_list.go` is intentional and useful for debugging multi-arch issues.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/image/sourced.go`
- **Purpose:** Build `types.Image`/`types.ImageCloser` from references/sources and expose a source-backed parsed image type.
- **Important symbols/config:**
  - `FromReference` -> opens source then `FromSource`; cleans up source on failure.
  - `FromSource` -> wraps `FromUnparsedImage` and returns `imageCloser` owning source lifecycle.
  - `SourcedImage`:
    - Embeds `UnparsedImage`.
    - Stores original manifest bytes+MIME.
    - Embeds parsed `genericManifest` for operations.
  - `Manifest` returns cached original bytes, preserving signature-verification consistency.
- **Dependencies:** `types`, `context`, internal `UnparsedImage`.
- **Integration role:** Main constructor layer tying transport-backed sources to parsed/manipulable image objects.
- **Risks:** Ownership semantics matter: `Image` invalid after source close; comments note this explicitly.
- **Study notes:** Distinguish `SourcedImage` (transport-backed) from `memoryImage` (in-memory modified result).

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/image/unparsed.go`
- **Purpose:** Implement `types.UnparsedImage` with cached manifest/signatures and digest validation guarantees.
- **Important symbols/config:**
  - `UnparsedImage` holds wrapped private source, optional `instanceDigest`, and caches.
  - `UnparsedInstance(...)` wraps public source to internal/private interface.
  - `Manifest(...)`:
    - Calls source `GetManifest`.
    - Validates bytes against expected digest from `instanceDigest` or canonical reference digest.
    - Caches manifest and MIME type.
  - `expectedManifestDigest()` defines digest precedence logic.
  - `Signatures` filters untrusted signatures to simple-signing bytes.
  - `UntrustedSignatures` caches full typed signatures.
- **Dependencies:** `go-digest`, docker `reference`, internal `imagesource/private/signature`, manifest digest checker.
- **Integration role:** Trust anchor before parsing; `SourcedImage` and higher layers depend on its verified manifest behavior.
- **Risks:** If no expected digest is available, manifest integrity relies on transport/trust policy elsewhere.
- **Study notes:** Critical for security reasoning: this is where digest validation is guaranteed for unparsed consumers.

