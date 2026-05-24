# Research: sources/virtualization-containers/moby/daemon/internal/distribution/registry_unit_test.go

Source group: `group-032448-de7557b87eb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/virtualization-containers/moby/daemon/internal/distribution/config.go

- **Purpose**: Defines pull/push/runtime wiring types (`Config`, `ImagePullConfig`, `ImagePushConfig`) plus adapters from daemon stores (`image.Store`, `layer.Store`) into distribution-facing interfaces.
- **Important symbols/config**:
  - `Config` bundles auth, progress, registry resolver, event logger, metadata/image/reference stores.
  - `ImagePullConfig.Schema2Types` controls accepted schema2 config media types.
  - `ImagePullConfig.Platform` carries requested OCI platform.
  - `NewImageConfigStoreFromStore`, `rootFSFromConfig`, `platformFromConfig`.
  - `NewLayerProvidersFromStore` and `storeLayer`/`describableStoreLayer` bridge layer store to push descriptors.
- **Dependencies**: `docker/distribution`, OCI spec/digest, daemon `image`, `layer`, `xfer`, `refstore`, registry endpoint resolver.
- **Integration role**: Core dependency injection point used by `pull.go`, `pull_v2.go`, `push.go`, `push_v2.go`; normalizes daemon internals to registry operations.
- **Risks**:
  - `platformFromConfig` defaults empty OS to host `runtime.GOOS`; can mask malformed config metadata.
  - `storeLayer.MediaType()` always returns uncompressed layer media type; correctness depends on downstream compression logic.
  - `Release()` discipline is critical to avoid layer ref leaks.
- **Study notes**: Track how `ImageConfigStore.Put/Get` ID↔digest conversions align with `image.ID` and digest semantics.

## sources/virtualization-containers/moby/daemon/internal/distribution/errors.go

- **Purpose**: Central error taxonomy and conversion logic for pull/push fallback, retry, and user-facing error classes.
- **Important symbols/config**:
  - `fallbackError{transportOK}` drives endpoint fallback and TLS/plaintext suppression behavior.
  - `translatePullError` maps registry errors to daemon-style errors (`notFoundError`, `errdefs.Unknown`).
  - `continueOnError` decides endpoint failover eligibility.
  - `retryOnError` wraps non-retriable cases in `xfer.DoNotRetry`.
  - Typed API errors: `unsupportedMediaTypeError`, `AIModelNotSupportedError`, `invalidManifestClassError`, `DeprecatedSchema1ImageError`, etc.
- **Dependencies**: distribution errcode/v2 client/auth errors, daemon `xfer`, `errdefs`, syscall string matching.
- **Integration role**: Shared policy used by pull/push execution paths (`pull.go`, `pull_v2.go`, `push_v2.go`) to shape retry/fallback behavior and final API errors.
- **Risks**:
  - String matching against `syscall.ESRCH/ENOSPC` is fragile and locale/text dependent.
  - Mixed wrapped/unwrapped errors with TODO comments indicates legacy complexity in context/error handling.
- **Study notes**: Verify behavior when new registry error codes are introduced; this switch-heavy logic is a maintenance hotspot.

## sources/virtualization-containers/moby/daemon/internal/distribution/errors_test.go

- **Purpose**: Validates `continueOnError` policy matrix for mirror/non-mirror and cancellation/ESRCH stop conditions.
- **Important symbols/config**:
  - `alwaysContinue`, `continueFromMirrorEndpoint`, `neverContinue`.
  - Tests: `TestContinueOnError_NonMirrorEndpoint`, `_MirrorEndpoint`, `_NeverContinue`.
- **Dependencies**: `errcode`, registry client unexpected response error type.
- **Integration role**: Locks endpoint fallback behavior relied on by `pullEndpoints`/`push` flows.
- **Risks**: Coverage is focused on `continueOnError`; does not directly test `retryOnError` or `translatePullError`.
- **Study notes**: Add regression tests if new typed errors are added to switch cases.

## sources/virtualization-containers/moby/daemon/internal/distribution/manifest.go

- **Purpose**: Manifest cache/store layer combining local containerd content store with remote manifest service; includes media type detection fallback.
- **Important symbols/config**:
  - `manifestStore{local,remote}` with `Get`, `Put`, `getLocal`, `getMediaType`.
  - Distribution source labeling: `labelDistributionSource`, `makeDistributionSourceLabel`, `appendDistributionSourceLabel`, `hasDistributionSource`.
  - Media detection: `detectManifestMediaType`, `detectManifestBlobMediaType`.
  - Schema1 constants and explicit deprecation rejection.
- **Dependencies**: containerd content/remotes/errdefs, docker distribution manifest types, OCI spec.
- **Integration role**: Used by `puller` to avoid redundant remote fetches, enforce digest+source safety for canonical pulls, and persist manifests.
- **Risks**:
  - Canonical digest pulls depend on source label correctness; wrong labeling can trigger unnecessary remote checks.
  - `detectManifestBlobMediaType` heuristic fallback may misclassify unusual custom manifests.
  - Failure to update labels is warn-only; cache provenance can drift.
- **Study notes**: Understand `content.WithRef(remotes.MakeRefKey)` ingest lifecycle and abort semantics for reliability.

## sources/virtualization-containers/moby/daemon/internal/distribution/manifest_test.go

- **Purpose**: End-to-end-ish tests for `manifestStore` behavior (cache hit/miss, unknown media type handling, ingest aborts) and media-type detection.
- **Important symbols/config**:
  - `mockManifestGetter`, `testingContentStoreWrapper`, `testingContentWriterWrapper`.
  - `TestManifestStore` subtests cover local/remote fallback and persistence failures.
  - `TestDetectManifestBlobMediaType` and invalid cases matrix.
- **Dependencies**: containerd local labeled store, `labelstore.InMemory`, distribution manifest helpers.
- **Integration role**: Protects pull path manifest-cache correctness and detection edge cases.
- **Risks**: Tests rely on simplified OCI manifest payloads; uncommon real-world manifest payload shapes may still need additional cases.
- **Study notes**: Good reference for expected ingest cleanup (`Status` should return not found after operations).

## sources/virtualization-containers/moby/daemon/internal/distribution/pull.go

- **Purpose**: Top-level pull/tags orchestration and endpoint iteration/fallback logic.
- **Important symbols/config**:
  - `Pull`, `Tags`, `pullEndpoints`, `validateRepoName`, `addDigestReference`.
  - `noBaseImageSpecifier = "scratch"` reserved-name guard.
  - TLS confirmation map (`confirmedTLSRegistries`) suppresses insecure retries after successful HTTPS transport.
- **Dependencies**: registry endpoint resolver, puller constructor, reference store, event logger.
- **Integration role**: Entry point from daemon API for pull/tag listing; delegates actual content handling to `pull_v2.go`.
- **Risks**:
  - Fallback logic depends on type assertions and wrapped errors; wrong wrapping can alter endpoint traversal.
  - Reserved-name policy is narrow (`scratch` only).
- **Study notes**: Compare pull endpoint loop with push loop for consistency and divergence.

## sources/virtualization-containers/moby/daemon/internal/distribution/pull_v2.go

- **Purpose**: Main v2 pull implementation: manifest resolution, platform selection, layer/config download, verification, image registration, tag/digest store updates.
- **Important symbols/config**:
  - `puller` struct and `newPuller`, `pullRepository`, `pullTag`.
  - `layerDescriptor` implements download/resume/checksum logic using temp files.
  - `pullSchema2Layers`, `pullSchema2`, `pullOCI`, `pullManifestList`.
  - `validateMediaType`, `checkSupportedMediaType`, `retry`, `schema2ManifestDigest`.
  - `noMatchesErr`, `maximumSpec`, `toOCIPlatform`.
- **Dependencies**: distribution repository/manifests/blobs, daemon `xfer`, `metadata`, `image`, `layer`, `refstore`, progress, platform libs.
- **Integration role**: Core of `docker pull` data plane for schema2/OCI/index pulls.
- **Risks**:
  - Concurrency between config and layer downloads requires careful cancellation/error channel handling.
  - Resume logic can retain temp state; truncation/reset paths must stay correct to avoid checksum false failures.
  - RootFS DiffID equality checks are security-critical (manifest/config mismatch defense).
  - Media type acceptance is policy-driven; overly broad prefixes may admit unexpected artifacts.
- **Study notes**: Follow error propagation from goroutines (`configErrChan`, `layerErrChan`) to ensure no goroutine/resource leaks.

## sources/virtualization-containers/moby/daemon/internal/distribution/pull_v2_test.go

- **Purpose**: Tests retry and error handling for config blob fetch and `noMatchesErr` formatting.
- **Important symbols/config**:
  - `TestPullSchema2Config` table tests HTTP 500 retry, panic/EOF retry, unauthorized no-retry, attempt counts.
  - `testNewPuller` helper builds puller against httptest registry.
- **Dependencies**: httptest server, `image.NewFromJSON` validation, atomic call counting.
- **Integration role**: Verifies retry policy (`retryOnError` + `retry`) at a critical pull step.
- **Risks**: Focused on blob config fetch; does not cover layer temp-file resume paths.
- **Study notes**: Useful for understanding which HTTP/auth failures are retried vs terminal.

## sources/virtualization-containers/moby/daemon/internal/distribution/pull_v2_unix.go

- **Purpose**: Unix-specific implementations for layer opening and manifest-list platform filtering.
- **Important symbols/config**:
  - `layerDescriptor.open` uses registry blob open directly.
  - `filterManifests` normalizes requested platform, matches via `platforms.Only`, sorts by compatibility.
  - `withDefault` fills OS/arch defaults from `maximumSpec`.
  - `checkImageCompatibility` no-op on non-Windows.
- **Dependencies**: containerd `platforms`, distribution manifest list types.
- **Integration role**: Supplies platform match behavior used by `pullManifestList` on non-Windows builds.
- **Risks**: Nil platform descriptors are treated as matches; may pull less-specific entries first if ordering changes.
- **Study notes**: Compare with Windows variant; behavior intentionally diverges.

## sources/virtualization-containers/moby/daemon/internal/distribution/pull_v2_windows.go

- **Purpose**: Windows-specific layer fetching (including foreign layer URLs) and manifest selection/compatibility rules.
- **Important symbols/config**:
  - `layerDescriptor.Descriptor` exposes foreign layer descriptor when needed.
  - `layerDescriptor.open` falls back to `src.URLs` with HTTP read seeker if registry blob unavailable.
  - `filterManifests` enforces GOARCH and Windows compatibility, sorts with `manifestsByVersion`.
  - `checkImageCompatibility` blocks images requiring newer Windows build.
- **Dependencies**: `hcsshim/osversion`, schema2 foreign layer media type, transport HTTP read seeker.
- **Integration role**: Enables Windows base image pulls and foreign-layer handling.
- **Risks**:
  - Version matching is prefix-based and acknowledges TODOs for richer comparison.
  - Foreign URL fallback depends on HTTP availability/trust model outside registry.
- **Study notes**: Critical for Windows pull troubleshooting; inspect `versionMatch` and build-number logic first.

## sources/virtualization-containers/moby/daemon/internal/distribution/push.go

- **Purpose**: Top-level push orchestration across endpoints plus shared stream compression utility.
- **Important symbols/config**:
  - `Push` endpoint iteration with fallback and TLS-confirmed host tracking.
  - `compress` uses `io.Pipe` + `gzip` + buffered writer (`compressionBufSize=32768`) in goroutine.
- **Dependencies**: progress writer, pusher constructor, registry resolver.
- **Integration role**: Entry point for push API; delegates content upload logic to `push_v2.go`.
- **Risks**:
  - `compress` caller must wait on completion channel to avoid goroutine/resource races.
  - Endpoint fallback policy symmetry with pull should be preserved.
- **Study notes**: Compression design is tuned to reduce PATCH chunking overhead in blob upload paths.

## sources/virtualization-containers/moby/daemon/internal/distribution/push_v2.go

- **Purpose**: Main v2 push pipeline: layer existence/mount/upload strategy, manifest creation, and metadata/reference updates.
- **Important symbols/config**:
  - `pusher.push`, `pushRepository`, `pushTag`.
  - `pushState.remoteLayers` cache and `hasAuthInfo` behavior.
  - `pushDescriptor.Upload`, `layerAlreadyExists`, `uploadUsingSession`.
  - Mount/existence heuristics: `getMaxMountAndExistenceCheckAttempts`, `getRepositoryMountCandidates`, `sortV2MetadataByLikenessAndAge`.
  - Utility scoring: path-component similarity and HMAC trust checks.
- **Dependencies**: distribution blobs/manifests, metadata service (HMAC-tagged mappings), upload manager, layer store.
- **Integration role**: Core of `docker push` data plane with optimization for cross-repo mounts and reduced redundant uploads.
- **Risks**:
  - Heuristic tuning (size thresholds, max checks) impacts latency vs bandwidth tradeoff.
  - Metadata invalidation/removal logic is subtle; wrong removals can hurt reuse efficiency.
  - Concurrency safety depends on `pushState` lock coverage for shared remote layer cache.
- **Study notes**: Read alongside tests to understand expected stat/mount ordering and metadata mutation rules.

## sources/virtualization-containers/moby/daemon/internal/distribution/push_v2_test.go

- **Purpose**: Extensive behavioral tests for mount candidate ordering, existence checks, auth-info flags, and unauthorized mount edge cases.
- **Important symbols/config**:
  - `TestGetRepositoryMountCandidates` and `TestLayerAlreadyExists` large scenario matrices.
  - `TestWhenEmptyAuthConfig`, `TestPushRegistryWhenAuthInfoEmpty`.
  - Rich mocks for repo/blob store/metadata service and progress sink.
- **Dependencies**: metadata HMAC helpers, distribution descriptor types, ref parsing.
- **Integration role**: Regression guard for optimization logic in push fast paths.
- **Risks**:
  - Some tests assert exact request/removal order; refactors can break tests even when behavior is acceptable.
  - Global `removeMetadata` variable in tests can create coupling if tests are parallelized.
- **Study notes**: Best source to infer intended semantics of candidate ranking and cleanup policies.

## sources/virtualization-containers/moby/daemon/internal/distribution/registry.go

- **Purpose**: Registry repository client construction with transport, auth negotiation, media-type policy constants.
- **Important symbols/config**:
  - Media policy: `supportedMediaTypes`, `defaultImageTypes`, `pluginTypes`, `mediaTypeClasses` init.
  - `newRepository` builds HTTP transport timeouts/TLS, pings v2 endpoint, wires token/basic/pass-through auth.
  - `passThruTokenHandler` injects bearer token directly.
- **Dependencies**: registry ping/auth utilities, docker distribution client, OpenTelemetry-enabled transport via `newTransport`.
- **Integration role**: Shared constructor for pull/push/repository listing flows.
- **Risks**:
  - Broad supported media type prefixes intentionally permissive; may admit unknown artifact classes until later checks.
  - Auth flow behavior depends on challenge responses and token scope correctness.
- **Study notes**: Understand distinction between `RegistryToken` pass-through and credential-store token handler path.

## sources/virtualization-containers/moby/daemon/internal/distribution/registry_unit_test.go

- **Purpose**: Validates registry token pass-through behavior and redirect safety.
- **Important symbols/config**:
  - `tokenPassThruHandler`, `testTokenPassThru`.
  - `TestTokenPassThru`: token should be sent to target registry.
  - `TestTokenPassThruDifferentHost`: token must not be forwarded across host redirect.
- **Dependencies**: httptest, puller/repository setup.
- **Integration role**: Security regression checks for auth header propagation rules.
- **Risks**: Partial mock of registry flow; intentionally expects eventual pull failure.
- **Study notes**: Confirms sensitive header stripping on cross-host redirect is a required invariant.

## sources/virtualization-containers/moby/daemon/internal/distribution/repository.go

- **Purpose**: Fetches reachable distribution repositories for a reference across configured pull endpoints.
- **Important symbols/config**:
  - `GetRepositories` validates name, resolves endpoints, attempts `newRepository` per endpoint, returns successful subset.
- **Dependencies**: registry endpoint resolver, `errdefs.InvalidParameter`, logging.
- **Integration role**: Discovery/helper API for callers needing repository handles rather than immediate pull.
- **Risks**: Returns `lastError` when all endpoints fail; may hide earlier distinct failures.
- **Study notes**: Mirrors endpoint-iteration strategy but without pull-specific fallback wrappers.

## sources/virtualization-containers/moby/daemon/internal/distribution/transport.go

- **Purpose**: Creates request-modifying registry transport wrapped with OpenTelemetry instrumentation.
- **Important symbols/config**:
  - `newTransport(base, modifiers...)` => `transport.NewTransport` then `otelhttp.NewTransport`.
- **Dependencies**: docker distribution transport modifiers, OTel HTTP instrumentation.
- **Integration role**: Shared transport factory used by `newRepository`; ensures trace propagation (`traceparent`) through registry calls.
- **Risks**: Instrumentation layering changes could affect behavior/performance if modifier order is altered.
- **Study notes**: Small but central hook for observability in all registry network operations.

