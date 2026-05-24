# Research: sources/virtualization-containers/moby/api/types/image/history_response_item.go

Source group: `group-032331-efde04969850`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/api/types/image/build_identity.go`
- **Purpose:** Defines `BuildIdentity`, provenance metadata for images created via build workflows.
- **Important symbols/config:** `Ref` (BuildKit history lookup key), `CreatedAt time.Time`; JSON tags use `omitempty`.
- **Dependencies:** Standard library `time`.
- **Integration role:** Embedded via `Identity.Build` to surface trusted build-origin data in higher-level image APIs.
- **Risks:** `Ref` semantics depend on BuildKit history retention; `CreatedAt` zero-value omission can hide missing timestamps vs unknown timestamps.
- **Study notes:** This is provenance-only metadata, not image content metadata.

### `sources/virtualization-containers/moby/api/types/image/delete_response.go`
- **Purpose:** Swagger-generated response model for image delete/untag operations.
- **Important symbols/config:** `DeleteResponse{Deleted, Untagged}`.
- **Dependencies:** None beyond package scope.
- **Integration role:** Used in prune/delete responses (e.g., `PruneReport.ImagesDeleted`).
- **Risks:** Generated file; manual edits are overwritten.
- **Study notes:** Presence of either field indicates different deletion outcomes (content removed vs tag removed).

### `sources/virtualization-containers/moby/api/types/image/disk_usage.go`
- **Purpose:** Swagger-generated aggregate disk usage model for images.
- **Important symbols/config:** `ActiveCount`, `Items []Summary`, `Reclaimable`, `TotalCount`, `TotalSize`.
- **Dependencies:** `Summary` type in same package.
- **Integration role:** Represents image resource usage in system/usage APIs.
- **Risks:** Counters/sizes are point-in-time and can race with concurrent pulls/builds/prunes.
- **Study notes:** `Items` carries per-image detail; top-level counters are summary projections.

### `sources/virtualization-containers/moby/api/types/image/history_response_item.go`
- **Purpose:** Swagger-generated per-layer response model for image history.
- **Important symbols/config:** Required fields: `Comment`, `Created`, `CreatedBy`, `ID`, `Size`, `Tags`.
- **Dependencies:** None external.
- **Integration role:** Returned by image history API operations.
- **Risks:** `Created` is `int64` epoch-like value; client formatting/units assumptions must match API docs.
- **Study notes:** “Required” annotations signal strict API contract expectations.

### `sources/virtualization-containers/moby/api/types/image/identity.go`
- **Purpose:** Defines trusted image-origin identity bundle.
- **Important symbols/config:** `Identity{Signature []SignatureIdentity, Pull []PullIdentity, Build []BuildIdentity}`; uses `json:",omitzero"`.
- **Dependencies:** `SignatureIdentity`, `PullIdentity`, `BuildIdentity`.
- **Integration role:** Attached to inspect/manifest views to expose daemon-verified provenance/signature state.
- **Risks:** `omitzero` behavior depends on JSON encoder support; mixed clients may see field presence differences.
- **Study notes:** Comment explicitly states tag changes cannot mutate this trusted identity.

### `sources/virtualization-containers/moby/api/types/image/image.go`
- **Purpose:** Defines shared image metadata models: local metadata and prune response.
- **Important symbols/config:** `Metadata.LastTagTime`, `PruneReport{ImagesDeleted []DeleteResponse, SpaceReclaimed uint64}`.
- **Dependencies:** `time`, `DeleteResponse`.
- **Integration role:** `Metadata` is included in inspect responses; `PruneReport` is POST `/images/prune` payload.
- **Risks:** `LastTagTime` is daemon-local (not portable across registries/nodes); `uint64` reclaimed space may need careful client casting.
- **Study notes:** Separates engine-local bookkeeping from immutable image content fields.

### `sources/virtualization-containers/moby/api/types/image/image_inspect.go`
- **Purpose:** Core inspect API schema plus signature enum-like types.
- **Important symbols/config:** `InspectResponse` (ID/tags/digests/config/platform/size/driver/rootfs/metadata/descriptor/manifests/identity), `RootFS`, `SignatureTimestampType`, `SignatureType`, `KnownSignerIdentity`.
- **Dependencies:** `dockerspec` Docker image config, `storage.DriverData`, OCI descriptor types.
- **Integration role:** Main response for GET `/images/{name}/json`; bridges daemon internals, OCI/Docker specs, and new provenance/multi-platform fields.
- **Risks:** Experimental fields (`Descriptor`, `Manifests`) may change without compatibility; nullable pointers (`Config`, `GraphDriver`, `Descriptor`, `Identity`) require defensive clients.
- **Study notes:** Distinguishes image config digest (`ID`) from manifest digests (`RepoDigests`), a common client confusion point.

### `sources/virtualization-containers/moby/api/types/image/manifest.go`
- **Purpose:** Models per-manifest summaries for multi-platform images and attestations.
- **Important symbols/config:** `ManifestKind` constants; `ManifestSummary` with nested `Size`; kind-specific `ImageData`/`AttestationData`; `ImageProperties` includes `Platform`, `Identity`, unpacked size, container IDs.
- **Dependencies:** `go-digest`, OCI spec types, package `Identity`.
- **Integration role:** Used in inspect/summary responses when daemon exposes multi-platform store details.
- **Risks:** Kind-conditional fields require strict client branching; size semantics combine content-store and non-distributable/unpacked data and are easy to misinterpret.
- **Study notes:** `ID` equals manifest digest here (different conceptual layer from config digest used elsewhere).

### `sources/virtualization-containers/moby/api/types/image/pull_identity.go`
- **Purpose:** Minimal provenance record for pull origin.
- **Important symbols/config:** `PullIdentity.Repository`.
- **Dependencies:** None.
- **Integration role:** Included in `Identity.Pull` for daemon-verified source repository tracking.
- **Risks:** Mirrors may hide effective transport path; model preserves original repository intent, not every network hop.
- **Study notes:** Complements build/signature identity rather than replacing tags/digests.

### `sources/virtualization-containers/moby/api/types/image/signature_identity.go`
- **Purpose:** Represents verified signature results and related signer metadata.
- **Important symbols/config:** `Name`, `Timestamps []SignatureTimestamp`, `KnownSigner`, `DockerReference`, `Signer`, `SignatureType`, `Error`, `Warnings`; several `omitzero` tags.
- **Dependencies:** `SignatureTimestamp`, `KnownSignerIdentity`, `SignerIdentity`, `SignatureType`.
- **Integration role:** Populates `Identity.Signature` in inspect/manifest-level identity payloads.
- **Risks:** `Error` indicates verification failure while `Warnings` do not; clients must not treat warnings as hard failure.
- **Study notes:** Supports legacy signature linkage (`DockerReference`) alongside newer formats.

### `sources/virtualization-containers/moby/api/types/image/signature_timestamp.go`
- **Purpose:** Typed record of validated signature timestamps.
- **Important symbols/config:** `SignatureTimestamp{Type, URI, Timestamp}`.
- **Dependencies:** `time`, `SignatureTimestampType`.
- **Integration role:** Nested within `SignatureIdentity.Timestamps` to expose transparency log / timestamp authority evidence.
- **Risks:** Timestamp trust interpretation depends on `Type`; zero/default values could be ambiguous if producer logic is incomplete.
- **Study notes:** Keeps timestamp source explicit via `URI`, useful for audit/debug.

### `sources/virtualization-containers/moby/api/types/image/signer_identity.go`
- **Purpose:** Structured signer certificate identity summary (Fulcio-derived, with Moby-style fields).
- **Important symbols/config:** Core issuer/SAN plus many Sigstore extension-mapped fields (`BuildSignerURI`, `SourceRepository*`, `BuildConfig*`, `RunInvocationURI`, etc.).
- **Dependencies:** Conceptual dependency on Sigstore Fulcio summary format (doc link in comments).
- **Integration role:** Provides rich supply-chain identity details under `SignatureIdentity.Signer`.
- **Risks:** Many optional fields; absent data may mean unsupported issuer/extensions rather than invalid signature.
- **Study notes:** Comments include OID mappings, useful for tracing certificate extension provenance.

### `sources/virtualization-containers/moby/api/types/image/summary.go`
- **Purpose:** Primary lightweight image listing summary model.
- **Important symbols/config:** Required counters/IDs/sizes/tags/digests; optional experimental `Descriptor` and `Manifests`; sentinel `-1` for uncomputed size/count fields.
- **Dependencies:** OCI descriptor, `ManifestSummary`.
- **Integration role:** Used by list/disk-usage style APIs; feeds into `DiskUsage.Items`.
- **Risks:** `Containers`/`SharedSize` may be unset (`-1`), so clients must not assume non-negative metrics are always available.
- **Study notes:** Bridges classic list output with newer multi-platform manifest-aware metadata.

