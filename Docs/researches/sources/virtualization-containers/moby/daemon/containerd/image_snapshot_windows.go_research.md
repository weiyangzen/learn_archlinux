# Research: sources/virtualization-containers/moby/daemon/containerd/image_snapshot_windows.go

Source group: `group-032415-2b5f1ce901d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/containerd/image_push.go`
- Purpose: Implements containerd-backed image push flow, including tag/all-tags behavior, platform selection, progress, registry auth/resolver use, and post-push source-labeling.
- Important symbols/config: `PushImage`, `pushRef`, `getPushDescriptor`, `findMissingMountable`, `extractDistributionSources`, `canBeMounted`; single-platform push only (`len(options.Platforms) > 1` rejected); fallback from index push to manifest push on missing content.
- Dependencies: containerd content/images/remotes/docker APIs, Docker `reference`, Moby progress/metrics/events/errdefs, OCI descriptors/platforms.
- Integration role: Core outbound distribution path from daemon image store to registry; updates metrics/events and enriches local content labels for later cross-repo mounts.
- Risks: Partial local content leads to fallback/conflict paths; all-tags push fails fast on first failing tag; mountability depends on distribution-source labels and registry host matching without port; concurrency limiter currently `nil` (no configured cap).
- Study notes: `getPushDescriptor` behavior is central for multi-platform correctness; label append (`appendDistributionSourceLabel`) is best-effort and non-fatal.

### `sources/virtualization-containers/moby/daemon/containerd/image_push_test.go`
- Purpose: Validates `getPushDescriptor` platform-selection logic under many index/availability/request/daemon-platform combinations.
- Important symbols/config: `pushTestCase`, `TestImagePushIndex`, helper checks (`wholeIndexSelected`, `singleManifestSelected`, `candidateNotFound`, `multipleCandidates`), `deletePlatform`.
- Dependencies: `specialimage.MultiPlatform`, containerd namespaces/images, platform matcher funcs, gotest assertions.
- Integration role: Regression guard for push target selection policy, especially strict platform/variant handling and host-preference fallback.
- Risks: Tests focus on descriptor selection, not end-to-end push/registry behavior; one case comment signals open policy ambiguity (`v5` chosen on `v7` daemon).
- Study notes: Good map of expected semantics for missing-manifest vs conflict vs full-index selection.

### `sources/virtualization-containers/moby/daemon/containerd/image_save_test.go`
- Purpose: Tests export behavior for partial multi-platform images with/without native platform content present.
- Important symbols/config: `TestImageMultiplatformSaveShallowWithNative`, `...WithoutNative`; `specialimage.PartialMultiPlatform` with `Stored`/`Missing`; `defaultPlatformOverride`.
- Dependencies: `ExportImage` API, containerd namespace/content setup, gotest assertions.
- Integration role: Captures UX/compatibility expectations for save/export against shallow local content.
- Risks: One major scenario intentionally skipped due CLI issue (`docker/cli#5476`), so behavior remains partially unverified.
- Study notes: Confirms multi-platform export can succeed with some missing content in specific combinations, but native/platform-targeted exports are stricter.

### `sources/virtualization-containers/moby/daemon/containerd/image_snapshot.go`
- Purpose: RW layer lifecycle on top of snapshotter: create/mount/unmount/lookup/release; image unpack-to-snapshot resolution; snapshot usage accounting.
- Important symbols/config: `CreateLayer`, `CreateLayerFromImage`, `createLayer`, `getImageSnapshot`, `rwLayer`, `prepareInitLayer`, `calculateSnapshotParentUsage`, `calculateSnapshotTotalUsage`.
- Dependencies: containerd snapshots/leases/mount/images, Moby layer/container/image abstractions, OCI identity `ChainID`.
- Integration role: Bridge between image metadata/content and runtime writable layers used by containers.
- Risks: Uses `context.TODO()` heavily; non-expiring-ish lease pattern may leak resources (explicit TODO); mount label ignored; AI-model media-type explicitly blocked.
- Study notes: `getImageSnapshot` enforces unpack before deriving chain ID; `GetLayerByID` depends on both snapshot and lease presence.

### `sources/virtualization-containers/moby/daemon/containerd/image_snapshot_unix.go`
- Purpose: Unix-specific UID/GID remap/unremap and copy-unremap logic for snapshot rootfs, preserving xattrs/capabilities.
- Important symbols/config: `remapSnapshot`, `remapRootFS`, `copyAndUnremapRootFS`, `unremapRootFS`, `chownWithCaps`; capability revision conversion v3→v2 (`security.capability`).
- Dependencies: containerd temp mounts/snapshots, continuity `fs.CopyDir` and `sysx` xattr APIs, syscall stat metadata.
- Integration role: Enables userns remap semantics for snapshot-backed layers.
- Risks: Full filesystem walk/chown is expensive; type assertions on `info.Sys()` are strict; xattr failures abort operation.
- Study notes: Hardlink inode dedupe only in copy path (`inos` map), not plain remap/unremap walks.

### `sources/virtualization-containers/moby/daemon/containerd/image_snapshot_windows.go`
- Purpose: Windows stubs for remap/unremap/copy-unremap.
- Important symbols/config: `remapSuffix`, no-op implementations returning `nil`.
- Dependencies: minimal (mount/snapshots types only).
- Integration role: Keeps cross-platform build surface while deferring remap behavior on Windows.
- Risks: Silent no-op can hide parity gaps if callers assume remapping occurred.
- Study notes: Any userns-remap-like behavior is effectively unsupported here.

### `sources/virtualization-containers/moby/daemon/containerd/image_squash.go`
- Purpose: Placeholder for image squash feature in containerd image service.
- Important symbols/config: `SquashImage` always returns `errdefs.NotImplemented`.
- Dependencies: only Moby error defs.
- Integration role: Advertises API shape without implementation.
- Risks: Feature callers must handle NotImplemented path.
- Study notes: No partial implementation present.

### `sources/virtualization-containers/moby/daemon/containerd/image_tag.go`
- Purpose: Implements tagging and safe replacement semantics for image references.
- Important symbols/config: `TagImage`, `createOrReplaceImage`; behavior for existing tag, same-target no-op, old-target soft delete, dangling cleanup, event emission.
- Dependencies: containerd image store, Moby image/event/errdefs, local `softImageDelete`, `danglingImageName`.
- Integration role: Core reference mutation path (`docker tag`-like behavior) with preservation of unreferenced targets.
- Risks: Replace path depends on consistent `resolveAllReferences`; dangling cleanup failures are warning-only.
- Study notes: Uses `context.WithoutCancel` for critical replace/create phases to avoid mid-operation cancellation gaps.

### `sources/virtualization-containers/moby/daemon/containerd/image_test.go`
- Purpose: Tests image reference resolution behavior, ambiguity handling, digest/tag combinations, and inconsistency retry/fail logic.
- Important symbols/config: `TestLookup`, synthetic images (`ubuntu`, `abcdef`, `sha256:*`), `mutateOnGetImageStore`, helpers `nameDigest`, `nameTag`, `digestFor`.
- Dependencies: containerd metadata image store (`bbolt`), distribution `reference`, Moby images errors, gotest.
- Integration role: Validates correctness of lookup semantics expected by higher-level image commands.
- Risks: Concurrency/race conditions outside mocked mutation scenarios are not covered.
- Study notes: Distinguishes retriable transient inconsistency from hard inconsistency (`errInconsistentData` path).

### `sources/virtualization-containers/moby/daemon/containerd/imagespec.go`
- Purpose: Conversion layer between Docker image structs and Docker-OCI image-spec structs.
- Important symbols/config: `dockerOciImageToDockerImagePartial`, `dockerImageToDockerOCIImage`, config conversion helpers; preserves deprecated `ArgsEscaped` intentionally.
- Dependencies: `moby/docker-image-spec`, Moby `image` and `container/network` types, OCI spec.
- Integration role: Serialization/deserialization boundary for image metadata compatibility.
- Risks: Port parsing ignores invalid exposed-port entries; partial constructor intentionally omits some fields.
- Study notes: RootFS `DiffIDs` cloned to avoid aliasing mutations.

### `sources/virtualization-containers/moby/daemon/containerd/leases.go`
- Purpose: Utility for creating temporary GC-protection leases around operations.
- Important symbols/config: `withLease(ctx, cancellable)`, labels `moby/prune.images` and `containerd.io/gc.expire`, `leaseExpireDuration = 8h`.
- Dependencies: containerd leases service, logging.
- Integration role: Shared safety primitive to prevent content/snapshot GC mid-operation.
- Risks: If delete fails or cancellation with `cancellable=true`, resources linger until expiration/prune.
- Study notes: No-op if context already carries a lease.

### `sources/virtualization-containers/moby/daemon/containerd/platform_matchers.go`
- Purpose: Platform matching/ordering utilities, including host-preference when request is absent.
- Important symbols/config: `platformsWithPreferenceMatcher`, `matchAnyWithPreference`, `platformMatcherWithRequestedPlatform`, `matchRequestedOrDefault`, `hostPlatformMatcher`.
- Dependencies: containerd `platforms`, OCI platform struct.
- Integration role: Shared policy used by push/export-like platform selection flows.
- Risks: Non-strict matcher choice can broaden matches unexpectedly if caller uses `platforms.Only` instead of `OnlyStrict`.
- Study notes: Test hook `defaultPlatformOverride` centralizes deterministic platform behavior.

### `sources/virtualization-containers/moby/daemon/containerd/platform_matchers_test.go`
- Purpose: Verifies matching precedence and strict/non-strict behavior across Linux ARM variants and Windows OSVersion cases.
- Important symbols/config: `TestMatcherOnLinuxArm64v8`, `TestMatcherOnWindowsAmd64`, `testOnlyAndOnlyStrict`, `TestPlatformsWithPreferenceMatcher`.
- Dependencies: containerd `platforms`, gotest/skip.
- Integration role: Regression suite for platform ordering decisions used by higher-level selection logic.
- Risks: Windows test gated to Windows runtime due matcher behavior dependency.
- Study notes: Clearly demonstrates variant fallback differences between strict and non-strict matching.

### `sources/virtualization-containers/moby/daemon/containerd/progress.go`
- Purpose: Generic progress tracking/reporting for pull/push flows and unpack state.
- Important symbols/config: `jobs`, `showProgress` ticker loop, `pullProgress`, `pushProgress`, `combinedProgress`, `findMatchingSnapshot`, `showBlobProgress`.
- Dependencies: containerd content/remotes/docker/snapshots/snapshotters, Moby progress and stringid, OCI descriptors.
- Integration role: User-visible transfer/extract status backbone for image operations.
- Risks: Frequent polling (100ms) may add overhead; snapshot matching depends on `TargetImageLayersLabel` annotation presence.
- Study notes: Push path supports switching non-started layers from `Waiting` to `Unavailable` for fallback retry UX.

### `sources/virtualization-containers/moby/daemon/containerd/registry_errors.go`
- Purpose: Normalizes registry-remote errors into containerd errdefs with cleaner user messages.
- Important symbols/config: `translateRegistryError`; handles `docker.Errors`, `ErrUnexpectedStatus`, fallback legacy token error format (`details` field).
- Dependencies: containerd docker remotes/errors, HTTP status codes, JSON parsing.
- Integration role: Error mapping layer used by push/pull paths for stable daemon/API error semantics.
- Risks: Unknown/unparseable payloads collapse into generic unknown; multi-error aggregation via `errors.Join` may be harder to parse upstream.
- Study notes: Explicit mappings for unsupported/unauthenticated/denied/unavailable/rate-limit.

### `sources/virtualization-containers/moby/daemon/containerd/resolver.go`
- Purpose: Builds authenticated registry resolver and authorizer behavior for image distribution operations.
- Important symbols/config: `newResolverFromAuthConfig`, `hostsWrapper`, `authorizerFromAuthConfig`, `bearerAuthorizer`; custom `User-Agent`.
- Dependencies: containerd docker resolver/authorizer, Moby registry config conversion, `dockerversion/useragent`.
- Integration role: Connects daemon auth config to containerd remotes stack.
- Risks: Host mismatch only logs warning and returns empty creds; bearer authorizer intentionally disables retry (`ErrNotImplemented` in `AddResponses`).
- Study notes: Supports `RegistryToken` override, then identity token, then username/password.

### `sources/virtualization-containers/moby/daemon/containerd/service.go`
- Purpose: Defines `ImageService` core state and common service-level operations (construction, usage stats, driver info, cleanup, layer size queries).
- Important symbols/config: `ImageService` fields (stores, snapshotter map, registry/event services, identity cache), `NewService`, `ImageDiskUsage`, `layerDiskUsage`, `GetContainerLayerSize`.
- Dependencies: containerd client APIs, Moby container/events/snapshotter/identity cache, policy verifier, errdefs.
- Integration role: Central composition root for containerd-backed image subsystem.
- Risks: Some daemon interface methods still NotImplemented (`GetLayerMountID`); `UpdateConfig` warns max upload/download unimplemented.
- Study notes: `ImageDiskUsage` deduplicates descriptors by digest; snapshotter service lookup caches by name.

### `sources/virtualization-containers/moby/daemon/containerd/service_unix.go`
- Purpose: Unix-specific placeholder for layer folder resolution.
- Important symbols/config: `GetLayerFolders` returns NotImplemented.
- Dependencies: minimal Moby types/errors.
- Integration role: Maintains interface compatibility while feature remains incomplete on Unix path.
- Risks: Callers relying on this behavior need fallback.
- Study notes: No Unix implementation yet, unlike Windows.

### `sources/virtualization-containers/moby/daemon/containerd/service_windows.go`
- Purpose: Windows implementation of `GetLayerFolders` using snapshot mounts and parent layer extraction.
- Important symbols/config: type-check to `*rwLayer`, call `mounts[0].GetParentPaths()`, return parent paths plus source.
- Dependencies: containerd mount semantics used by hcsshim conventions.
- Integration role: Provides Windows layer chain path computation for container operations requiring filesystem layer list.
- Risks: Assumes at least one mount entry; errors if `RWLayer` type mismatches.
- Study notes: Mirrors hcsshim containerd shim logic.

### `sources/virtualization-containers/moby/daemon/containerd/soft_delete.go`
- Purpose: Deletes image references without dropping underlying content reachability by creating dangling refs when needed.
- Important symbols/config: `softImageDelete`, `ensureDanglingImage`, `danglingImageName`, `isDanglingImage`, prefix `moby-dangling@`.
- Dependencies: containerd image store, OCI name annotations, Moby errdefs.
- Integration role: Safety mechanism used during retag/replace paths to preserve content reference continuity.
- Risks: Context cancellation intentionally bypassed (`WithoutCancel`), so operations may outlive caller expectations; dangling label filtering must stay aligned with metadata conventions.
- Study notes: Strips name-related labels when creating dangling images.

### `sources/virtualization-containers/moby/daemon/containerd/store.go`
- Purpose: Wraps content store to fake local existence of missing blobs that are mountable from known distribution sources.
- Important symbols/config: `fakeStoreWithSources`, `wrapWithFakeMountableBlobs`, overridden `Info` behavior injecting `containerd.io/distribution.source.*` labels.
- Dependencies: containerd content store, digest/reference/containerd labels.
- Integration role: Enables cross-repo mount push optimization when blob bytes are not present locally.
- Risks: Only metadata existence is faked; actual reads still fail (`ReaderAt` passthrough), so callers must rely on mount semantics correctly.
- Study notes: Wrapper is narrowly scoped; all other store operations delegate to underlying store.

