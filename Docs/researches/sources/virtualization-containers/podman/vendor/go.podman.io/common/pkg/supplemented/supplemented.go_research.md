# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/supplemented/supplemented.go

Source group: `group-035651-849a44dcfc95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/supplemented/errors.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/supplemented/errors.go)

- Purpose: defines package-level sentinel errors used by supplemented image resolution.
- Important symbols:
- `ErrDigestNotFound`: re-export of `manifests.ErrDigestNotFound` for missing manifest-instance digest lookups.
- `ErrBlobNotFound`: local sentinel for failure to map a blob digest to a source image/instance.
- Dependencies:
- stdlib `errors` for local sentinel creation.
- `go.podman.io/common/pkg/manifests` for shared digest-not-found semantic.
- Integration role: shared error contract consumed in `supplementedImageSource` methods (`GetManifest`, `GetBlob`, `GetSignatures`, `LayerInfosForCopy`) to provide consistent wrapped errors.
- Risks:
- Error identity for `ErrDigestNotFound` is coupled to external package behavior; if upstream changes sentinel usage, matching behavior may shift.
- Study notes:
- Keep in mind this file intentionally centralizes user-visible failure categories (digest mapping vs blob mapping).

### [sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/supplemented/supplemented.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/supplemented/supplemented.go)

- Purpose: composes one primary image reference with supplemental references, building a synthetic `types.ImageSource` that can serve manifests/blobs across all referenced images.
- Important symbols/configuration:
- `supplementedImageReference`: wrapper over `types.ImageReference`; stores supplemental refs, list-selection mode (`cp.ImageListSelection`), optional specific instance digests.
- `supplementedImageSource`: runtime composite source with lookup maps:
- `sourceDefaultInstances`: source -> default manifest digest.
- `sourceInstancesByInstance`: manifest digest -> source.
- `instancesByBlobDigest`: blob digest -> manifest digest.
- `Reference(...)`: constructor that defensively copies selected instance digest list.
- `NewImageSource(...)`: core assembly flow; opens sources, reads default manifests, recursively/iteratively indexes single-image and multi-image manifests.
- `addSingle` / `addMulti`: local helpers to parse manifests and populate digest maps/queue.
- `GetManifest` / `GetBlob` / `GetSignatures` / `LayerInfosForCopy`: route calls to the correct underlying source by digest mapping.
- `Close`: deduplicated close of underlying sources with `multierror` aggregation.
- Dependencies:
- Podman/image stack: `go.podman.io/image/v5/{copy,image,manifest,transports,types}`.
- OCI digest: `github.com/opencontainers/go-digest`.
- Logging: `github.com/sirupsen/logrus`.
- Error aggregation: `github.com/hashicorp/go-multierror`.
- Integration role:
- Acts as an adapter layer for copy/pull workflows needing blobs/manifests distributed across related images (e.g., list/index plus supplemental artifact sources) while exposing a single `types.ImageSource` interface.
- Selection behavior is governed by `cp.CopySystemImage`, `cp.CopySpecificImages`, `cp.CopyAllImages`.
- Risks:
- Thread safety: internal maps are mutable (notably `instancesByBlobDigest` updated in `LayerInfosForCopy`) with no locking; concurrent callers beyond `GetBlob` assumptions may race.
- Large/sensitive error payloads: some parse/digest failures include full manifest bytes in error strings.
- Lookup fragility: blob-to-instance mapping depends on successfully parsed manifests/layer infos; missing or non-standard manifests can cause `ErrBlobNotFound`.
- Manifest traversal failure is mostly fail-fast (missing queued instance returns error), with commented-out tolerant path indicating unresolved policy tradeoff.
- Study notes:
- Read path order matters: supplemental sources are prioritized in queue ordering (`PushFront`) over top source when chasing instances.
- The `""` digest key in `sourceInstancesByInstance` is a sentinel for the primary/top source default access path.
- `GetManifest`/`GetSignatures` normalize `instanceDigest=nil` when request matches a source’s default manifest, to satisfy source API expectations.

