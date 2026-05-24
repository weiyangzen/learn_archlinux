# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/history_response_item.go

Source group: `group-037346-e4ed06030662`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/build_identity.go`
- Purpose: Defines `BuildIdentity`, provenance metadata for images built via BuildKit.
- Important symbols/config: `Ref` (BuildKit history lookup key), `CreatedAt time.Time`; JSON uses `omitempty`.
- Dependencies: Go `time`.
- Integration role: Nested under `Identity.Build` to expose trusted build origin in inspect/list responses.
- Risks: `time.Time` zero value and timezone handling can be ambiguous for consumers; `Ref` format is opaque and daemon-defined.
- Study notes: Track where `Ref` is populated from BuildKit history to understand end-to-end provenance.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/delete_response.go`
- Purpose: Swagger-generated response model for image delete/untag operations.
- Important symbols/config: `DeleteResponse` with `Deleted` and `Untagged` IDs.
- Dependencies: None beyond std Go structs/tags.
- Integration role: Used in delete/prune API responses and in `PruneReport.ImagesDeleted`.
- Risks: Generated file; manual edits are overwritten. Both fields optional, so clients must handle partial population.
- Study notes: Distinguish semantic meaning: “deleted image object” vs “removed tag reference.”

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/disk_usage.go`
- Purpose: Swagger-generated aggregate disk usage model for images.
- Important symbols/config: `DiskUsage` with `ActiveCount`, `Items []Summary`, `Reclaimable`, `TotalCount`, `TotalSize`.
- Dependencies: Internal `Summary` type.
- Integration role: Likely payload for image/system usage endpoints.
- Risks: Counts/sizes can be stale immediately after concurrent image operations; `Items` semantics depend on endpoint options.
- Study notes: Cross-read with `Summary` to interpret per-image fields like `SharedSize` and `Containers`.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/history_response_item.go`
- Purpose: Swagger-generated layer-history item returned by image history API.
- Important symbols/config: `HistoryResponseItem` includes `Created`, `CreatedBy`, `ID`, `Size`, `Tags`, `Comment`; marked “Required” in swagger comments.
- Dependencies: None.
- Integration role: Represents one layer/instruction in history output.
- Risks: “Required” is documentation-level only here; zero values can still occur in Go unless validation is enforced elsewhere.
- Study notes: `Created` is Unix timestamp (`int64`), unlike other files that use RFC3339 strings or `time.Time`.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/identity.go`
- Purpose: Container for daemon-verified image identity/provenance information.
- Important symbols/config: `Identity` with `Signature []SignatureIdentity`, `Pull []PullIdentity`, `Build []BuildIdentity`; uses `json:",omitzero"` tags.
- Dependencies: Internal signature/pull/build identity structs.
- Integration role: Attached to inspect/manifest models as trusted metadata independent of retagging.
- Risks: `omitzero` is nonstandard for Go `encoding/json`; behavior depends on daemon/client tooling support.
- Study notes: This is the central join point for trust data (signatures) and origin data (pull/build).

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/image.go`
- Purpose: Defines generic image-local metadata and prune response.
- Important symbols/config: `Metadata.LastTagTime time.Time`; `PruneReport` with `ImagesDeleted []DeleteResponse`, `SpaceReclaimed uint64`.
- Dependencies: Go `time`; internal `DeleteResponse`.
- Integration role: `Metadata` is embedded in inspect response; `PruneReport` maps API response of `/images/prune`.
- Risks: `PruneReport` fields lack explicit JSON tags (default field-name encoding); consumers expecting different casing could break.
- Study notes: `Metadata` is explicitly daemon-local, not image-content metadata.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/image_inspect.go`
- Purpose: Main inspect payload model (`GET /images/{name}/json`) plus signature-related enums.
- Important symbols/config: `InspectResponse` fields for IDs/tags/digests/config/platform/size/storage/rootfs/metadata plus experimental `Descriptor`, `Manifests`, and trusted `Identity`; enums `SignatureTimestampType`, `SignatureType`, `KnownSignerIdentity`.
- Dependencies: `dockerspec` image config, `storage.DriverData`, OCI descriptor types.
- Integration role: Canonical detailed view for one local image; bridges legacy Docker fields with OCI/multi-platform and provenance additions.
- Risks: Mixed stability (stable core vs explicitly experimental fields); multiple timestamp formats across fields (`Created` string here vs `time.Time` elsewhere).
- Study notes: `ID` is config digest, not manifest digest; compare with `RepoDigests` and manifest `ID` definitions.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/manifest.go`
- Purpose: Models per-manifest summaries, including image manifests and attestations.
- Important symbols/config: `ManifestKind` enum (`image`, `attestation`, `unknown`), `ManifestSummary`, `ImageProperties`, `AttestationProperties`; nested `Size` blocks (`Content`, `Total`, `Unpacked`).
- Dependencies: `opencontainers/go-digest`, OCI spec descriptor/platform.
- Integration role: Supports multi-platform image-store responses and attestation-aware metadata.
- Risks: Kind-specific optional fields require strict consumer branching; otherwise nil dereference/incorrect assumptions.
- Study notes: `Size.Total` includes content plus kind-specific data; do not treat as registry transfer size.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/pull_identity.go`
- Purpose: Records remote repository source for pulled images.
- Important symbols/config: `PullIdentity.Repository`.
- Dependencies: None.
- Integration role: Included in `Identity.Pull`; also documented as updated after successful push.
- Risks: Mirrors/rewrites can make source repository interpretation subtle.
- Study notes: Intended to preserve original source location even when mirrored.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/signature_identity.go`
- Purpose: Describes verified signature results for an image.
- Important symbols/config: `SignatureIdentity` fields for signature name/type, timestamps, known signer, docker reference, signer cert summary, and verification diagnostics (`Error`, `Warnings`); uses `omitzero` on slices.
- Dependencies: Internal `SignatureTimestamp`, `KnownSignerIdentity`, `SignerIdentity`, `SignatureType`.
- Integration role: Core trust-status object under `Identity.Signature`.
- Risks: `Error` presence changes interpretation of all other fields; clients must treat warnings as non-fatal.
- Study notes: Supports both modern bundle/simple-signing formats and legacy reference field.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/signature_timestamp.go`
- Purpose: Captures one verified timestamp attached to a signature.
- Important symbols/config: `Type SignatureTimestampType`, `URI`, `Timestamp time.Time`.
- Dependencies: Go `time`; enum from inspect file.
- Integration role: Nested under `SignatureIdentity.Timestamps`.
- Risks: Timestamp authority availability/network conditions may affect completeness.
- Study notes: Timestamp source type differentiates transparency log vs external timestamp authority.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/signer_identity.go`
- Purpose: Certificate/signing-identity summary, aligned with sigstore Fulcio semantics, with deprecated fields removed.
- Important symbols/config: Core identity (`CertificateIssuer`, `SubjectAlternativeName`) plus many optional OIDC/SLSA-like extension fields (`BuildSignerURI`, `SourceRepository*`, `BuildConfig*`, `RunInvocationURI`, etc.).
- Dependencies: Conceptual dependency on sigstore certificate extension schema (documented in comments).
- Integration role: Provides rich provenance context for who/what signed image artifacts.
- Risks: Many optional fields; consumers must not assume presence. Comment indicates invalid extensions may prevent rendering (`Issuer` note).
- Study notes: Field comments include OIDs, useful for mapping raw certificate extensions to API payload.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/image/summary.go`
- Purpose: Compact image summary model for list/usage endpoints.
- Important symbols/config: Core identity and sizing fields (`ID`, `RepoTags`, `RepoDigests`, `Size`, `SharedSize`, `Containers`, `Created`, etc.) plus experimental `Descriptor` and `Manifests`.
- Dependencies: OCI descriptor type; internal `ManifestSummary`.
- Integration role: Lightweight alternative to inspect output, reused by `DiskUsage.Items`.
- Risks: Some values may be sentinel `-1` when not computed; callers must not treat as real sizes/counts.
- Study notes: `ParentID` is only meaningful for locally built/created images; empty for pulled images is expected.

