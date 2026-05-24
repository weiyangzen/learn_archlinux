# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/history_response_item.go

Source group: `group-027755-179c3d36ca17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/build_identity.go`
- **Purpose:** Defines build-origin metadata attached to an image (`BuildIdentity`).
- **Important symbols/config:** `Ref` (BuildKit history lookup reference), `CreatedAt time.Time`; both JSON-tagged with `omitempty`.
- **Dependencies:** Standard library `time`.
- **Integration role:** Used inside higher-level identity surfaces (`Identity.Build`) and likely emitted by inspect/list APIs when provenance exists.
- **Risks:** `CreatedAt` zero-time can be omitted; callers must handle missing fields. `Ref` semantics depend on BuildKit history API availability.
- **Study notes:** This is provenance metadata, not image config content; treat as daemon-verified auxiliary identity data.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/delete_response.go`
- **Purpose:** Swagger-generated API payload for image delete/untag operations.
- **Important symbols/config:** `DeleteResponse` with mutually possible fields `Deleted` and `Untagged`.
- **Dependencies:** None beyond package scope.
- **Integration role:** Used in delete/prune responses to report what action occurred for each reference.
- **Risks:** Generated file; manual edits will be overwritten. Consumers should not assume both fields are set.
- **Study notes:** Keep this as transport DTO; business logic should interpret presence/absence of fields.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/disk_usage.go`
- **Purpose:** Swagger-generated summary of image disk usage.
- **Important symbols/config:** `DiskUsage` fields: `ActiveCount`, `Items []Summary`, `Reclaimable`, `TotalCount`, `TotalSize`.
- **Dependencies:** Internal `Summary` type.
- **Integration role:** Supports system/image usage endpoints and reporting reclaimable bytes.
- **Risks:** Counts/sizes are snapshot values and may race with concurrent pulls/deletes. `Items` contents inherit `Summary` optional/experimental fields.
- **Study notes:** `Reclaimable` vs `TotalSize` distinction is central for GC/prune UI logic.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/history_response_item.go`
- **Purpose:** Swagger-generated item for image layer history output.
- **Important symbols/config:** `HistoryResponseItem` with required fields: `Comment`, `Created` (unix seconds), `CreatedBy`, `ID`, `Size`, `Tags`.
- **Dependencies:** None beyond primitive types.
- **Integration role:** Returned by image history API to represent per-layer lineage.
- **Risks:** Required tags in schema may still be empty arrays in practice; clients must not over-assume layer/tag completeness.
- **Study notes:** `CreatedBy` is useful for reconstructing Dockerfile/build steps during audits.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/identity.go`
- **Purpose:** Aggregates trusted identity/provenance info for images.
- **Important symbols/config:** `Identity` fields: `Signature []SignatureIdentity`, `Pull []PullIdentity`, `Build []BuildIdentity`, using `json:",omitzero"` style tags.
- **Dependencies:** Internal identity subtypes.
- **Integration role:** Embedded in inspect/manifests to expose daemon-verified origin/signature metadata.
- **Risks:** `omitzero` is non-standard compared with `omitempty`; behavior depends on encoder/tooling expectations in this codebase.
- **Study notes:** Explicitly documented as immutable-by-tagging trust surface; suitable for policy checks.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/image.go`
- **Purpose:** Core image-related auxiliary API structs (`Metadata`, `PruneReport`).
- **Important symbols/config:** `Metadata.LastTagTime`; `PruneReport.ImagesDeleted []DeleteResponse`, `SpaceReclaimed uint64`.
- **Dependencies:** `time`, internal `DeleteResponse`.
- **Integration role:** `Metadata` is local-daemon cache info; `PruneReport` is POST `/images/prune` response model.
- **Risks:** `LastTagTime` is daemon-local and not portable across registries/hosts.
- **Study notes:** Distinguish local operational metadata from immutable image content metadata.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/image_inspect.go`
- **Purpose:** Main inspect response schema for `GET /images/{name}/json` plus related enums/types.
- **Important symbols/config:** `InspectResponse`, `RootFS`, signature enums (`SignatureTimestampType`, `SignatureType`), `KnownSignerIdentity` with `KnownSignerDHI`.
- **Dependencies:** `docker-image-spec` config type, Moby `storage.DriverData`, OCI descriptor types, internal manifest/identity structs.
- **Integration role:** Central contract for tooling that inspects image metadata, storage details, multi-platform data, and trust/provenance fields.
- **Risks:** Multiple experimental fields (`Descriptor`, `Manifests`) with no compatibility guarantee. Mixed time formats (`Created` string RFC3339Nano vs unix ints elsewhere) can cause client inconsistency.
- **Study notes:** Clear separation between image ID (config digest) and repo manifest digests is critical for correct identity handling.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/manifest.go`
- **Purpose:** Models per-manifest summaries and kind-specific properties for multi-platform/attestation-aware image views.
- **Important symbols/config:** `ManifestKind` enum (`image`, `attestation`, `unknown`), `ManifestSummary`, nested `Size` fields, `ImageProperties`, `AttestationProperties`.
- **Dependencies:** `opencontainers/go-digest`, OCI spec types, internal `Identity`.
- **Integration role:** Feeds inspect/summary APIs when manifest-level detail is requested or available.
- **Risks:** Kind-specific optional fields (`ImageData`, `AttestationData`) require defensive client branching. Local-availability-based size fields can differ from registry totals.
- **Study notes:** `Size.Total` explicitly includes both content-store and kind-specific related data; not just distributable blobs.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/pull_identity.go`
- **Purpose:** Captures remote repository origin for pulled images.
- **Important symbols/config:** `PullIdentity.Repository`.
- **Dependencies:** None.
- **Integration role:** Included in `Identity.Pull` to preserve source provenance (including mirror-original location per comments).
- **Risks:** Single string location can be ambiguous across mirrors/rewrites unless caller understands daemon semantics.
- **Study notes:** Useful for trust/audit pipelines that distinguish pull source from local tags.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/signature_identity.go`
- **Purpose:** Represents signature verification results and signer metadata for an image.
- **Important symbols/config:** `SignatureIdentity` fields for `Timestamps`, `KnownSigner`, `Signer`, `SignatureType`, plus `Error` and `Warnings`.
- **Dependencies:** Internal `SignatureTimestamp`, `KnownSignerIdentity`, `SignerIdentity`, `SignatureType`.
- **Integration role:** Part of trusted `Identity.Signature` output used by policy engines and UI surfaces.
- **Risks:** `Error`-present objects may have other fields empty; consumers must branch accordingly. Legacy compatibility noted via `DockerReference`.
- **Study notes:** Warning semantics are non-fatal by design; do not conflate with verification failure.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/signature_timestamp.go`
- **Purpose:** Encodes verified timestamp evidence associated with a signature.
- **Important symbols/config:** `SignatureTimestamp` with `Type`, `URI`, `Timestamp time.Time`.
- **Dependencies:** `time`, internal `SignatureTimestampType`.
- **Integration role:** Nested under `SignatureIdentity.Timestamps`.
- **Risks:** Timestamp parsing/timezone handling depends on JSON encoder/decoder behavior for `time.Time`.
- **Study notes:** Supports multiple timestamp authorities/logs per signature.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/signer_identity.go`
- **Purpose:** Detailed signer certificate identity/provenance claims, adapted from sigstore Fulcio summary.
- **Important symbols/config:** `SignerIdentity` includes issuer/SAN plus many OIDC/GitHub-style build/source claim URIs/digests/identifiers.
- **Dependencies:** No direct imported packages; doc reference to sigstore Fulcio summary type.
- **Integration role:** Attached via `SignatureIdentity.Signer` to expose rich attestable signer/build context.
- **Risks:** Many optional fields; missing data may mean absent extension or invalid cert extensions. Field semantics are OID-driven and easy to misinterpret.
- **Study notes:** Comments embed OID mappings, making this struct a key bridge between X.509 extensions and API-level JSON.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/image/summary.go`
- **Purpose:** Compact image listing model used across image list/usage APIs.
- **Important symbols/config:** `Summary` with required core fields (`ID`, `RepoTags`, `RepoDigests`, `Size`, `Created`, etc.), optional experimental `Descriptor`/`Manifests`, and sentinel `-1` semantics for not-calculated sizes/counts.
- **Dependencies:** OCI descriptor type, internal `ManifestSummary`.
- **Integration role:** Backbone for list endpoints and embedded in disk usage (`DiskUsage.Items`).
- **Risks:** Clients must honor sentinel `-1` for `Containers`/`SharedSize`; treating as real value causes wrong UX/reporting. Experimental fields may change.
- **Study notes:** `ParentID` only meaningful for locally built/created lineage; often empty for pulled images.

