# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/libartifact/types/errors.go

Source group: `group-035629-3a266115a278`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/libartifact/types/config.go`

- **Purpose**: Defines core option/result data types for artifact operations (get/add/extract/blob selection/mounting) in `libartifact`.
- **Important symbols/configuration**:
  - `GetArtifactOptions`: currently empty extension point for API evolution.
  - `AddOptions`:
    - `Annotations map[string]string`
    - `ArtifactMIMEType string`
    - `Append bool` (commented as incompatible with `ArtifactMIMEType`)
    - `FileMIMEType string` (per-layer media type override)
    - `Replace bool` (remove existing artifact before add)
  - `FilterBlobOptions`: mutually exclusive selectors (`Title` vs `Digest`) for choosing one blob.
  - `ExtractOptions`: embeds `FilterBlobOptions` + `ExcludeTitle bool`.
  - `BlobMountPathOptions`: embeds `FilterBlobOptions`.
  - `BlobMountPath`: resolved mount info (`SourcePath`, `Name`).
  - `ArtifactBlob`: blob payload representation (`io.Reader`, path, file name).
- **Dependencies**:
  - Standard library only: `io` (`io.Reader` abstraction).
  - JSON tags on `AddOptions` imply serialization boundary with APIs/storage/config.
- **Integration role**:
  - This file is a shared contract layer between callers and artifact-manipulation implementation.
  - Embedding `FilterBlobOptions` promotes consistent blob-selection semantics across extract/mount flows.
  - `ArtifactBlob` supports either streaming (`BlobReader`) or filesystem-based (`BlobFilePath`) blob input.
- **Risks / edge cases**:
  - Mutual exclusions (`Append` vs `ArtifactMIMEType`, `Title` vs `Digest`) are documented but not enforced in type system; validation must happen elsewhere.
  - `GetArtifactOptions` being empty can mislead users into expecting behavior toggles that do not exist yet.
  - `ArtifactBlob` allows multiple fields simultaneously; precedence/valid combinations are unspecified here.
- **Study notes**:
  - Trace validation and conflict checks in add/extract call sites.
  - Confirm how `FileMIMEType` interacts with auto-detection logic.
  - Check whether zero-values for selector fields imply “all blobs” or an error in consuming code.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/libartifact/types/errors.go`

- **Purpose**: Centralizes sentinel errors for artifact/reference lifecycle and validation failures.
- **Important symbols/configuration**:
  - Artifact state errors:
    - `ErrArtifactUnnamed`
    - `ErrArtifactNotExist`
    - `ErrArtifactAlreadyExists`
    - `ErrArtifactFileExists`
    - `ErrArtifactBlobTitleInvalid`
  - Reference format error:
    - `ErrTaggedAndDigested` (tag + digest simultaneously, e.g. `:tag@sha256:...`)
- **Dependencies**:
  - Standard library `errors` package (`errors.New`).
- **Integration role**:
  - Provides stable, package-level error identities for callers to match with `errors.Is`.
  - Improves consistency of user-facing and programmatic error handling across libartifact operations.
- **Risks / edge cases**:
  - Correctness depends on downstream code wrapping/returning these sentinels rather than creating duplicate string errors.
  - Error granularity may be insufficient for nuanced diagnostics unless wrapped with context.
- **Study notes**:
  - Inspect usage sites to confirm `errors.Is` compatibility and contextual wrapping patterns.
  - Verify if any operation paths return raw string errors instead of these sentinels, causing mismatch in error handling logic.

