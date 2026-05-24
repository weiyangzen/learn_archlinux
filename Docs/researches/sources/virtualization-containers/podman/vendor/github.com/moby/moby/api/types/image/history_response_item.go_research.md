# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/image/history_response_item.go

Source group: `group-035343-7cb11cecbb75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `build_identity.go`
- **Purpose**: Defines build-origin metadata attached to an image.
- **Important symbols/config**: `BuildIdentity{Ref, CreatedAt}`; `Ref` maps to BuildKit history lookup key, `CreatedAt` is `time.Time`.
- **Dependencies**: Go stdlib `time`.
- **Integration role**: Used inside `Identity.Build` to preserve trusted build provenance in inspect/list responses.
- **Risks**: `time.Time` zero value + `omitempty` can hide unset timestamps; `Ref` semantics depend on external BuildKit history retention.
- **Study notes**: Track where `Ref` is generated/validated in daemon code when tracing provenance integrity.

### `delete_response.go`
- **Purpose**: Swagger-generated response model for image delete/untag operations.
- **Important symbols/config**: `DeleteResponse{Deleted, Untagged}`.
- **Dependencies**: None.
- **Integration role**: Embedded in prune/delete API responses (`PruneReport.ImagesDeleted`).
- **Risks**: Generated file; manual edits will be overwritten. Callers must handle either/both fields being empty.
- **Study notes**: Map to Engine API delete behavior (delete vs untag as separate events).

### `disk_usage.go`
- **Purpose**: Swagger-generated image disk-usage summary payload.
- **Important symbols/config**: `DiskUsage{ActiveCount, Items, Reclaimable, TotalCount, TotalSize}` with `Items []Summary`.
- **Dependencies**: Internal `Summary` type.
- **Integration role**: Represents image portion of system df-style APIs.
- **Risks**: Counts/sizes are snapshot values; may race with concurrent pulls/prunes.
- **Study notes**: Validate how `Reclaimable` is computed versus shared layers.

### `history_response_item.go`
- **Purpose**: Swagger-generated per-layer item for image history API.
- **Important symbols/config**: Required fields: `Comment`, `Created`, `CreatedBy`, `ID`, `Size`, `Tags`.
- **Dependencies**: None.
- **Integration role**: Serialized output for `ImageHistory` endpoint.
- **Risks**: Uses Unix seconds (`int64`) not RFC3339; clients must convert. Required fields imply zero values are still emitted.
- **Study notes**: Compare `CreatedBy` formatting with builder backend differences.

### `identity.go`
- **Purpose**: Aggregates trusted identity/origin metadata for images.
- **Important symbols/config**: `Identity{Signature []SignatureIdentity, Pull []PullIdentity, Build []BuildIdentity}` with `json:",omitzero"` tags.
- **Dependencies**: Internal signature/pull/build identity structs.
- **Integration role**: Attached to inspect/manifest/image properties to convey daemon-verified provenance.
- **Risks**: `omitzero` is non-standard encoding behavior (depends on project’s JSON handling expectations); mixed old/new clients may ignore fields.
- **Study notes**: Check serializer support for `omitzero` and compatibility guarantees.

### `image.go`
- **Purpose**: Defines image-local metadata and prune response model.
- **Important symbols/config**: `Metadata.LastTagTime`; `PruneReport{ImagesDeleted []DeleteResponse, SpaceReclaimed uint64}`.
- **Dependencies**: `time`, internal `DeleteResponse`.
- **Integration role**: `Metadata` included in inspect output; `PruneReport` is POST `/images/prune` response.
- **Risks**: `LastTagTime` is daemon-local (not portable image metadata); `SpaceReclaimed` unsigned type may require client-side type care.
- **Study notes**: Distinguish daemon cache metadata vs immutable image config fields.

### `image_inspect.go`
- **Purpose**: Core inspect response schema for `GET /images/{name}/json`, plus signature-related enums.
- **Important symbols/config**:
  - `InspectResponse` fields: identity (`ID`, `RepoTags`, `RepoDigests`), config/platform (`Config`, `Architecture`, `Os`, `Variant`, `OsVersion`), storage (`GraphDriver`, `RootFS`, `Size`, `Metadata`), multi-platform (`Descriptor`, `Manifests`), trust (`Identity`).
  - `RootFS{Type, Layers}`.
  - Enums/constants: `SignatureTimestampType` (`Tlog`, `TimestampAuthority`), `SignatureType` (`bundle-v0.3`, `simplesigning-v1`), `KnownSignerIdentity` (`DHI`).
- **Dependencies**: `docker-image-spec` config type, Moby `storage.DriverData`, OCI descriptor types.
- **Integration role**: Main contract for CLI/UI/API clients inspecting images; bridges classic image metadata with newer OCI manifest/attestation and trust identity.
- **Risks**: Several experimental fields (`Descriptor`, `Manifests`) may change; mixed JSON tagging (some implicit field names) affects client expectations; `Created` is string timestamp, unlike other int64 timestamp fields in nearby APIs.
- **Study notes**: Important file for API compatibility audits; review field evolution history before consuming experimental fields.

### `manifest.go`
- **Purpose**: Models per-manifest summaries, kinds, and kind-specific payloads.
- **Important symbols/config**:
  - `ManifestKind` constants: `image`, `attestation`, `unknown`.
  - `ManifestSummary` with common fields (`ID`, `Descriptor`, `Available`, nested `Size`, `Kind`) and conditional fields (`ImageData`, `AttestationData`).
  - `ImageProperties` (platform, identity, unpacked size, container IDs).
  - `AttestationProperties{For digest.Digest}`.
- **Dependencies**: `opencontainers/go-digest`, OCI spec types, internal `Identity`.
- **Integration role**: Enables multi-platform and attestation-aware image listing/inspect.
- **Risks**: Consumers must branch on `Kind` before dereferencing kind-specific pointers; size semantics split across `Content`/`Total`/`Unpacked` can be misinterpreted.
- **Study notes**: Key to understanding new content-store/multi-platform API behavior.

### `pull_identity.go`
- **Purpose**: Records remote repository origin for pulled images.
- **Important symbols/config**: `PullIdentity{Repository}`.
- **Dependencies**: None.
- **Integration role**: Included in `Identity.Pull` for provenance reporting (including mirror-original source per comments).
- **Risks**: Repository string alone may be insufficient for full reproducibility without digest context.
- **Study notes**: Pair with `RepoDigests`/manifest data for stronger source traceability.

### `signature_identity.go`
- **Purpose**: Captures verified signature result metadata for an image.
- **Important symbols/config**: `SignatureIdentity` fields for signature summary, timestamps, known signer, docker reference, signer cert summary, signature format, plus `Error` and `Warnings`.
- **Dependencies**: `SignatureTimestamp`, `KnownSignerIdentity`, `SignerIdentity`, `SignatureType`.
- **Integration role**: Populates `Identity.Signature` in inspect/manifest responses to expose trust verification outputs.
- **Risks**: `Error` indicates failed verification with other fields empty; callers must not assume presence of signer/timestamp details. `Warnings` are non-fatal but security-relevant.
- **Study notes**: Treat `Error`/`Warnings` as first-class states in policy engines.

### `signature_timestamp.go`
- **Purpose**: Represents one verified signature timestamp evidence record.
- **Important symbols/config**: `SignatureTimestamp{Type, URI, Timestamp}`.
- **Dependencies**: `time`, `SignatureTimestampType`.
- **Integration role**: Nested under `SignatureIdentity.Timestamps`.
- **Risks**: Timestamp trust semantics depend on `Type`; URI availability/format may vary by provider.
- **Study notes**: Useful for freshness/provenance timelines in compliance checks.

### `signer_identity.go`
- **Purpose**: Structured signer certificate identity/provenance claims (Fulcio summary style, Moby field conventions).
- **Important symbols/config**:
  - Core fields: `CertificateIssuer`, `SubjectAlternativeName`.
  - OIDC/build/source provenance fields (`Issuer`, `BuildSignerURI`, `BuildSignerDigest`, `SourceRepository*`, `BuildConfig*`, `BuildTrigger`, `RunInvocationURI`, etc.).
  - Inline OID comments indicate mapping to cert extensions.
- **Dependencies**: None (schema-only).
- **Integration role**: Embedded in `SignatureIdentity.Signer` to expose certificate-bound build provenance.
- **Risks**: Many optional fields; absence may be normal or indicate weak attestations. Comment notes invalid extensions may prevent rendering `Issuer`.
- **Study notes**: High-value for supply-chain policy mapping (SLSA-like checks) due to explicit provenance keys.

### `summary.go`
- **Purpose**: Primary image summary object used in listing/disk usage style APIs.
- **Important symbols/config**: `Summary` includes lifecycle (`Created`, `ParentID`), identity (`ID`, `RepoTags`, `RepoDigests`), sizing (`Size`, `SharedSize`), usage (`Containers`), metadata (`Labels`), and experimental multi-platform fields (`Descriptor`, `Manifests`).
- **Dependencies**: OCI descriptor type, internal `ManifestSummary`.
- **Integration role**: Shared payload for image list and as `DiskUsage.Items`.
- **Risks**: Some numeric fields can be sentinel `-1` when not computed (`Containers`, `SharedSize`); clients must not treat as real sizes/counts.
- **Study notes**: Important for UI/CLI presentation logic because fields may be partially populated depending on endpoint/options.

