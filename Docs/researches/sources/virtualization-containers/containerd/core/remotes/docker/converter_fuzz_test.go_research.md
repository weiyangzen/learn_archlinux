# Research: sources/virtualization-containers/containerd/core/remotes/docker/converter_fuzz_test.go

Source group: `group-028400-5db05ab4cd3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/core/remotes/docker/authorizer.go`
- **Purpose:** Implements Docker registry auth orchestration (Basic/Bearer), token acquisition, caching, and retry behavior after `401` challenges.
- **Important symbols/configuration:** `dockerAuthorizer`, `AuthorizerOpt` (`WithAuthClient`, `WithAuthCreds`, `WithAuthHeader`, `WithFetchRefreshToken`), per-host `handlers`, `authHandler.doBearerAuth`, `invalidAuthorization`.
- **Dependencies:** `core/remotes/docker/auth` for challenge parsing/token fetch; `remoteerrors.ErrUnexpectedStatus`; `errdefs`; containerd logging.
- **Integration role:** Used by `request.authorize` and `request.retryRequest` in resolver/fetch/push flows to react to `WWW-Authenticate` and set `Authorization`.
- **Risks:** Token scope keying is plain joined string; semantically equivalent but differently ordered scopes can miss cache. Handler map is host-keyed, so multi-tenant auth differences on same host rely on scope layer. Retry logic depends on `sameRequest` heuristic.
- **Study notes:** Bearer path prefers OAuth POST, falls back to GET token endpoint for known registry incompatibilities (404/401/400/405 case).

### `sources/virtualization-containers/containerd/core/remotes/docker/converter.go`
- **Purpose:** Rewrites legacy manifest config media type (`application/octet-stream`) to Docker schema2 config media type.
- **Important symbols/configuration:** `LegacyConfigMediaType`, `ConvertManifest`, GC labels (`containerd.io/gc.ref.content.N`), `remotes.MakeRefKey`.
- **Dependencies:** `content.Store`, `images` media type helpers, OCI manifest types, digest recomputation.
- **Integration role:** Migration/compat helper when ingesting older manifests into content store.
- **Risks:** Mutates descriptor digest/size and writes new blob; old manifest left for GC (intentional). Does nothing for non-manifest and manifest lists.
- **Study notes:** Uses `MarshalIndent`, so byte representation changes deterministically and drives new digest.

### `sources/virtualization-containers/containerd/core/remotes/docker/converter_fuzz_test.go`
- **Purpose:** Fuzzes `ConvertManifest` for robustness against arbitrary descriptor input.
- **Important symbols/configuration:** `FuzzConvertManifest`, fuzz-generated `ocispec.Descriptor`, local content store temp dir.
- **Dependencies:** `go-fuzz-headers`, `plugins/content/local`.
- **Integration role:** Guards panic/crash behavior in conversion path.
- **Risks:** Limited semantic assertions; mostly “no crash”.
- **Study notes:** Logging is silenced to avoid warning spam during fuzzing.

### `sources/virtualization-containers/containerd/core/remotes/docker/errcode.go`
- **Purpose:** Defines Docker-style typed error model (`ErrorCode`, `Error`, `Errors`) and conversion/marshal logic.
- **Important symbols/configuration:** `ErrorCoder`, `ParseErrorCode`, JSON marshal/unmarshal of `Errors`, `unexpectedResponseErr`.
- **Dependencies:** standard `errors.Join`, JSON, `remoteerrors.NewUnexpectedStatusErr`.
- **Integration role:** Wraps registry error payloads with HTTP status errors for richer caller diagnostics.
- **Risks:** `Errors` can include non-typed `error` in detail; consumers must handle mixed types. Message formatting depends on descriptor registration.
- **Study notes:** `unexpectedResponseErr` tries to decode response body into typed registry errors and joins them.

### `sources/virtualization-containers/containerd/core/remotes/docker/errdesc.go`
- **Purpose:** Registry/global catalog of error descriptors and code allocation.
- **Important symbols/configuration:** global maps (`errorCodeToDescriptors`, `idToDescriptors`, `groupToDescriptors`), `Register`, predefined standard codes.
- **Dependencies:** `sync.Mutex`, sorting helpers.
- **Integration role:** Backing metadata for `ErrorCode` string/message/status behavior.
- **Risks:** `Register` panics on duplicate IDs/codes; safe in controlled init but risky in uncontrolled extension.
- **Study notes:** Codes are process-local ints starting at `1000`; wire identity is descriptor `Value` string.

### `sources/virtualization-containers/containerd/core/remotes/docker/fetcher.go`
- **Purpose:** Implements blob/manifest download with host fallback, range support, parallel chunk fetch, and transparent decompression.
- **Important symbols/configuration:** `dockerFetcher.Fetch`, `FetchByDigest`, `open`, `createGetReq`, custom async `pipe`, performance knobs (`MaxConcurrentDownloads`, `ConcurrentLayerFetchBuffer`), `Accept-Encoding` set to `zstd,gzip,deflate`.
- **Dependencies:** resolver request machinery, errgroup, semaphore limiter via `dockerBase.Acquire/Release`, compression libs.
- **Integration role:** Main remote read path used after resolution and by descriptor-based fetch APIs.
- **Risks:** Parallel chunk path increases complexity/memory; correctness depends on range semantics and chunk ordering. Decompression chain must reverse encoding list correctly. Limiter release correctness is critical (tested).
- **Study notes:** Falls back to single stream when range unsupported (`errContentRangeIgnored`) or content too small.

### `sources/virtualization-containers/containerd/core/remotes/docker/fetcher_fuzz_test.go`
- **Purpose:** Fuzz smoke-test of `dockerFetcher.open` with arbitrary payload bytes.
- **Important symbols/configuration:** test HTTP server emits `content-range`/`content-length`; validates read length parity.
- **Dependencies:** `httptest`, `io.ReadAll`.
- **Integration role:** Basic parser/reader resilience check.
- **Risks:** Does not assert byte equality, only length.
- **Study notes:** Minimal fixture; useful as crash detector, not full behavior verifier.

### `sources/virtualization-containers/containerd/core/remotes/docker/fetcher_test.go`
- **Purpose:** Comprehensive fetcher behavior tests (range, parallelization, retries, encodings, error surfacing, limiter handling).
- **Important symbols/configuration:** `TestFetcherOpen`, `TestFetcherOpenParallel`, `TestContentEncoding`, deadlock regression tests, retry semantics for timeout/429/5xx.
- **Dependencies:** `httptest`, `semaphore`, `testify`.
- **Integration role:** Regression net for correctness/perf-related branches in `open`.
- **Risks:** Complex test harness; concurrency and timing tests can be flaky if environment is slow.
- **Study notes:** Includes explicit parser for HTTP `Range` header to emulate server-side semantics.

### `sources/virtualization-containers/containerd/core/remotes/docker/handler.go`
- **Purpose:** Maintains distribution source labels for blobs and selects cross-repo mount candidates.
- **Important symbols/configuration:** `AppendDistributionSourceLabel`, `appendDistributionSourceLabel`, `distributionSourceLabelKey`, `selectRepositoryMountCandidate`, `commonPrefixComponents`.
- **Dependencies:** content manager metadata update, label validation, reference parsing.
- **Integration role:** Enables push-time cross-repo blob mount optimization using prior source provenance.
- **Risks:** Label size limits can skip updates; candidate selection is heuristic (longest common prefix, tie favors later match).
- **Study notes:** Dedup/sort logic uses insertion-like pass and empty-string markers for duplicate removal.

### `sources/virtualization-containers/containerd/core/remotes/docker/handler_test.go`
- **Purpose:** Unit-tests label merge/dedup, label key formatting, prefix matching, mount candidate selection.
- **Important symbols/configuration:** Tests for duplicate/empty repo handling and selection behavior.
- **Dependencies:** `reference.Spec`, `labels`.
- **Integration role:** Guards provenance labeling assumptions used by pusher.
- **Risks:** Limited candidate-edge coverage (e.g., equal-prefix tie semantics).
- **Study notes:** Confirms target repo is excluded as mount source.

### `sources/virtualization-containers/containerd/core/remotes/docker/httpreadseeker.go`
- **Purpose:** Provides reconnectable `io.ReadCloser` + seek behavior over HTTP body streams with retry-on-unexpected-EOF.
- **Important symbols/configuration:** `httpReadSeeker`, `maxRetry=3`, `Read`, `Seek`, lazy `reader()` reopen logic.
- **Dependencies:** `errdefs`, logging.
- **Integration role:** Used by fetcher to support resumed reads and stable streaming semantics.
- **Risks:** Repeated `io.ErrUnexpectedEOF` with no progress eventually surfaces error; correctness depends on `open(offset)` honoring range.
- **Study notes:** Closes rc on EOF intentionally to satisfy CRI progress monitoring behavior.

### `sources/virtualization-containers/containerd/core/remotes/docker/pusher.go`
- **Purpose:** Implements remote push (manifest/blob), existence checks, cross-repo mount, resumable writer semantics, and commit validation.
- **Important symbols/configuration:** `dockerPusher.push`, `pushWriter`, `getManifestPath`, tracker interactions (`StatusTracker`), mount query builder `requestWithMountFrom`.
- **Dependencies:** resolver request/auth machinery, content APIs, digest validation, status tracker.
- **Integration role:** Primary upload path for `remotes.Pusher` and content ingester interface (`Writer`).
- **Risks:** Concurrent writer/reset handling is intricate (`content.ErrReset` path). Host change in upload location drops authorizer intentionally. Incomplete `Close` marks error state for retry.
- **Study notes:** Blob upload flow: `HEAD` existence -> `POST /blobs/uploads/` (optional mount) -> `PUT location?digest=` streaming via `io.Pipe`.

### `sources/virtualization-containers/containerd/core/remotes/docker/pusher_test.go`
- **Purpose:** Tests push happy/error paths, retry after closed writer, namespace query behavior, digest-header omission tolerance, mount fallback auth failures, reset semantics.
- **Important symbols/configuration:** `samplePusher`, `uploadableMockRegistry`, `tryUpload`, `mockAuthorizer`.
- **Dependencies:** `httptest`, `testify`, in-memory tracker.
- **Integration role:** Regression coverage for complex upload control-flow and tracker state.
- **Risks:** Mock server behavior is simplified; real registry edge-cases may differ.
- **Study notes:** Explicitly validates fallback when mount auth fails via `Authorize` or `AddResponses`.

### `sources/virtualization-containers/containerd/core/remotes/docker/referrers.go`
- **Purpose:** Fetches OCI referrers index via `/referrers/<digest>` with fallback to tag-style manifest (`sha256-...`) if needed.
- **Important symbols/configuration:** `FetchReferrers`, `openReferrers`, `FetchReferrersConfig` filters (`ArtifactTypes`, `QueryFilters`), max size guard using `MaxManifestSize`.
- **Dependencies:** fetcher `open`, JSON decoder, errdefs/log.
- **Integration role:** Supplies artifact discovery (signatures/SBOMs) to higher-level consumers.
- **Risks:** Fallback behavior depends on host capabilities and registry conventions; oversized index maps to `ErrNotFound`-wrapped error.
- **Study notes:** Validates JSON has no trailing tokens (`dec.Token()` EOF check).

### `sources/virtualization-containers/containerd/core/remotes/docker/referrers_test.go`
- **Purpose:** Validates normal/missing-length/oversize referrers handling and artifact-type filtering.
- **Important symbols/configuration:** `runReferrersTest`, synthetic index/manifests with artifact types.
- **Dependencies:** shared resolver test helpers.
- **Integration role:** Ensures compatibility of both dedicated endpoint and fallback manifest route.
- **Risks:** Focused on core path; limited malformed JSON/error payload cases.
- **Study notes:** Oversize referrers expected to error and classify as not-found semantics.

### `sources/virtualization-containers/containerd/core/remotes/docker/registry.go`
- **Purpose:** Registry host model and default host/client configuration utilities.
- **Important symbols/configuration:** `HostCapabilities` bits, `RegistryHost`, `ConfigureDefaultRegistries`, `MatchLocalhost`, `DefaultHTTPTransport`.
- **Dependencies:** net/http/tls, connection timeout tuning.
- **Integration role:** Foundation for resolver host selection/trust capability gating.
- **Risks:** Capability misconfiguration can route sensitive operations to untrusted mirrors.
- **Study notes:** Default maps `docker.io` -> `registry-1.docker.io`; localhost matcher supports loopback IPs and host:port parsing.

### `sources/virtualization-containers/containerd/core/remotes/docker/registry_test.go`
- **Purpose:** Unit tests for capability bitmask checks and localhost matching.
- **Important symbols/configuration:** `TestHasCapability`, `TestMatchLocalhost`.
- **Dependencies:** basic testing only.
- **Integration role:** Guards host capability and plain-HTTP decision helpers.
- **Risks:** Does not exercise all odd address encodings.
- **Study notes:** Includes invalid host/IP cases to avoid panics and false positives.

### `sources/virtualization-containers/containerd/core/remotes/docker/resolver.go`
- **Purpose:** Core Docker resolver: reference resolution, request execution with auth/retries, host filtering, fetcher/pusher construction, HTTP fallback helper.
- **Important symbols/configuration:** `ResolverOptions`, `NewResolver`, `Resolve`, `request` struct (`do`, `doWithRetries`, `retryRequest`, `sanitizedURL`), `MaxManifestSize`, `dockerBase`, `NewHTTPFallback`.
- **Dependencies:** `reference` parser, content/media helpers, tracing, auth authorizer, transfer performance/limiter config.
- **Integration role:** Central orchestration layer connecting auth, transport, resolve/fetch/push flows.
- **Risks:** Resolution trust boundary is sensitive (digest/media type from registry headers or manifest content). Retry logic can mutate request method (`HEAD`->`GET`). Fallback to `/blobs` intentionally restricted to 404-on-manifests path.
- **Study notes:** `sanitizedURL` preserves `ns` query but redacts other query values for safer logs.

### `sources/virtualization-containers/containerd/core/remotes/docker/resolver_test.go`
- **Purpose:** End-to-end resolver/fetch behavior under HTTP/HTTPS, auth modes, fallback behavior, proxy namespace, URL sanitization, transient error handling.
- **Important symbols/configuration:** token/basic auth wrappers, TLS fixtures, `runBasicTest`, `TestResolveTransientManifestError`, `TestResolve404ManifestFallback`, refresh-token server harness.
- **Dependencies:** `httptest`, custom handlers, remoteerrors, auth package types.
- **Integration role:** High-value regression suite for resolver semantics and compatibility.
- **Risks:** Broad integration tests may hide unit-level root cause when failing; several timing/network-dependent cases.
- **Study notes:** Explicitly verifies that 5xx on `/manifests` must not fall back to `/blobs` (to avoid wrong media type descriptors).

### `sources/virtualization-containers/containerd/core/remotes/docker/resolver_unix.go`
- **Purpose:** Unix-specific connection-error classifier.
- **Important symbols/configuration:** `isConnError` checks `syscall.ECONNREFUSED`.
- **Dependencies:** build tag `!windows`, syscall.
- **Integration role:** Used by HTTP fallback port-error logic.
- **Risks:** Narrow classification by design.
- **Study notes:** Small platform shim for resolver transport behavior.

### `sources/virtualization-containers/containerd/core/remotes/docker/resolver_windows.go`
- **Purpose:** Windows-specific connection-error classifier.
- **Important symbols/configuration:** `isConnError` checks both `syscall.ECONNREFUSED` and `windows.WSAECONNREFUSED`.
- **Dependencies:** build tag `windows`, `x/sys/windows`.
- **Integration role:** Same as Unix variant for HTTP fallback decisions.
- **Risks:** Platform-specific error mapping drift if OS/network stack behavior changes.
- **Study notes:** Mirrors Unix intent with Windows socket error coverage.

### `sources/virtualization-containers/containerd/core/remotes/docker/scope.go`
- **Purpose:** Builds and carries registry token scopes through context.
- **Important symbols/configuration:** `RepositoryScope`, `ContextWithRepositoryScope`, `WithScope`, `ContextWithAppendPullRepositoryScope`, `GetTokenScopes`.
- **Dependencies:** `reference.Spec`, context values, sort/dedup.
- **Integration role:** Feeds auth token requests with repo pull/push scope set, including mount-from extra pull scope.
- **Risks:** Dedup is string-based, not grammar-aware; equivalent scope permutations are treated as distinct.
- **Study notes:** Scope ordering is normalized lexicographically before dedup.

### `sources/virtualization-containers/containerd/core/remotes/docker/scope_test.go`
- **Purpose:** Tests scope derivation, dedup/sort behavior, and custom scope append.
- **Important symbols/configuration:** cases for push/non-push and mixed ctx/common scopes.
- **Dependencies:** `testify/assert`.
- **Integration role:** Protects scope composition used by authorizer token fetching.
- **Risks:** Does not test semantic-equivalence normalization limitations (not implemented).
- **Study notes:** Confirms custom scope survives alongside repository pull scope.

### `sources/virtualization-containers/containerd/core/remotes/docker/status.go`
- **Purpose:** Defines upload status model and in-memory status tracker with per-ref lock support.
- **Important symbols/configuration:** `Status`, `PushStatus`, `StatusTracker`, `StatusTrackLocker`, `memoryStatusTracker`, `NewInMemoryTracker`.
- **Dependencies:** containerd `content.Status`, `moby/locker`, `errdefs`.
- **Integration role:** Coordinates concurrent push writer lifecycle and resumability semantics.
- **Risks:** In-memory tracker is process-local and non-persistent; suitable for runtime coordination, not durable recovery.
- **Study notes:** `Lock/Unlock` provide per-ref critical sections while status map has separate mutex for reads/writes.

