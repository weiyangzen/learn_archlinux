# Research: sources/virtualization-containers/containerd/core/images/importexport.go

Source group: `group-028375-461d5e21e161`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/core/images/annotations.go`
- Purpose: centralizes containerd-specific descriptor annotation keys used during image graph traversal/import logic.
- Important symbols:
  - `AnnotationImageName`: binds an OCI descriptor in `index.json` to containerd `Image.Name`.
  - `AnnotationManifestSubject`: marks a descriptor as a referrer to another manifest digest.
- Dependencies: none (constants only).
- Integration role: consumed by traversal/GC labeling logic (notably `SetReferrers` and `ChildGCLabels`) to distinguish normal children vs referrer edges.
- Risks: annotation keys are stringly-typed contracts; typo or drift breaks cross-component behavior silently.
- Study notes: trace where `AnnotationImageName` is read on import/export paths to confirm image record creation rules.

## FILE: `sources/virtualization-containers/containerd/core/images/diffid.go`
- Purpose: computes layer `diffID` (uncompressed digest) from a layer descriptor.
- Important symbols:
  - `GetDiffID(ctx, cs, desc)`: fast-path for known uncompressed layer media types; otherwise reads blob, decompresses stream, hashes uncompressed bytes, caches result in content labels.
  - `labels.LabelUncompressed`: cache key to avoid recomputation.
- Dependencies:
  - `content.Store` (`Info`, `ReaderAt`, `Update`)
  - `compression.DecompressStream`
  - OCI digest/types packages.
- Integration role: supports unpack/snapshot verification and rootfs consistency checks where uncompressed layer identity is required.
- Risks:
  - Full decompression + hashing is expensive for large layers.
  - Label update is best-effort; cache miss can repeat work.
  - `ra.Close()` is called explicitly and also deferred; usually harmless but relies on idempotent close semantics.
- Study notes: compare callers’ expectations for cache persistence and whether retries or concurrent calls can duplicate work.

## FILE: `sources/virtualization-containers/containerd/core/images/handlers.go`
- Purpose: provides the descriptor-walk/dispatch framework and composable handler middleware for image graphs.
- Important symbols:
  - Control errors: `ErrSkipDesc`, `ErrStopHandler`, `ErrEmptyWalk`.
  - Core APIs: `Handler`, `HandlerFunc`, `Handlers`, `Walk`, `WalkNotEmpty`, `Dispatch`.
  - Wrappers: `ChildrenHandler`, `SetReferrers`, `SetChildrenLabels`, `SetChildrenMappedLabels`, `FilterPlatforms`, `LimitManifests`.
- Dependencies:
  - `content` interfaces (provider/manager/referrers provider)
  - `errgroup`, `semaphore` for concurrent dispatch
  - `platforms` matching/sorting.
- Integration role: this is the orchestration layer used by fetch, GC reference labeling, platform filtering, and referrer expansion.
- Risks:
  - `Dispatch` is recursive + parallel; very large graphs can create high goroutine pressure without limiter.
  - `SetChildrenMappedLabels` assumes non-empty label keys (`key[len(key)-1]`), so custom `labelMap` returning empty strings can panic.
  - Label updates are per-parent descriptor and can fail hard (returns error), affecting traversal workflows.
- Study notes: inspect call sites to see which wrapper ordering is enforced (especially filter vs labeling vs limiting).

## FILE: `sources/virtualization-containers/containerd/core/images/image.go`
- Purpose: defines image metadata model and core image graph resolution helpers (manifest/config/platform/children/size/check).
- Important symbols/config:
  - Data model: `Image`, `Store`, delete options (`SynchronousDelete`, `DeleteTarget`).
  - Resolution APIs: `Manifest`, `Config`, `Platforms`, `Children`, `RootFS`, `ConfigPlatform`.
  - Validation: `validateMediaType` rejects schema1 and manifest/index mismatches.
  - Utility: `Check` verifies presence of config+layers for a selected manifest.
- Dependencies:
  - `content.Provider` blob reads
  - `platforms.MatchComparer`
  - OCI spec JSON structs
  - shared walker/handler utilities from this package.
- Integration role: this file is the main domain logic connecting raw OCI blobs to containerd image operations.
- Risks:
  - `Check` currently returns `available=true` even when `missing` is non-empty (semantic inconsistency with docstring).
  - `Manifest` behavior when `platform == nil` can traverse many candidates and returns first collected manifest; selection policy may be surprising in multi-arch indexes.
  - `validateMediaType` is shape-based, not full schema validation.
- Study notes: verify whether callers ignore `available` and instead inspect `missing`; if not, this is a correctness bug.

## FILE: `sources/virtualization-containers/containerd/core/images/image_test.go`
- Purpose: unit tests for `validateMediaType`.
- Important coverage:
  - Manifest-vs-index structural mismatch detection.
  - `mediaType` field compatibility checks across Docker v2 and OCI equivalents.
  - Schema1 (`fsLayers`) rejection.
- Dependencies: `testing`, `testify/assert`, `testify/require`, OCI types.
- Integration role: regression guard for media-type validation logic used by `Manifest`/`Children`.
- Risks:
  - No tests here for `Manifest`, `Check`, `Platforms`, or traversal behavior.
  - Does not test malformed/empty descriptors beyond media-type framing.
- Study notes: add targeted tests for `Check` availability semantics and platform selection edge-cases.

## FILE: `sources/virtualization-containers/containerd/core/images/importexport.go`
- Purpose: declares import/export interfaces for image archive flows.
- Important symbols:
  - `Importer.Import(ctx, store, reader) -> descriptor`
  - `Exporter.Export(ctx, provider, desc, writer)`
- Dependencies: `content.Store`/`content.Provider`, `io`.
- Integration role: abstraction seam for tar-based image transfer implementations.
- Risks: interface-only file; behavioral guarantees (format, annotations, multi-platform handling) are defined in implementations, not here.
- Study notes: locate concrete implementations to understand archive layout compatibility and failure semantics.

## FILE: `sources/virtualization-containers/containerd/core/images/mediatypes.go`
- Purpose: canonical media-type constants and classification/parsing helpers for layers, manifests, configs, attestations, and GC label mapping.
- Important symbols/config:
  - Constants for Docker/OCI/containerd checkpoint/encrypted/EROFS/in-toto media types.
  - `DiffCompression`: infers compression for layer media types.
  - `parseMediaTypes`: splits and sorts suffix extensions.
  - Type predicates: `IsLayerType`, `IsManifestType`, `IsIndexType`, `IsConfigType`, `IsKnownConfig`, `IsAttestationType`, `IsNonDistributable`.
  - GC label derivation: `ChildGCLabels`, `ChildGCLabelsFilterLayers`.
- Dependencies: `errdefs`, OCI spec types, string/sort utilities.
- Integration role: foundational policy layer used by traversal, diffID calculation, GC reference labeling, and type-based branching across this package.
- Risks:
  - Media-type handling is explicit/enumerated; new formats require code updates or they fall into unknown paths.
  - `parseMediaTypes` sorts suffixes; logic that depends on original extension order cannot use it.
  - GC label behavior depends on descriptor annotations (`AnnotationManifestSubject`), so missing annotation changes referrer retention semantics.
- Study notes: map all call sites of `DiffCompression` and `ChildGCLabels` to confirm behavior for encrypted/wrapped layer types.

