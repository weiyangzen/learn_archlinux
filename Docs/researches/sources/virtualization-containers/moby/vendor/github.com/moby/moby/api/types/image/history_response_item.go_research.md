# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/history_response_item.go

Source group: `group-033736-5f23156fa642`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/build_identity.go`
- Purpose: Defines build provenance metadata (`BuildIdentity`) for images created via build flows.
- Important symbols/config: `Ref` (BuildKit history lookup key), `CreatedAt` (`time.Time` build execution time), JSON tags use `omitempty`.
- Dependencies: Go stdlib `time`.
- Integration role: Embedded as `[]BuildIdentity` in `Identity` and then surfaced in inspect/manifest responses.
- Risks: `Ref` semantics depend on BuildKit history availability; consumers must treat it as optional.
- Study notes: Compare with pull/signature identity to understand full provenance model.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/delete_response.go`
- Purpose: API model for image delete/untag results.
- Important symbols/config: `DeleteResponse` with `Deleted` and `Untagged` image IDs.
- Dependencies: None beyond package scope.
- Integration role: Used in prune/delete outputs (also referenced by `PruneReport.ImagesDeleted`).
- Risks: Generated file; manual edits are lost on swagger regeneration.
- Study notes: Treat fields as mutually possible outcomes of one operation (delete vs untag).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/disk_usage.go`
- Purpose: Aggregate image disk-usage response model.
- Important symbols/config: `DiskUsage` with `ActiveCount`, `Items []Summary`, `Reclaimable`, `TotalCount`, `TotalSize`.
- Dependencies: Internal `Summary` type.
- Integration role: Supports system/image usage endpoints and links high-level totals to per-image summaries.
- Risks: Values may be endpoint-dependent and expensive to compute; `omitempty` means absent vs zero must be interpreted carefully.
- Study notes: Cross-read with `Summary` to interpret `Items` fidelity.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/history_response_item.go`
- Purpose: Layer-level item for image history responses.
- Important symbols/config: Required fields `Comment`, `Created`, `CreatedBy`, `ID`, `Size`, `Tags`.
- Dependencies: None beyond package scope.
- Integration role: Model for `ImageHistory` API output.
- Risks: Generated swagger model; strict required fields suggest clients should not assume omission tolerance.
- Study notes: `Created` is `int64` epoch-style, unlike RFC3339 string used in inspect model.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/identity.go`
- Purpose: Canonical trusted image identity/origin container.
- Important symbols/config: `Identity` with `Signature []SignatureIdentity`, `Pull []PullIdentity`, `Build []BuildIdentity`; uses `json:"...,omitzero"`.
- Dependencies: Internal signature/pull/build identity structs.
- Integration role: Attached to inspect and manifest/image-level views as daemon-verified provenance.
- Risks: `omitzero` is nonstandard for `encoding/json`; behavior depends on serializer/version expectations.
- Study notes: Semantics explicitly distinguish trusted daemon-verified identity from mutable tags.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/image.go`
- Purpose: Defines local image metadata and prune response payload.
- Important symbols/config: `Metadata.LastTagTime time.Time`; `PruneReport` with `ImagesDeleted []DeleteResponse`, `SpaceReclaimed uint64`.
- Dependencies: `time`, internal `DeleteResponse`.
- Integration role: Shared API DTOs for image lifecycle endpoints (tag/prune).
- Risks: `LastTagTime` is daemon-local state, not registry/image-content metadata; avoid portability assumptions.
- Study notes: `SpaceReclaimed` unsigned type may need care in client language bindings.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/image_inspect.go`
- Purpose: Core inspect response schema plus signature-related enums/constants.
- Important symbols/config: `InspectResponse`, `RootFS`, fields for content identity (`ID`, `RepoDigests`), platform (`Architecture`, `Os`, `Variant`), storage (`GraphDriver`, `RootFS`), experimental multi-platform fields (`Descriptor`, `Manifests`), provenance (`Identity`).
- Dependencies: `docker-image-spec` config type, `api/types/storage.DriverData`, OCI descriptor/platform types, internal manifest/identity types.
- Integration role: Main payload for `GET /images/{name}/json`; central junction of image content, local storage, and provenance.
- Risks: Mixed optional/experimental fields; consumers must feature-detect `Descriptor/Manifests/Identity`. `Created` is string timestamp (format-sensitive).
- Study notes: Also defines `SignatureTimestampType`, `SignatureType`, `KnownSignerIdentity` constants used by signature identity models.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/manifest.go`
- Purpose: Detailed manifest-level model for multi-platform image stores and attestations.
- Important symbols/config: `ManifestKind` enum (`image`, `attestation`, `unknown`), `ManifestSummary` with `Descriptor`, availability, size breakdown, kind-specific payloads; `ImageProperties`; `AttestationProperties.For digest`.
- Dependencies: `opencontainers/go-digest`, OCI spec (`Descriptor`, `Platform`), internal `Identity`.
- Integration role: Embedded in summary/inspect responses when manifest-aware store/features are enabled.
- Risks: Kind-specific fields are nullable; clients must branch on `Kind` before reading `ImageData`/`AttestationData`.
- Study notes: Size model separates content-store bytes from unpacked/runtime bytes.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/pull_identity.go`
- Purpose: Minimal pull-origin provenance model.
- Important symbols/config: `PullIdentity.Repository` (remote repo source), `omitempty`.
- Dependencies: None.
- Integration role: Part of `Identity.Pull` to track source repository (including mirror/original semantics from comments).
- Risks: Repository string alone is not immutable digest provenance.
- Study notes: Compare with `RepoDigests` for immutable references.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/signature_identity.go`
- Purpose: Verified signature metadata and verification-result container.
- Important symbols/config: `SignatureIdentity` fields for summary (`Name`, `SignatureType`, `KnownSigner`), temporal proof (`Timestamps`), signer cert (`Signer`), legacy reference (`DockerReference`), verification status (`Error`, `Warnings`); uses `omitzero` for slices.
- Dependencies: Internal `SignatureTimestamp`, `SignerIdentity`, enums from `image_inspect.go`.
- Integration role: `Identity.Signature` payload for trust/provenance-aware image consumers.
- Risks: `Error` indicates verification failure with other fields empty; clients must handle warning-only degraded trust states.
- Study notes: Backward-compat hook for older hashedrecord-like data is explicitly documented.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/signature_timestamp.go`
- Purpose: Typed representation of verified signature timestamps.
- Important symbols/config: `SignatureTimestamp` with `Type`, `URI`, `Timestamp time.Time`.
- Dependencies: `time`, `SignatureTimestampType` enum.
- Integration role: Nested under `SignatureIdentity.Timestamps`.
- Risks: Different timestamp authorities/logs may require distinct trust policy; URI may be unavailable/format-variable.
- Study notes: Correlate `Type` values (`Tlog`, `TimestampAuthority`) with verification pipeline behavior.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/signer_identity.go`
- Purpose: Certificate-derived signer identity summary with Sigstore/Fulcio-related extension fields.
- Important symbols/config: Core cert identity (`CertificateIssuer`, `SubjectAlternativeName`), OIDC issuer, extensive build/source provenance OID-backed fields (URI, digest, trigger, invocation, visibility).
- Dependencies: Conceptual mapping from `sigstore-go` certificate summary (documented in comments), no direct imports.
- Integration role: Nested in `SignatureIdentity.Signer` to expose signer/build provenance claims.
- Risks: Many optional fields; absence may be valid. Comments mention deprecated OIDs and extension validity constraints.
- Study notes: Valuable for supply-chain policy engines; field names intentionally in Moby uppercase JSON style.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/image/summary.go`
- Purpose: Per-image summary model for list/usage APIs.
- Important symbols/config: `Summary` fields for identity (`ID`, `ParentID`), refs (`RepoTags`, `RepoDigests`), usage (`Containers`, `SharedSize`, `Size`), metadata (`Labels`, `Created`), experimental manifest fields (`Descriptor`, `Manifests`).
- Dependencies: OCI descriptor type, internal `ManifestSummary`.
- Integration role: Core unit in image listing and disk-usage `Items`.
- Risks: Sentinel values (`-1`) for not-calculated fields (`Containers`, `SharedSize`) require explicit client handling.
- Study notes: Distinguishes image config digest (`ID`) from manifest digests (`RepoDigests`), a frequent source of confusion.

