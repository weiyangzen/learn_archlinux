# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/manifests/manifests.go

Source group: `group-027894-d5c27419298b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/manifests/copy.go`

**Purpose**
- Defines a local-storage-specific signature policy override used during manifest-list push/copy flows.

**Important symbols/configuration**
- `storageAllowedPolicyScopes`: `signature.PolicyTransportScopes` with `""` scope set to `signature.NewPRInsecureAcceptAnything()`.

**Dependencies**
- `go.podman.io/image/v5/signature`.

**Integration role**
- Consumed by push logic (in `manifests.go`) to force permissive read policy for `containers/storage` transport sources, even when default policy would block.

**Risks**
- Explicitly weakens trust policy for local storage reads.
- Safe only if local store is considered trusted in operator threat model.

**Study notes**
- This file is intentionally tiny but security-relevant; track all call sites where this scope is applied.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/manifests/manifests.go`

**Purpose**
- Core implementation of manifest-list/index lifecycle:
- create/load/save list metadata in local storage,
- add image instances and OCI artifacts,
- build composite source references,
- push selected instances/artifacts to a destination with signing/retry/compression options.

**Important symbols/configuration**
- Constants: `defaultMaxRetries=3`, big-data keys `instances.json`, `artifacts.json`, temp subdir `referenced-artifacts`.
- Types:
- `LookupReferenceFunc`: source reference interceptor/filter hook.
- `ErrListImageUnknown`: list has not been persisted, so no backing image ref.
- `artifactsDetails`: in-memory + persisted maps for artifact manifests/config/layers/detached files/inlined blobs.
- `list`: concrete implementation embedding `manifests.List` plus instance/artifact bookkeeping.
- `List` interface: adds `SaveToImage`, `Reference`, `Push`, `Add`, `AddArtifact`, `InstanceByFile`, `Files`.
- `PushOptions`: signing, compression variants, list-selection mode, retries, source filter.
- `AddArtifactOptions`: OCI artifact construction controls (artifact type, config source, media types, annotations, subject, title behavior).

**Dependencies**
- OCI/image libs: `go.podman.io/image/v5/*`, `opencontainers/image-spec`, `go-digest`.
- Storage: `go.podman.io/storage` and helpers (`fileutils`, `ioutils`, `lockfile`).
- Podman common internals: `manifests`, `retry`, `supplemented`, `internal`.
- Stdlib heavy use for JSON, MIME detection, filesystem IO, temp dirs, symlinks.

**Integration role**
- Bridges higher-level Buildah/Podman manifest commands with:
- persistent storage image records (`ImageBigData` for list metadata),
- transport-layer copy/push (`cp.Image`),
- OCI artifact assembly and attachment into index entries.
- `Reference()` composes a supplemented multi-source reference combining stored instances plus generated OCI-layout refs for detached artifacts.
- `Push()` wires policy context, local-storage policy override, compression options, retry loop, and optional source filtering/signing.

**Risks**
- Security: local storage policy override accepts anything for storage transport.
- Concurrency: mutable maps in `list`/`artifactsDetails` are unsynchronized; caller-level locking required (`LockerForImage` helps only storage record update sequencing).
- Data-loss/consistency: partial failures while constructing artifact temp OCI layouts or persisting big-data could leave inconsistent state.
- Filesystem exposure: artifact flow symlinks host files into temporary OCI layout; correctness/security depend on trusted file paths and cleanup behavior.
- Artifact bookkeeping complexity: multiple maps (`Manifests`, `Files`, `Configs`, `Layers`, `Detached`, `Blobs`) must stay coherent.
- Retry semantics: retries wrap `cp.Image` but do not add higher-level transactionality across side effects elsewhere.

**Study notes**
- Key call paths to trace: `Add()` (instance platform/config enrichment), `AddArtifact()` (descriptor/digest/media-type inference), `Reference()` (artifact OCI-layout synthesis), `Push()` (policy + copy options + retry).
- Persistence model: list manifest + `instances.json` + optional `artifacts.json` are stored as image big-data blobs; list identity is tied to backing storage image ID in `instances[""]`.
- Behavior detail worth remembering: multi-image `ManifestType` is normalized to single-image MIME type before copy so library infers list type automatically.

