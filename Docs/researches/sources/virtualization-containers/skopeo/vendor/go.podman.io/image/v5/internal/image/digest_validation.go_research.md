# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/image/digest_validation.go

Source group: `group-037483-7f5a93a985e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/image/digest_validation.go`
- **Purpose:** Central helper to verify a fetched blob matches an expected OCI digest.
- **Important symbols/config:** `validateBlobAgainstDigest(blob, expectedDigest)` checks empty digest, format validity (`Validate()`), algorithm support (`Algorithm().Available()`), then exact digest match (`FromBytes`).
- **Dependencies:** `github.com/opencontainers/go-digest`, `fmt`.
- **Integration role:** Reused by manifest handlers (notably config blob fetch paths) to enforce integrity after transport reads.
- **Risks:** Returns detailed mismatch errors (useful debugging, but may expose digest values in logs); only validates content bytes, not trust/signature semantics.
- **Study notes:** This is a core integrity primitive; if behavior changes, all config fetch validation behavior changes.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/image/docker_list.go`
- **Purpose:** Resolve a Docker schema2 manifest list to a concrete platform manifest.
- **Important symbols/config:** `manifestSchema2FromManifestList`; `list.ChooseInstance(sys)` drives platform selection from `SystemContext`.
- **Dependencies:** `internal/manifest` (list parsing + digest matching), `types.ImageSource` (manifest retrieval).
- **Integration role:** Called from MIME dispatch path when a list media type is encountered.
- **Risks:** Selection failures if platform constraints mismatch; hard-fails if fetched manifest does not match selected digest.
- **Study notes:** Digest re-check after `GetManifest` is a key anti-tamper guard.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/image/docker_schema1.go`
- **Purpose:** `genericManifest` implementation for legacy Docker schema1, including conversion/update logic.
- **Important symbols/config:** `manifestSchema1` wrapper; `UpdatedImage`, `UpdatedImageNeedsLayerDiffIDs`, `convertToManifestSchema2`, `convertToManifestOCI1`, `EmbeddedDockerReferenceConflicts`.
- **Dependencies:** `manifest` package for schema1 parsing/cloning/building, `types.ManifestUpdateOptions`, `reference`, OCI image-spec types.
- **Integration role:** Supports inspect/layer/config interface plus conversion from schema1 into modern formats during copy/update pipelines.
- **Risks:** Complex index reversal between schema1 history and schema2 layers is error-prone; requires consistent lengths of history/layers/diffIDs; schema1 embedded name/tag handling can cause reference conflicts.
- **Study notes:** Schema1 has no standalone config blob here (`ConfigBlob` returns nil); OCI config is derived via conversion, not native parsing.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/image/docker_schema2.go`
- **Purpose:** `genericManifest` implementation for Docker schema2, including schema1/OCI conversion.
- **Important symbols/config:** `manifestSchema2` struct (`src`, cached `configBlob`, parsed manifest); `ConfigBlob` with size limit and digest validation; conversion methods; `GzippedEmptyLayer` + `GzippedEmptyLayerDigest` for schema1 empty-layer synthesis.
- **Dependencies:** `manifest`, `iolimits`, `none.NoCache`, `reference`, `logrus`, digest + OCI spec types.
- **Integration role:** Main Docker v2 manifest handler for inspect/update/format conversion.
- **Risks:** Conversion to schema1 uploads synthetic empty layer to destination (`PutBlob` side effect); shallow clone note in `UpdatedImage`; conversion rejects unknown media types and may fail on malformed config/history relations.
- **Study notes:** `v1IDFromBlobDigestAndComponents` / `v1ConfigFromConfigJSON` preserve Docker-compat schema1 history semantics.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/image/manifest.go`
- **Purpose:** Defines manifest abstraction contract and MIME-type dispatch/conversion helpers.
- **Important symbols/config:** `genericManifest` interface; `manifestInstanceFromBlob`; `convertManifestIfRequiredWithUpdate`.
- **Dependencies:** Docker/OCI manifest constants, `types`, `reference`, OCI spec.
- **Integration role:** Core polymorphic layer used by `SourcedImage` and in-memory transformed images.
- **Risks:** Unsupported `ManifestMIMEType` returns hard errors; conversion path depends on each implementation correctly mutating `options` and preserving semantics.
- **Study notes:** Two-phase conversion pattern is important: convert first, then re-run updates with `ManifestMIMEType` cleared.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/image/memory.go`
- **Purpose:** In-memory `types.Image` wrapper for modified manifests returned by `UpdatedImage`.
- **Important symbols/config:** `memoryImage` embeds `genericManifest`; caches serialized manifest; `Signatures()` intentionally unsupported.
- **Dependencies:** `types`, `context`, `errors`.
- **Integration role:** Result container for transformed manifests without full backing source semantics.
- **Risks:** Not a full image object (no layer blob retrieval, no reference identity, unknown size); callers expecting signatures/layer-copy metadata may fail.
- **Study notes:** Treat as metadata carrier for immediate post-conversion/update flow, not as durable source-backed image.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/image/oci.go`
- **Purpose:** `genericManifest` implementation for OCI image manifests, with conversion to Docker schema2/schema1 and OCI-specific edit handling.
- **Important symbols/config:** `manifestOCI1`; `ConfigBlob` digest validation; `layerEditsOfOCIOnlyFeatures`; `convertToManifestSchema2` media-type mapping and OCI artifact guard.
- **Dependencies:** OCI spec (`imgspecv1`), ocicrypt media types, internal manifest errors, `iolimits`, `none.NoCache`, `slices`.
- **Integration role:** Handles OCI-native inspect/update and cross-format conversion while stripping incompatible OCI-only layer features before Docker conversion.
- **Risks:** Conversion rejects encrypted/zstd OCI layers for Docker targets unless pre-edited; non-image OCI artifacts are blocked (`NewNonImageArtifactError`); shallow clone caveat in updates.
- **Study notes:** `SupportsEncryption` true here, unlike Docker schema1/2 handlers, reflecting OCI capability differences.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/image/oci_index.go`
- **Purpose:** Resolve OCI image index to a concrete instance manifest.
- **Important symbols/config:** `manifestOCI1FromImageIndex`; `index.ChooseInstance(sys)`; post-fetch `manifest.MatchesDigest`.
- **Dependencies:** `internal/manifest` index parser + digest matcher; `types.ImageSource`.
- **Integration role:** Parallel to Docker manifest list flow, invoked by MIME dispatch.
- **Risks:** Platform selection mismatch or digest mismatch hard-fails image construction.
- **Study notes:** Same trust model as Docker list path: choose digest first, then verify fetched bytes match.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/image/sourced.go`
- **Purpose:** Build source-backed parsed images (`SourcedImage`) and closeable wrappers from references/sources.
- **Important symbols/config:** `FromReference`, `FromSource`, `FromUnparsedImage`, `imageCloser`, `SourcedImage` fields (`ManifestBlob`, `ManifestMIMEType`, `genericManifest`).
- **Dependencies:** `types.ImageSource`, `UnparsedImage`, manifest parser dispatch.
- **Integration role:** Entry point glue from transport-level source to parsed/inspectable/updateable image abstraction.
- **Risks:** Ownership semantics matter (`FromSource` takes source ownership for close); signature-verification note warns against bypassing `UnparsedImage` verification workflows.
- **Study notes:** `Manifest()` on `SourcedImage` returns original fetched manifest blob even if internal parsed structure might be transformed for operations.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/image/unparsed.go`
- **Purpose:** Implements `types.UnparsedImage` with cached manifest/signature retrieval and digest validation.
- **Important symbols/config:** `UnparsedImage` caches; `UnparsedInstance`; `Manifest()` verification via `expectedManifestDigest()`; `UntrustedSignatures()` caching.
- **Dependencies:** internal `imagesource`/`private` wrappers, `manifest.MatchesDigest`, Docker `reference.Canonical`, signature abstractions.
- **Integration role:** Trust boundary before parsed image construction; ensures fetched manifest matches expected digest (instance or canonical reference).
- **Risks:** If no expected digest is available, manifest authenticity relies on later signature policy checks; only simple-signing signatures are surfaced by `Signatures()`.
- **Study notes:** Digest expectation precedence is explicit: `instanceDigest` overrides reference-derived canonical digest.

