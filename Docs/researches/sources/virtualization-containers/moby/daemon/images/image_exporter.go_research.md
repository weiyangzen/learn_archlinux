# Research: sources/virtualization-containers/moby/daemon/images/image_exporter.go

Source group: `group-032431-aa9632589533`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/images/cache.go`
- **Purpose:** Adapts `ImageService` to the builder cache interface and constructs a stateful image cache via `cache.New`.
- **Important symbols/config:** `cacheAdaptor` (`Get`, `GetByRef`, `SetParent`, `GetParent`, `IsBuiltLocally`, `Children`, `Create`), `MakeImageCache`.
- **Dependencies:** Internal image/layer stores, `daemon/internal/image/cache`, builder API, `imagebackend.GetImageOpts`.
- **Integration role:** Bridge between build cache resolution and daemon image metadata/parent graph.
- **Risks/study notes:** `Children("")` special-cases “FROM scratch” and filters to locally built roots; failures in `IsBuiltLocally` are logged and skipped, which may hide cache candidates.

### `sources/virtualization-containers/moby/daemon/images/image.go`
- **Purpose:** Core image lookup and platform matching logic, including fallback behavior for variant-less platform configs.
- **Important symbols/config:** `ErrImageDoesNotExist`, `GetImage`, `manifestMatchesPlatform`, `OnlyPlatformWithFallback`, `onlyFallbackMatcher`.
- **Dependencies:** Reference parsing (`distribution/reference`), containerd content/leases, OCI descriptors/platforms, daemon `errdefs`.
- **Integration role:** Central resolver used by pull/push/build/list/inspect/delete paths; enforces platform constraints.
- **Risks/study notes:** `GetImage` may return both image and `NotFound` error for platform mismatch (intentional special case). `manifestMatchesPlatform` caps reads to ~1MB and tolerates malformed/missing lease resources by logging and continuing.

### `sources/virtualization-containers/moby/daemon/images/image_builder.go`
- **Purpose:** Builder-facing layer/image operations: RW/RO layer lifecycle, pull-on-demand for build, and image creation from config.
- **Important symbols/config:** `roLayer`, `rwLayer`, `GetImageAndReleasableLayer`, `pullForBuilder`, `CreateImage`.
- **Dependencies:** Layer store APIs, build/image backend option types, progress formatter, platform checks.
- **Integration role:** Provides classic builder with filesystem layer primitives and image resolution/pull semantics.
- **Risks/study notes:** Explicit release discipline is critical (`MUST call Release`). Platform mismatch path can downgrade to warning for known bad image metadata.

### `sources/virtualization-containers/moby/daemon/images/image_changes.go`
- **Purpose:** Returns filesystem changes for a container RW layer.
- **Important symbols/config:** `Changes`.
- **Dependencies:** Container locking, RW layer type assertion to internal `layer.RWLayer`.
- **Integration role:** Backend for diff/change inspection features.
- **Risks/study notes:** Hard failure if `container.RWLayer` is nil or unexpected type; relies on container lock correctness.

### `sources/virtualization-containers/moby/daemon/images/image_commit.go`
- **Purpose:** Commits container writable layer into a new image; includes builder shim (`CommitBuildStep`).
- **Important symbols/config:** `CommitImage`, `exportContainerRw`, `CommitBuildStep`, `image.ChildConfig`.
- **Dependencies:** Layer register/tar stream, image store parent linkage, event logging, container store lookup.
- **Integration role:** Used by commit flows and legacy builder step commits.
- **Risks/study notes:** Mount/unmount/release cleanup is subtle; deferred wrapper prevents RW layer leaks. Windows-specific mount behavior noted as temporary workaround.

### `sources/virtualization-containers/moby/daemon/images/image_delete.go`
- **Purpose:** Implements image/tag deletion with hard/soft conflict policy, forced delete behavior, and optional parent pruning.
- **Important symbols/config:** `ImageDelete`, `imageDeleteHelper`, `checkImageDeleteConflict`, `conflictType`, `isSingleReference`, `isImageIDPrefix`.
- **Dependencies:** Reference store, container store usage checks, image parent/child graph, metrics/events.
- **Integration role:** Main deletion engine for CLI/API remove and prune internals.
- **Risks/study notes:** Complex branching between repo-ref vs ID deletion; quiet prune mode suppresses some conflicts; canonical digest cleanup logic can affect multiple refs in same repo.

### `sources/virtualization-containers/moby/daemon/images/image_events.go`
- **Purpose:** Emits image events with safe attribute copying.
- **Important symbols/config:** `LogImageEvent`, `copyAttributes`.
- **Dependencies:** Event service, `GetImage` for labels, `context.WithoutCancel`.
- **Integration role:** Shared event hook for pull/push/tag/delete/import/commit operations.
- **Risks/study notes:** Uses best-effort label fetch; delete events may lack labels if image already removed.

### `sources/virtualization-containers/moby/daemon/images/image_exporter.go`
- **Purpose:** Tar export/import wrapper with platform argument handling.
- **Important symbols/config:** `ExportImage`, `LoadImage`, single-platform guard.
- **Dependencies:** `internal/image/tarexport`, `errdefs.InvalidParameter`.
- **Integration role:** API backend for `docker save`/`docker load` style flows.
- **Risks/study notes:** Multi-platform explicitly unsupported for this store; points users to containerd-snapshotter path.

### `sources/virtualization-containers/moby/daemon/images/image_history.go`
- **Purpose:** Builds image history response by walking image history entries and lineage.
- **Important symbols/config:** `ImageHistory`.
- **Dependencies:** Layer store for per-layer sizes, reference store for tags, parent image traversal.
- **Integration role:** Backend for history inspection.
- **Risks/study notes:** Errors if non-empty history entries exceed available diff IDs (“too many non-empty layers”); parent traversal stops on first lookup error.

### `sources/virtualization-containers/moby/daemon/images/image_import.go`
- **Purpose:** Imports an image from tar stream + Dockerfile-like `changes`, then optionally tags it.
- **Important symbols/config:** `ImportImage`, default platform via `platforms.DefaultSpec`, `dockerfile.BuildFromConfig`.
- **Dependencies:** Compression decompression, layer registration, image JSON construction, tagging/events.
- **Integration role:** Backend for import API, synthesizing config/history around one imported layer.
- **Risks/study notes:** Platform OS validated; malformed `changes` becomes invalid parameter; imported image history is minimal/synthetic.

### `sources/virtualization-containers/moby/daemon/images/image_inspect.go`
- **Purpose:** Produces inspect response with repo refs, metadata, layer data, and legacy fields.
- **Important symbols/config:** `ImageInspect`, `getLayerSizeAndMetadata`, `containerConfigToDockerOCIImageConfig`.
- **Dependencies:** `GetImage`, reference store, layer store metadata/size, last-updated timestamp.
- **Integration role:** API inspect endpoint backend.
- **Risks/study notes:** Includes deprecated fields intentionally for compatibility; layer metadata retrieval can fail even when image exists.

### `sources/virtualization-containers/moby/daemon/images/image_list.go`
- **Purpose:** Lists images with rich filtering (`dangling`, `label`, `before/since/until`, `reference`) and optional shared-size calculation.
- **Important symbols/config:** `Images`, `acceptedImageFilterTags`, `newImageSummary`, `byCreated`.
- **Dependencies:** Filters/timestamp parsing, reference/path matching, layer store sizing, container store counts.
- **Integration role:** Core image listing backend for CLI/API.
- **Risks/study notes:** Races tolerated where layer disappears between map/get; reference filter matching checks familiar and canonical forms; shared-size path can report corruption if referenced layer missing.

### `sources/virtualization-containers/moby/daemon/images/image_prune.go`
- **Purpose:** Removes unused images based on prune filters and reports reclaimed space.
- **Important symbols/config:** `ImagePrune`, `imagesAcceptedFilters`, `errPruneRunning`, `matchLabels`, `getUntilFromPruneFilters`.
- **Dependencies:** Atomic guard, image/reference/layer stores, delete flow, timestamp parsing, events.
- **Integration role:** Backend for image prune command/API.
- **Risks/study notes:** Single prune at a time enforced. Conflicts/cancellation are swallowed for individual images; reclaimed space computed from pre-snapshot `allLayers`, so concurrent changes may skew accounting.

### `sources/virtualization-containers/moby/daemon/images/image_pull.go`
- **Purpose:** Pulls image content with progress streaming, temporary lease lifecycle, and optional platform validation warning.
- **Important symbols/config:** `PullImage`, `pullImageWithReference`, `tempLease`.
- **Dependencies:** Distribution pull stack, containerd namespaces/leases, progress utilities, registry auth/metaheaders.
- **Integration role:** Main image pull path, wiring content/image store wrappers for lease/resource retention.
- **Risks/study notes:** Background progress goroutine cancellation/write completion ordering is important. Post-pull platform mismatch may produce warning (not hard error) for single-arch metadata issues.

### `sources/virtualization-containers/moby/daemon/images/image_push.go`
- **Purpose:** Pushes images with progress reporting and optional platform pre-check.
- **Important symbols/config:** `PushImage`.
- **Dependencies:** Distribution push stack, upload manager, schema2 config media type, registry/auth/metaheaders.
- **Integration role:** Main image push path.
- **Risks/study notes:** Multi-platform push not supported here; platform check can fail early via `GetImage` mismatch logic.

### `sources/virtualization-containers/moby/daemon/images/image_squash.go`
- **Purpose:** Creates a new squashed image by diffing from target image to optional parent.
- **Important symbols/config:** `SquashImage`.
- **Dependencies:** Layer tar stream/register, image history/rootfs mutation and reserialization.
- **Integration role:** Legacy/advanced image transformation utility.
- **Risks/study notes:** History rewriting marks intermediate entries as `EmptyLayer`; careful with parent semantics and layer release calls.

### `sources/virtualization-containers/moby/daemon/images/image_tag.go`
- **Purpose:** Adds tag reference to an image and updates timestamp/event.
- **Important symbols/config:** `TagImage`.
- **Dependencies:** Reference store `AddTag`, image store `SetLastUpdated`, event logging.
- **Integration role:** Shared tagging primitive used by import and tag APIs.
- **Risks/study notes:** Atomicity is partial across reference add and timestamp update (if second step fails, tag exists but timestamp/event may be missing).

### `sources/virtualization-containers/moby/daemon/images/image_unix.go`
- **Purpose:** Unix-specific container layer sizing implementation.
- **Important symbols/config:** `GetContainerLayerSize`; `GetLayerFolders` intentionally unimplemented on Unix build.
- **Dependencies:** RW layer retrieval, size APIs, logging.
- **Integration role:** Backend for container size reporting on Linux/FreeBSD.
- **Risks/study notes:** Function logs and returns nil error on retrieval failure (legacy behavior), which can mask issues; `sizeRw=-1` sentinel indicates size failure.

### `sources/virtualization-containers/moby/daemon/images/image_windows.go`
- **Purpose:** Windows-specific layer-folder enumeration and placeholder size implementation.
- **Important symbols/config:** `GetLayerFolders`, `GetContainerLayerSize` (TODO).
- **Dependencies:** OS check, layer path lookup, RW layer metadata.
- **Integration role:** Supports Windows layer path extraction for container/image layering workflows.
- **Risks/study notes:** `GetLayerFolders` mutates `img.RootFS.DiffIDs` while iterating (commented FIXME), which is side-effect-prone if caller reuses `img`.

### `sources/virtualization-containers/moby/daemon/images/images_test.go`
- **Purpose:** Unit test for platform matcher fallback logic.
- **Important symbols/config:** `TestOnlyPlatformWithFallback`.
- **Dependencies:** OCI platform struct, `gotest.tools/assert`.
- **Integration role:** Guards behavior where missing variant should still match normalized requested platform.
- **Risks/study notes:** Narrow coverage focused on ARM variant/no-variant and one negative architecture case.

### `sources/virtualization-containers/moby/daemon/images/imagespec.go`
- **Purpose:** Converts daemon `container.Config` to Docker/OCI image config shape.
- **Important symbols/config:** `containerConfigToDockerOCIImageConfig`.
- **Dependencies:** Docker image spec extension fields, OCI image config types.
- **Integration role:** Used by inspect responses and config serialization paths.
- **Risks/study notes:** Keeps deprecated `ArgsEscaped` intentionally for compatibility.

### `sources/virtualization-containers/moby/daemon/images/service.go`
- **Purpose:** Defines `ImageService`, constructor wiring, and shared storage/layer utility methods.
- **Important symbols/config:** `ImageServiceConfig`, `NewImageService`, `ImageService` fields, `DistributionServices`, `UpdateConfig`, `ImageDiskUsage`, `getLayerRefs`.
- **Dependencies:** Container/layer/image/reference/distribution stores and managers, events, leases/content namespace.
- **Integration role:** Core composition root for all image operations in daemon.
- **Risks/study notes:** `ReleaseLayer` tolerates some driver/os errors; disk-usage logic excludes unreferenced intermediates similarly to prune/list heuristics.

### `sources/virtualization-containers/moby/daemon/images/store.go`
- **Purpose:** Lease-aware wrappers for image/content stores during delete and pull workflows.
- **Important symbols/config:** `imageKey`, `imageStoreWithLease.Delete`, `imageStoreForPull` (`Put/Get/updateLease`), `contentStoreForPull` and `contentWriter`.
- **Dependencies:** Containerd leases/content/namespaces, distribution store interfaces, digest tracking with mutex.
- **Integration role:** Ensures pulled content blobs are attached to per-image leases and image deletion removes lease.
- **Risks/study notes:** `updateLease` adds all currently tracked digests to lease each call (simple but potentially repetitive). Namespace is embedded on wrapper due to interface constraints.

### `sources/virtualization-containers/moby/daemon/images/store_test.go`
- **Purpose:** Validates lease deletion on image delete and digest tracking behavior in pull content wrapper.
- **Important symbols/config:** `setupTestStores`, `TestImageDelete`, `TestContentStoreForPull`.
- **Dependencies:** Temporary FS-backed image/content stores, containerd metadata DB and lease manager.
- **Integration role:** Regression coverage for lease lifecycle and “already exists” content writer path.
- **Risks/study notes:** Tests demonstrate expected idempotent delete behavior without lease and confirm digest recording when writer creation hits `AlreadyExists`.

