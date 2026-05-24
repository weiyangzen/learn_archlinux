# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/libartifact/store_reference.go

Source group: `group-035628-6d55fac01db6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/libartifact/artifact.go`
- **Purpose**: Core in-memory model for one artifact (`Artifact`) plus helper list type (`ArtifactList`).
- **Important symbols/config**: `Artifact.Digest`, `Artifact.Name`, `Artifact.Manifest *manifest.OCI1`, private `rawManifest`; `TotalSizeBytes()`, `GetName()`, `SetName()`.
- **Dependencies**: `go-digest`, `manifest.OCI1`, local `types.ErrArtifactUnnamed`.
- **Integration role**: Returned by store read APIs (`Inspect`, `List`) and used by add/extract paths for layer metadata.
- **Risks**: `TotalSizeBytes()` assumes `Manifest` is non-nil; safety relies on constructor/read paths honoring comment guarantee.
- **Study notes**: `rawManifest` preserves on-disk bytes for digest stability and potential exact re-serialization comparisons.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/libartifact/events.go`
- **Purpose**: Event model and async event emission for artifact operations (build tag `!remote`).
- **Important symbols/config**: `EventType` enum (`Pull`, `Push`, `Remove`, `Add`), `Event` struct, `writeEvent()`.
- **Dependencies**: `time`, `logrus`, `ArtifactStore.eventChannel`.
- **Integration role**: Called from mutating store ops after successful actions to notify listeners.
- **Risks**: Event drop after 2s timeout is intentional; consumers must drain channel promptly. `EventChannel` lifecycle is not concurrency-safe with `CloseEventChannel`.
- **Study notes**: Buffer size 100 + timeout is backpressure guard, favoring operation progress over guaranteed telemetry delivery.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/libartifact/reference.go`
- **Purpose**: Strict parsing/normalization of external artifact references.
- **Important symbols/config**: `ArtifactReference{ref reference.Named}`, `NewArtifactReference`, `stringToNamed`, `RepoName`, `String`, `ToArtifactStoreReference`.
- **Dependencies**: `docker/reference` parsing, `types.ErrTaggedAndDigested`.
- **Integration role**: Input type for `Pull/Push/Add`; enforces canonical tagged form (`TagNameOnly`, default tag typically `latest`).
- **Risks**: Explicitly rejects `repo:tag@digest`; partial digests are not accepted here (handled by store reference type).
- **Study notes**: Normalization is centralized in `stringToNamed`, reused by store-side parsing.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/libartifact/store.go`
- **Purpose**: Main artifact store engine for local OCI layout: lifecycle, lookup, add/append/replace, pull/push, list/inspect/remove, extract/mount-path helpers.
- **Important symbols/config**: `ArtifactStore` fields (`SystemContext`, `storePath`, `lock`, `eventChannel`), `ManifestSchemaVersion=2`, lock-guarded methods, helper funcs (`findDigest`, `generateArtifactBlobName`, `determineBlobMIMEType`, `getManifest`).
- **Dependencies**: OCI/image stack (`go.podman.io/image/v5` layout/docker/manifest/types), `libimage` copier, lockfile/fileutils, `specs-go/v1`, `logrus`.
- **Integration role**: Central boundary between Podman artifact commands and on-disk OCI layout store; translates names/digests to blobs/manifests and emits events.
- **Risks**:
  - Multiple `FIX ME` comments note known locking bugs: helper assumes locked store but callers may not hold lock.
  - `Add` unlocks mid-operation (“ugly as hell” comment); correctness depends on careful relock/flow.
  - `determineBlobMIMEType` returns a `nil` reader for file-path mode; safe only because later path mode uses `PutBlobFromLocalFile`.
  - Extraction helpers are explicitly “trusted source only” (no digest verification of stream contents).
  - Filename safety blocks path separators but still depends on callers for destination-directory policy.
- **Study notes**:
  - Append flow clones existing manifest, appends layers, commits new manifest, then deletes prior untagged manifest via `cleanupAfterAppend`.
  - `createEmptyStanza` ensures `{}` config blob exists at expected path.
  - Lookup supports name, name@digest, full digest, and partial digest prefixes; partial match ambiguity is handled with explicit error.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/libartifact/store_reference.go`
- **Purpose**: Represents references for objects expected to exist in local store, allowing looser input than registry refs.
- **Important symbols/config**: `ArtifactStoreReference{ref *reference.Named, possibleDigest string}`, `NewArtifactStorageReference`.
- **Dependencies**: shared `stringToNamed`, `types.ErrTaggedAndDigested`.
- **Integration role**: Used by `Inspect`, `Remove`, `Extract`, etc., enabling lookup by canonical name or digest prefix.
- **Risks**: Non-reference strings are accepted as `possibleDigest`; validity is deferred to lookup stage.
- **Study notes**: Distinguishes strict external reference parsing (`ArtifactReference`) from permissive local lookup UX.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/libartifact/unparsed.go`
- **Purpose**: Minimal `UnparsedImage`-like wrapper used during commit of generated manifest (build tag `!remote`).
- **Important symbols/config**: `unparsedArtifactImage`, `Manifest()`, `Signatures()`, `newUnparsedArtifactImage`.
- **Dependencies**: `types.ImageReference`, OCI spec manifest struct, JSON marshaling.
- **Integration role**: Passed to `imageDest.Commit` in `Add` so commit path can consume manifest bytes/reference.
- **Risks**: `Manifest()` returns media type `specV1.MediaTypeImageIndex` while marshaling a `specV1.Manifest`; this mismatch is notable and could cause compatibility confusion depending on downstream validation strictness.
- **Study notes**: `Signatures()` always empty; signing is out of scope for this path.

