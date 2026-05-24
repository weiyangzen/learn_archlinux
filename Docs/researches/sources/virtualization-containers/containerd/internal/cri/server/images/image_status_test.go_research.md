# Research: sources/virtualization-containers/containerd/internal/cri/server/images/image_status_test.go

Source group: `group-028469-612c1a71da64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/internal/cri/server/images/check.go`
- **Purpose:** Startup/maintenance sweep to validate existing containerd images are CRI-usable, then refresh CRI image-store metadata.
- **Important symbols/config:** `CRIImageService.CheckImages`, `c.config.Snapshotter`, `images.Check(...)`, `i.IsUnpacked(...)`, `c.UpdateImage(...)`.
- **Dependencies:** containerd image client (`ListImages`), content checks (`core/images`), platform default (`platforms.Default()`), logging.
- **Integration role:** Bridges raw containerd image state into CRI-managed references/cache without failing plugin init on per-image errors.
- **Risks:** Unbounded goroutine fan-out for large image sets; only default platform checked; unpack check tied to one snapshotter; logs-only failure handling can hide degraded readiness.
- **Study notes:** TODOs indicate planned migration away from `client.ListImages` toward direct image store ownership and stronger platform/snapshot validation ordering.

## `sources/virtualization-containers/containerd/internal/cri/server/images/image_fuzz_test.go`
- **Purpose:** Fuzz `ParseAuth` against arbitrary `runtime.AuthConfig` + host inputs.
- **Important symbols/config:** `FuzzParseAuth`, `fuzz.NewConsumer`, `GenerateStruct`, `ParseAuth`.
- **Dependencies:** `github.com/AdaLogics/go-fuzz-headers`, CRI runtime API types.
- **Integration role:** Hardens auth parsing path used by image pull credential resolution.
- **Risks:** No assertions beyond “must not crash/panic”; semantic correctness still relies on unit tests.
- **Study notes:** Good target because auth decoding handles mixed mutually-exclusive fields and base64 parsing.

## `sources/virtualization-containers/containerd/internal/cri/server/images/image_list.go`
- **Purpose:** Implements CRI `ListImages` RPC from in-memory CRI image store.
- **Important symbols/config:** `GRPCCRIImageService.ListImages`, `c.imageStore.List()`, `toCRIImage`.
- **Dependencies:** CRI runtime API request/response types.
- **Integration role:** Read-only API projection from CRI cache to kubelet.
- **Risks:** No filter support yet; TODO notes missing snapshot existence validation before reporting.
- **Study notes:** Operates on cached metadata, not live containerd state in this function.

## `sources/virtualization-containers/containerd/internal/cri/server/images/image_list_test.go`
- **Purpose:** Verifies `ListImages` conversion from internal store image records to CRI image objects.
- **Important symbols/config:** `imagestore.NewFakeStore`, expected `runtime.Image` fields (`RepoTags`, `RepoDigests`, UID/Username parsing).
- **Dependencies:** testify (`assert`, `require`), OCI image spec structs.
- **Integration role:** Guards formatting/parsing contract for kubelet-visible image listing.
- **Risks:** Equality-by-contains ignores ordering (intentional), but may miss duplicate-entry behaviors.
- **Study notes:** Confirms `User` parsing behavior via `toCRIImage` path (`root`, numeric uid:gid, name).

## `sources/virtualization-containers/containerd/internal/cri/server/images/image_pull.go`
- **Purpose:** Core pull pipeline for CRI image pulls, including auth resolution, snapshotter selection, pull execution, reference management, progress timeout, and metrics.
- **Important symbols/config:**  
  `PullImage` (gRPC + service), `UseLocalImagePull`, `ImagePullProgressTimeout`, `snapshotterFromPodSandboxConfig`, `createOrUpdateImageReference`, `getLabels`, `UpdateImage`, `registryHosts`, `registryEndpoints`, `ParseAuth`, `encryptedImagesPullOpts`, pull/transfer progress reporters.
- **Dependencies:** containerd client/images/transfer/registry/docker resolver, CRI config + labels + annotations, tracing, Prometheus metrics, TLS/HTTP stack.
- **Integration role:** Central integration point between kubelet CRI pull requests and containerd image/content/snapshot subsystems, then CRI cache/reference synchronization.
- **Risks:**  
  Create+update reference path is non-transactional (acknowledged race); transfer/local pull feature parity is incomplete; deprecated runtime-handler annotation fallback still active; progress timeout cancellation depends on byte/activity heuristics and may misclassify stalls.
- **Study notes:** File documents key design tension: containerd image metadata existence vs CRI “READY” semantics; many TODOs indicate ongoing consolidation toward direct image service + transfer-first model.

## `sources/virtualization-containers/containerd/internal/cri/server/images/image_pull_test.go`
- **Purpose:** Unit coverage for auth parsing, registry endpoint assembly/default scheme behavior, decryption option gating, runtime snapshotter selection, pinned-image labels, transfer-progress accounting/timeout behavior.
- **Important symbols/config:** `TestParseAuth`, `TestRegistryEndpoints`, `TestDefaultScheme`, `TestEncryptedImagePullOpts`, `TestSnapshotterFromPodSandboxConfig`, `TestImageGetLabels`, `TestTransferProgressReporter`.
- **Dependencies:** CRI config/annotations/labels, transfer progress structs, OCI descriptors, testify.
- **Integration role:** Validates many edge conditions in pull-path helper logic without full end-to-end pull.
- **Risks:** Concurrency/timing tests (`sleep`, short timeout) can be flaky; encrypted opts test comment indicates temporary coverage state during v2 migration.
- **Study notes:** Strongly maps expected mirror precedence and localhost scheme handling, useful for debugging registry-resolution issues.

## `sources/virtualization-containers/containerd/internal/cri/server/images/image_remove.go`
- **Purpose:** Implements CRI `RemoveImage`, deleting all known references for resolved image and updating CRI cache.
- **Important symbols/config:** `GRPCCRIImageService.RemoveImage`, `CRIImageService.RemoveImage`, `LocalResolve`, `images.SynchronousDelete()` on last ref.
- **Dependencies:** containerd `images.Store` delete API, errdefs, tracing.
- **Integration role:** Reconciles CRI remove semantics (“remove whole image by id/spec/reference”) with containerd reference-based deletes.
- **Risks:** Reference set may be stale/racy with external writers; best-effort sync delete only on final ref; partial delete can leave mixed state if later update fails.
- **Study notes:** NotFound is intentionally non-fatal at RPC layer, matching CRI idempotency expectations.

## `sources/virtualization-containers/containerd/internal/cri/server/images/image_status.go`
- **Purpose:** Implements CRI `ImageStatus` and conversion helpers from internal image metadata to CRI runtime format.
- **Important symbols/config:** `ImageStatus`, `toCRIImage`, `getUserFromImage`, `toCRIImageInfo`, `verboseImageInfo`.
- **Dependencies:** internal image store type, util reference parser, JSON marshal, CRI runtime types.
- **Integration role:** Status endpoint over CRI cache with optional verbose payload containing chain ID + OCI image spec.
- **Risks:** TODO acknowledges missing snapshot existence verification; verbose `info["info"]` is stringified JSON blob (schema not strongly typed by CRI).
- **Study notes:** `getUserFromImage` uses first `user:group` token and numeric parse fallback; this behavior propagates to both list/status.

## `sources/virtualization-containers/containerd/internal/cri/server/images/image_status_test.go`
- **Purpose:** Verifies `ImageStatus` not-found behavior, successful conversion, and user parsing helper logic.
- **Important symbols/config:** `TestImageStatus`, `TestGetUserFromImage`.
- **Dependencies:** fake image store, testify, OCI image spec.
- **Integration role:** Protects kubelet-facing status contract and user-field translation.
- **Risks:** No test for verbose `Info` map JSON payload/error path.
- **Study notes:** Confirms non-existent image returns empty response without error (important CRI API behavior).

## `sources/virtualization-containers/containerd/internal/cri/server/images/imagefs_info.go`
- **Purpose:** Implements CRI `ImageFsInfo` by aggregating cached snapshot usage per snapshotter.
- **Important symbols/config:** `ImageFsInfo`, `c.snapshotStore.List()`, `c.config.Snapshotter`, `c.imageFSPaths`.
- **Dependencies:** internal snapshot store, CRI filesystem usage types.
- **Integration role:** Feeds kubelet image filesystem accounting using snapshot cache data.
- **Risks:** Content-store usage not included (explicit TODO); kubelet currently consumes first entry so ordering is compatibility-sensitive; missing mount path mapping could surface empty IDs.
- **Study notes:** Aggregation uses oldest timestamp per snapshotter and sums bytes/inodes.

## `sources/virtualization-containers/containerd/internal/cri/server/images/imagefs_info_test.go`
- **Purpose:** Validates snapshot aggregation behavior and multi-entry response ordering assumptions.
- **Important symbols/config:** `TestImageFsInfo`, snapshot kinds/sizes/timestamps, expected second entry for `overlayfs`.
- **Dependencies:** snapshot core/store types, testify.
- **Integration role:** Guards accounting math and timestamp selection (oldest timestamp retained).
- **Risks:** Test relies on default snapshotter/test setup details from helper; limited multi-snapshotter coverage.
- **Study notes:** Demonstrates that active/view snapshots can contribute zero/non-zero independently.

## `sources/virtualization-containers/containerd/internal/cri/server/images/metrics.go`
- **Purpose:** Declares and registers CRI image pull metrics.
- **Important symbols/config:** `imagePulls` labeled counter (`status`), `inProgressImagePulls` gauge, `imagePullThroughput` histogram; namespace `containerd`, subsystem `cri_sandboxed`.
- **Dependencies:** `docker/go-metrics`, Prometheus client.
- **Integration role:** Observability backbone consumed by pull path (`image_pull.go`).
- **Risks:** Throughput uses default histogram buckets, may be coarse for environment-specific tuning.
- **Study notes:** Metrics initialized in `init()`, so package import side effects register metrics globally.

## `sources/virtualization-containers/containerd/internal/cri/server/images/service.go`
- **Purpose:** Defines CRI image service types, construction, runtime snapshotter mapping, local resolve, and accessors.
- **Important symbols/config:** `CRIImageService` struct fields (config, stores, transferrer, locks, limiter), `NewService`, `UpdateRuntimeSnapshotter`, `LocalResolve`, `RuntimeSnapshotter`, `GRPCService`.
- **Dependencies:** containerd content/images/snapshots/transfer APIs, CRI config/store packages, keyed mutex, semaphore, docker reference parser, digest parser.
- **Integration role:** Composition root wiring all image sub-features and periodic snapshot syncer startup.
- **Risks:** Startup launches background syncer without stop hook; resolver fallback behavior can hide parse/resolve errors by returning empty ID path then trying raw ID.
- **Study notes:** Constructor enables bounded concurrent download control via semaphore when configured.

## `sources/virtualization-containers/containerd/internal/cri/server/images/service_test.go`
- **Purpose:** Test helper setup and unit tests for local reference resolution and runtime snapshotter override logic.
- **Important symbols/config:** `newTestCRIService`, `testImageConfig`, `TestLocalResolve`, `TestRuntimeSnapshotter`.
- **Dependencies:** fake image/snapshot stores, CRI default config, testify.
- **Integration role:** Baseline test scaffolding reused by other image package tests.
- **Risks:** Narrow scope; does not exercise `NewService` background sync behavior.
- **Study notes:** `TestLocalResolve` intentionally covers many normalized Docker reference variants.

## `sources/virtualization-containers/containerd/internal/cri/server/images/snapshots.go`
- **Purpose:** Periodically syncs snapshot metadata/usage from snapshotters into in-memory snapshot store for fast stats consumers.
- **Important symbols/config:** `snapshotsSyncer`, `start`, `sync`, `calculateEMA`; adaptive sleep with EMA and `minSleep = syncPeriod/2`.
- **Dependencies:** snapshotter `Walk`/`Usage`, internal snapshot store, namespaced context utility, errdefs/logging.
- **Integration role:** Data producer for `ImageFsInfo` and potentially other stats paths, decoupling expensive runtime queries from request handling.
- **Risks:** Background loop has no cancellation; `Usage` per snapshot may be expensive at scale; staleness/deletion depends on timestamp comparison in each sync cycle.
- **Study notes:** Active snapshots always refresh usage; non-active unchanged-kind snapshots only refresh timestamp to reduce overhead.

