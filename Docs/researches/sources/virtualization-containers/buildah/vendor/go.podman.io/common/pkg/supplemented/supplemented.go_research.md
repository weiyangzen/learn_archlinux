# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/supplemented/supplemented.go

Source group: `group-027932-181517dce285`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/supplemented/errors.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/supplemented/errors.go)

**Purpose**
Defines package-level sentinel errors used by supplemented image source/reference logic.

**Important symbols**
- `ErrDigestNotFound`: alias to `manifests.ErrDigestNotFound`, used when a manifest instance digest lookup fails.
- `ErrBlobNotFound`: local error for inability to resolve which supplemental image contains a requested blob.

**Dependencies**
- Standard `errors`.
- `go.podman.io/common/pkg/manifests` for shared digest-not-found sentinel.

**Integration role**
Provides stable error values consumed in `supplemented.go` (`GetManifest`, `GetBlob`, `GetSignatures`, `LayerInfosForCopy`) so callers can identify lookup failures consistently.

**Risks**
- Minimal file-level risk; semantics depend on upstream `manifests.ErrDigestNotFound` stability.

**Study notes**
- Error aliasing here intentionally ties behavior to broader Podman manifest error conventions.


## [sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/supplemented/supplemented.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/supplemented/supplemented.go)

**Purpose**
Implements a composite `types.ImageReference` / `types.ImageSource` that merges one primary image plus supplemental image references, then resolves manifests/blobs across that combined set.

**Important symbols/configuration**
- `supplementedImageReference`:
  - Embeds base `types.ImageReference`.
  - `references []types.ImageReference`: supplemental refs.
  - `multiple cp.ImageListSelection`: instance-selection mode (`CopySystemImage`, `CopySpecificImages`, `CopyAllImages`).
  - `instances []digest.Digest`: explicit instance filters for `CopySpecificImages`.
- `supplementedImageSource` maps:
  - `sourceDefaultInstances map[types.ImageSource]digest.Digest`
  - `sourceInstancesByInstance map[digest.Digest]types.ImageSource`
  - `instancesByBlobDigest map[digest.Digest]digest.Digest`
- `Reference(...)` clones inputs and returns composite reference.
- `NewImageSource(...)`:
  - Opens primary + supplemental sources.
  - Parses manifests recursively (`addSingle`, `addMulti`).
  - Uses queue (`container/list`) to chase nested multi-image instances.
  - Prioritizes supplemental refs over primary when ordering queued instance reads.
- Accessors:
  - `GetManifest`, `GetBlob`, `GetSignatures`, `LayerInfosForCopy`.
- Lifecycle/threading:
  - `Close` deduplicates close calls and aggregates errors via `multierror`.
  - `HasThreadSafeGetBlob` checks all unique underlying sources.

**Dependencies**
- Podman image stack: `image`, `manifest`, `types`, `transports`, `copy`.
- OCI digests: `opencontainers/go-digest`.
- Logging: `sirupsen/logrus`.
- Error aggregation: `hashicorp/go-multierror`.
- Go stdlib: `context`, `container/list`, `io`, `slices`, `fmt`, `errors`.

**Integration role**
Acts as routing glue for copy/pull workflows needing data from multiple related images/artifacts, while presenting a single `types.ImageSource` interface to higher-level image copy logic.

**Risks**
- `instancesByBlobDigest` is mutable and updated in `LayerInfosForCopy`; no explicit locking, so concurrent use could race unless caller serializes access.
- Missing-instance behavior is strict: queued manifest fetch failures currently error out (commented fallback indicates prior tolerance idea).
- Blob-to-instance mapping is “last write wins”; overlapping blob digests across instances are treated as interchangeable by digest, which may hide provenance assumptions.
- `DeleteImage` intentionally unimplemented.

**Study notes**
- Key design pattern: precompute lookup maps from manifest parsing, then resolve runtime `GetBlob`/`GetManifest` by digest-based routing.
- Default instance normalization (`instanceDigest == default => nil`) is important because underlying `ImageSource` APIs treat nil as default-instance selector.
- Queue ordering (`PushFront` for supplemental, `PushBack` for top) encodes preference policy when duplicate instances may exist across refs.

