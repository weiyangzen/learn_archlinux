# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/manifests/manifests.go

Source group: `group-035600-36c84b7433f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/manifests/copy.go`

### Purpose
Defines a local-signature-policy override used when pushing/copying manifest lists so local storage can always be read as a source.

### Important symbols / configuration
- `storageAllowedPolicyScopes`: `signature.PolicyTransportScopes` with empty-scope rule:
  - `signature.NewPRInsecureAcceptAnything()`
- Scope key `""` implies default scope for the transport policy map entry.

### Dependencies
- `go.podman.io/image/v5/signature`

### Integration role
- Consumed by push logic (in `manifests.go`) to override policy for `storage` transport before constructing `signature.PolicyContext`.

### Risks
- Explicitly disables signature enforcement for local storage reads; safe only if used narrowly for source-readability.
- If reused outside intended path, may weaken trust guarantees.

### Study notes
- Track every caller of `storageAllowedPolicyScopes` to confirm policy relaxation is strictly local-source scoped and not applied to destination verification.

---

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/manifests/manifests.go`

### Purpose
Implements high-level manifest-list/index lifecycle for Podman/libimage:
- create/load/save local list state,
- add image instances or OCI artifacts,
- synthesize a copy source reference (including artifact OCI-layout staging),
- push selected instances/artifacts with signing/compression/retry behavior.

### Important symbols / configuration
- Constants:
  - `defaultMaxRetries = 3`
  - big-data keys: `instancesData`, `artifactsData`
  - temp artifact staging dir prefix: `pushingArtifactsSubdirectory`
- Types:
  - `LookupReferenceFunc`: source-reference hook/filter.
  - `ErrListImageUnknown`: raised if list not saved before reference build.
  - `artifactsDetails`: in-memory + persisted maps of manifest/blob/file linkage.
  - `list`: concrete impl embedding `manifests.List` plus `instances` and `artifacts`.
  - `List` interface: extends base list with persistence, reference, push, add/add-artifact, file lookup.
  - `PushOptions`, `AddArtifactOptions`: operational knobs.
- Core methods/functions:
  - `Create`, `LoadFromImage`, `SaveToImage`
  - `Reference` (builds composite/supplemented source with optional OCI artifact layouts)
  - `Push` (policy context, manifest-type normalization, compression variants, retry wrapper around `cp.Image`)
  - `Add` (handles single image vs multi-image list; platform/config extraction)
  - `AddArtifact` (constructs OCI artifact manifest, tracks detached/inlined blobs)
  - `Remove`, `LockerForImage`
  - helpers: `prepareAddWithCompression`, `mapToSlice`, `Files`, `InstanceByFile`

### Dependencies
- OCI/image primitives: `opencontainers/go-digest`, `image-spec v1`, `go.podman.io/image/v5/{manifest,image,copy,...}`
- Storage and locking: `go.podman.io/storage`, `lockfile`, `fileutils`, `ioutils`
- Podman/common packages: `manifests`, `retry`, `supplemented`, `internal`
- Signing: `signature`, `signer`
- Stdlib-heavy: JSON, filesystem, MIME/type sniffing, HTTP detect content type, time/retry config.

### Integration role
- Bridges local storage metadata (`ImageBigData`) and transport-level copy/push pipeline.
- Converts index + referenced content into source references understood by containers/image copy engine.
- Supports artifact workflows (ORAS-style) by staging per-artifact OCI layouts and attaching them as supplemental references.

### Risks
- Security/trust:
  - `Push` overrides storage policy to insecure-accept-anything for local transport reads.
- Concurrency/data races:
  - `SaveToImage` can overwrite list metadata; lock usage is advisory via `LockerForImage`.
- Artifact staging complexity:
  - temp dirs, symlinks, detached blob bookkeeping; mismatch in `artifacts.*` maps causes internal errors.
- Consistency:
  - multiple maps (`Manifests/Files/Configs/Layers/Detached/Blobs`) must stay synchronized.
- Input edge cases:
  - media type inference from extension/content can be ambiguous;
  - config descriptor/file combinations can fail late if inconsistent.
- Retry semantics:
  - retries wrap copy call, but side effects/logging at destination depend on underlying copy behavior.

### Study notes
- Follow persistence path: `LoadFromImage`/`SaveToImage` and exact big-data keys.
- Trace `Reference` artifact branch carefully; it is the least trivial path (temporary OCI layout generation + supplementation).
- Compare `Add` vs `AddArtifact` index-entry population for platform/artifact-type parity.
- Review callers of `LockerForImage`; correctness depends on external lock discipline, not enforced internally.


