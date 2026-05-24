# Research: sources/virtualization-containers/moby/daemon/containerd/image_identity_test.go

Source group: `group-032414-3bd63e9b99d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/containerd/cache.go`
- **Purpose:** Adapts `ImageService` to the legacy builder cache interface (`builder.ImageCache`) and manages parent/child cache metadata.
- **Important symbols/config:** `cacheAdaptor`; builder labels (`imageLabelClassicBuilderParent`, `imageLabelClassicBuilderContainerConfig`, `imageLabelClassicBuilderFromScratch`); content label `contentLabelGcRefContainerConfig`; `findContentByUncompressedDigest`.
- **Dependencies:** containerd content APIs, image-manifest walking, Moby `image`, `layer`, `multierror`, and `errdefs`.
- **Integration role:** Bridge between classic builder cache operations (`Get`, `Create`, parent links, children) and containerd-backed image/content stores.
- **Risks:** Heavy use of `context.TODO()`, sentinel-error control flow (`errFound`), and label/data inconsistency across multiple refs can produce partial or stale cache behavior.
- **Study notes:** Track how container config is stored/retrieved via content labels; this file is core for legacy builder compatibility.

## `sources/virtualization-containers/moby/daemon/containerd/fake_service_test.go`
- **Purpose:** Provides test scaffolding for containerd-backed `ImageService` plus fake content stores.
- **Important symbols/config:** `fakeImageService`, `noopLeasesManager`, `blobsDirContentStore` (filesystem-backed minimal content store), `delayedStore` (fixed overhead wrapper).
- **Dependencies:** containerd client `WithServices`, metadata image store, in-memory container store, daemon events.
- **Integration role:** Enables deterministic unit/benchmark tests without real daemon/containerd runtime.
- **Risks:** Fake stores are partial (`read-only`, many methods “not implemented”); behavior can diverge from production.
- **Study notes:** `delayedStore` is used to model RPC-like latency for image-list benchmarks.

## `sources/virtualization-containers/moby/daemon/containerd/handlers.go`
- **Purpose:** Utility handlers for descriptor traversal over only locally present content.
- **Important symbols/config:** `walkPresentChildren`, `presentChildrenHandler`.
- **Dependencies:** containerd `images.Walk`, `images.Children`, content store `Info`.
- **Integration role:** Shared traversal primitive used by list/export/delete/prune-style operations that must skip missing blobs.
- **Risks:** Missing content is silently skipped by design, which can hide incomplete image states from callers.
- **Study notes:** This wrapper is key to “best-effort” behavior across partial image content.

## `sources/virtualization-containers/moby/daemon/containerd/image.go`
- **Purpose:** Core image resolution/get logic by name, digest, or truncated ID, with platform-aware manifest selection.
- **Important symbols/config:** `GetImage`, `resolveImage`, `resolveAllReferences`, `getBestPresentImageManifest`, `checkTruncatedID`, `errPlatformNotFound`, `errInconsistentData`.
- **Dependencies:** distribution reference parsing, containerd image store filters, platform matching, Docker OCI config conversion.
- **Integration role:** Central lookup path used by inspect/list/delete/build/import/export workflows.
- **Risks:** Ambiguity handling and retry-on-inconsistency are subtle; label conflicts return `Conflict`; short-ID matching can be surprising.
- **Study notes:** `resolveAllReferences` is especially important for delete/untag semantics.

## `sources/virtualization-containers/moby/daemon/containerd/image_builder.go`
- **Purpose:** Implements classic builder image/layer operations on top of containerd snapshots/content.
- **Important symbols/config:** Builder labels/content labels constants; `GetImageAndReleasableLayer`; `rolayer`/`rwlayer`; `CreateImage`; `createImageOCI`; `writeContentsForImage`.
- **Dependencies:** containerd snapshots/diff/content/leases, archive empty-layer checks, Docker config/image conversion.
- **Integration role:** Connects Dockerfile build steps to containerd image creation, snapshot commits, and unpack.
- **Risks:** Lease/mount cleanup paths are complex; relies on labels for GC/linking; partial failures can leak temporary resources if cleanup paths fail.
- **Study notes:** Understand GC-reference labels and lease lifecycle first; they explain most image retention behavior.

## `sources/virtualization-containers/moby/daemon/containerd/image_changes.go`
- **Purpose:** Computes filesystem diffs between container RW layer and parent snapshot view.
- **Important symbols/config:** `Changes`, parent view key generation, `archive.ChangesDirs`.
- **Dependencies:** containerd snapshotter `Stat/View/Remove`, Moby RWLayer mount/unmount, readonly temp mount helper.
- **Integration role:** Backend for `docker diff`-style change reporting.
- **Risks:** `snapshotter.View` error is ignored in assignment (`imageMounts, _`), which may defer failure into later stages.
- **Study notes:** Compare this with commit diff flow for consistency in snapshot parent handling.

## `sources/virtualization-containers/moby/daemon/containerd/image_children.go`
- **Purpose:** Parent/child graph helpers based on builder labels.
- **Important symbols/config:** `getImagesWithLabel`, `Children`, `parents`.
- **Dependencies:** image store label filtering, digest parse, `resolveImage`.
- **Integration role:** Used by delete/prune paths to find descendants or dangling ancestors.
- **Risks:** Depends on legacy builder labels being present/correct; invalid parent digest labels fail traversal.
- **Study notes:** This is label-graph logic, not OCI parentage logic.

## `sources/virtualization-containers/moby/daemon/containerd/image_commit.go`
- **Purpose:** Commits container filesystem state into a new OCI image (plus builder shim `CommitBuildStep`).
- **Important symbols/config:** `CommitImage`, `createDiff`, `applyDiffLayer`, `generateCommitImageConfig`, `uniquePart`.
- **Dependencies:** snapshotter compare/apply, content store diff blobs, ID-mapping unremap helpers, image OCI creation.
- **Integration role:** Main backend for container commit and legacy builder commit-step flow.
- **Risks:** Many temp snapshot paths and best-effort cleanup; id-mapping paths are complex and error-prone.
- **Study notes:** Read `createDiff` with and without id-mapping; this is where commit correctness is determined.

## `sources/virtualization-containers/moby/daemon/containerd/image_delete.go`
- **Purpose:** Implements Docker-compatible image delete/untag behavior with force/prune/platform options.
- **Important symbols/config:** `ImageDelete`, `deleteImagePlatforms`, `deleteAll`, `imageDeleteHelper`, `getSameReferences`, conflict bitmask/types.
- **Dependencies:** reference parsing, container store usage checks, label-based children tracking, content deletion helpers.
- **Integration role:** Coordinates ref untagging, digest deletion, conflict checks, event emission.
- **Risks:** Platform-specific delete directly removes descriptors and has TODO for shared-target safety; multi-ref semantics are subtle.
- **Study notes:** `resolveAllReferences` + `getSameReferences` together define most surprising delete outcomes.

## `sources/virtualization-containers/moby/daemon/containerd/image_delete_test.go`
- **Purpose:** Table-driven tests for delete behavior across reference forms and shared targets.
- **Important symbols/config:** `TestImageDelete`, lightweight `testContainerStore` (always empty).
- **Dependencies:** metadata image store and `ImageDelete` path.
- **Integration role:** Validates untag/delete resolution and remaining image-set behavior.
- **Risks:** No container-conflict coverage, no event/record deep assertions yet (`TODO`s).
- **Study notes:** Good reference for expected behavior of digest/tag/repo combinations.

## `sources/virtualization-containers/moby/daemon/containerd/image_events.go`
- **Purpose:** Emits image events with safe attribute copying.
- **Important symbols/config:** `LogImageEvent`, `logImageEvent`, `copyAttributes`.
- **Dependencies:** daemon events service, `GetImage` for labels.
- **Integration role:** Shared event instrumentation for pull/load/save/delete/tag-like operations.
- **Risks:** `delete` events may lack config labels (expected); event attributes depend on image availability timing.
- **Study notes:** `context.WithoutCancel` is intentionally used to avoid dropped events.

## `sources/virtualization-containers/moby/daemon/containerd/image_exporter.go`
- **Purpose:** Implements image export (`save`) and load (`load`) with platform/referrer handling.
- **Important symbols/config:** `ExportImage`, `LoadImage`, `leaseContent`, `verifyImagesProvidePlatform`, `referrersForImport`, `referrersForExport`.
- **Dependencies:** containerd archive import/export APIs, content store, platform matchers, reference parsing.
- **Integration role:** Main tar-based interchange path; also warms identity cache and unpacks on load.
- **Risks:** Complex behavior around missing platform content; descriptor/name annotation rewriting can be subtle.
- **Study notes:** Single-platform export path intentionally rewrites target for compatibility expectations.

## `sources/virtualization-containers/moby/daemon/containerd/image_history.go`
- **Purpose:** Produces API history entries from image config history + snapshot usage + builder parent labels.
- **Important symbols/config:** `ImageHistory`, `getImageTags`, `getParentsByBuilderLabel`.
- **Dependencies:** platform manifest selection, snapshotter usage, image store label lookup.
- **Integration role:** Backend for `docker history`.
- **Risks:** Parent lineage is legacy-label based only; missing snapshots produce warnings and zero sizes.
- **Study notes:** History order is rebuilt by prepending entries, then IDs/tags are attached via parent walk.

## `sources/virtualization-containers/moby/daemon/containerd/image_identity.go`
- **Purpose:** Builds image identity metadata (build/pull/signature), with in-memory + persistent cache and background refresh.
- **Important symbols/config:** TTL constants, `imageIdentityWithCachePolicy`, `computeSignatureIdentity`, transient-error detection, cache-key parse/build, maintenance goroutines.
- **Dependencies:** content labels, policy-helpers signature verification, singleflight, errgroup, identitycache backend.
- **Integration role:** Powers optional identity fields in inspect/list and avoids expensive repeated verification.
- **Risks:** Transient classification partly string-based; background refresh lifecycle/stop semantics are nuanced.
- **Study notes:** Distinguish cache-only path (`imageIdentityFromCache`) from compute path (`imageIdentity`).

## `sources/virtualization-containers/moby/daemon/containerd/image_identity_test.go`
- **Purpose:** Verifies identity cache correctness, TTL behavior, persistence, refresh, and transient-error detection.
- **Important symbols/config:** Deep-copy tests, expired/zero-TTL tests, bolt backend restart persistence, refresh-key behavior, label parsing tests.
- **Dependencies:** local content store, metadata DB, identitycache backend, fake image service.
- **Integration role:** Safety net for concurrency/cache mutability and cache policy behavior.
- **Risks:** Mostly unit-level; does not fully simulate external verifier/network systems.
- **Study notes:** Excellent source for intended cache semantics and edge-case policy.

## `sources/virtualization-containers/moby/daemon/containerd/image_import.go`
- **Purpose:** Implements `docker import`-style single-layer image creation from tar stream + Dockerfile config changes.
- **Important symbols/config:** `ImportImage`, `saveArchive`, `writeCompressedBlob`, `compressAndWriteBlob`, `fillUncompressedLabel`, `storeJson`.
- **Dependencies:** compression detection/recompression, content store writes, dockerfile config builder, manifest/config construction.
- **Integration role:** Converts raw filesystem tar into OCI image + image-store entry + unpack.
- **Risks:** Stream/pipeline concurrency is intricate; incorrect label update could break uncompressed-digest linkage.
- **Study notes:** Compression branches (gzip/zstd passthrough vs recompress) are key behavior.

## `sources/virtualization-containers/moby/daemon/containerd/image_import_test.go`
- **Purpose:** Regression test for container config conversion (`ExposedPorts` mapping).
- **Important symbols/config:** `TestContainerConfigToDockerImageConfig`.
- **Dependencies:** container/network config types.
- **Integration role:** Guards API/config serialization correctness for import/build paths.
- **Risks:** Very narrow scope.
- **Study notes:** Confirms expected map-key normalization (`"80/tcp"`).

## `sources/virtualization-containers/moby/daemon/containerd/image_inspect.go`
- **Purpose:** Builds detailed inspect response with platform-aware manifest selection, tags/digests, sizes, manifests, and optional identity.
- **Important symbols/config:** `ImageInspect`, `collectRepoTagsAndDigests`, `size`.
- **Dependencies:** image resolution, multi-platform summary, content dispatch, reference parsing, identity subsystem.
- **Integration role:** Backend for `docker image inspect`.
- **Risks:** Snapshot of state can race deletion (`errInconsistentData`); malformed names are tolerated but logged.
- **Study notes:** `opts.Manifests`/`opts.Identity` gate expensive work.

## `sources/virtualization-containers/moby/daemon/containerd/image_inspect_test.go`
- **Purpose:** Tests inspect behavior with missing blobs, multi-platform selection, and manifest inclusion options.
- **Important symbols/config:** `TestImageInspect` subtests for `manifests` flag and `Platform` option.
- **Dependencies:** specialimage fixtures, fake service, blob deletion.
- **Integration role:** Validates inspect robustness on partial content stores.
- **Risks:** Uses fake snapshot/content environment; unpack/size realism limited.
- **Study notes:** Demonstrates inspect should still return config/rootfs metadata when some layer blobs are missing.

## `sources/virtualization-containers/moby/daemon/containerd/image_list.go`
- **Purpose:** Implements image listing with filters, platform summaries, manifest metadata, optional shared-size and identity enrichment.
- **Important symbols/config:** `Images`, `multiPlatformSummary`, `imageSummary`, `setupFilters`, `setupLabelFilter`, `computeSharedSize`, `readJSON`.
- **Dependencies:** containerd content traversal, reference parsing, platform matching, container store, errgroup concurrency.
- **Integration role:** Backend for `docker image ls` and richer API summaries.
- **Risks:** Potentially expensive (many content walks, per-image config reads); filter semantics are complex and easy to misread.
- **Study notes:** `multiPlatformSummary` is a central aggregation primitive reused by inspect/identity-related paths.

## `sources/virtualization-containers/moby/daemon/containerd/image_list_test.go`
- **Purpose:** Benchmarks and validates list behavior across many image shapes, size accounting, shared-size logic, and identity cache usage.
- **Important symbols/config:** `BenchmarkImageList`, `TestImageListCheckTotalSize`, `TestImageListIdentity*`, `TestComputeSharedSizeIncludesSharedContentBlobs`.
- **Dependencies:** specialimage fixtures, delayed content store, fake service.
- **Integration role:** Regression coverage for listing correctness/perf-sensitive logic.
- **Risks:** Some assertions reflect test snapshotter limitations (not real unpack sizes).
- **Study notes:** Good map from image topology to expected `Manifests`, `Size`, and shared-size outcomes.

## `sources/virtualization-containers/moby/daemon/containerd/image_load_test.go`
- **Purpose:** End-to-end tests for `LoadImage` platform filtering and missing-content error behavior.
- **Important symbols/config:** `TestImageLoad`, `verifyImagePlatforms`, cleanup helper.
- **Dependencies:** local labeled content store, archive tar creation, specialimage fixtures.
- **Integration role:** Validates user-facing load semantics for requested platform sets.
- **Risks:** Fixture assumptions (manifest ordering) are noted in comments.
- **Study notes:** Confirms distinction between “platform not present” vs “platform present but blobs missing”.

## `sources/virtualization-containers/moby/daemon/containerd/image_manifest.go`
- **Purpose:** Defines `ImageManifest` wrapper and manifest traversal helpers for per-platform operations.
- **Important symbols/config:** `walkImageManifests`, `walkReachableImageManifests`, `ImageManifest` methods (`IsPseudoImage`, `CheckContentAvailable`, `ImagePlatform`, `SnapshotUsage`).
- **Dependencies:** containerd image/content APIs, BuildKit attestation annotation rules, snapshot usage.
- **Integration role:** Foundation for platform-aware list/inspect/history/export logic.
- **Risks:** Pseudo-image detection is heuristic; missing content frequently downgraded to warnings/skip behavior.
- **Study notes:** Distinguish “present children walk” vs “reachable walk” when reasoning about partial stores.

## `sources/virtualization-containers/moby/daemon/containerd/image_prune.go`
- **Purpose:** Implements image prune with filter support, lease cleanup, container-usage protection, and reclaim reporting.
- **Important symbols/config:** `ImagePrune`, `pruneUnused`, `filterImagesUsedByContainers`, `pruneAll`, `errPruneRunning`.
- **Dependencies:** image store, lease manager, container metadata, traversal via `walkPresentChildren`.
- **Integration role:** Backend for `docker image prune` and `-a` behavior.
- **Risks:** Protecting “last ref for used digest” is subtle; prune results depend on container `Config.Image` form (name vs digest).
- **Study notes:** This file encodes key UX guarantees around not deleting images containers still depend on.

## `sources/virtualization-containers/moby/daemon/containerd/image_pull.go`
- **Purpose:** Implements pull workflow (tag/all-tags), progress reporting, content leasing, unpack, dangling-retention, and referrer/signature artifact handling.
- **Important symbols/config:** `PullImage`, `pullTag`, `writeStatus`, `referrersForPull`, `referrersList`, media-type key-prefix setup, AI-media warning.
- **Dependencies:** containerd remote pull APIs, resolver/auth, snapshotter info handler, distribution tag listing, progress subsystem.
- **Integration role:** Primary remote image acquisition path feeding image store/events/identity warmup.
- **Risks:** Multi-platform pull is intentionally unsupported; referrer/provenance handling contains TODO/incomplete filtering; complex concurrency around progress and referrer state.
- **Study notes:** Pull path tightly couples UX progress with content graph handling; follow `WithImageHandler` chain composition carefully.

