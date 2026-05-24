# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/resolver_windows.go

Source group: `group-033155-0c1198d36948`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/authorizer.go`
- Purpose: Implements Docker registry auth negotiation and credential/token application (`Authorizer`) for per-host requests.
- Important symbols/configuration: `dockerAuthorizer`, `AuthorizerOpt` (`WithAuthClient`, `WithAuthCreds`, `WithAuthHeader`, `WithFetchRefreshToken`), `authHandler`, `doBearerAuth`, `doBasicAuth`, `invalidAuthorization`.
- Dependencies: `core/remotes/docker/auth` (challenge parsing + token fetch), `remoteerrors.ErrUnexpectedStatus`, `errdefs`, `log`.
- Integration role: `request.retryRequest` (in `resolver.go`) feeds 401 responses into `AddResponses`; later `request.authorize` calls `Authorize` to set `Authorization` header.
- Risks: global lock in `AddResponses` covers credential callback/token-option generation (potential contention); bearer-token cache key is joined scope string (grammar-equivalent scope permutations may miss cache hit); fallback behavior is registry-status heuristic-based.
- Study notes: per-scope token fetch de-dup uses `authResult` + `WaitGroup` to prevent thundering herd; refresh token callback is optional and only invoked when returned.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/converter.go`
- Purpose: Rewrites legacy manifest config media type (`application/octet-stream`) to Docker schema2 config media type.
- Important symbols/configuration: `LegacyConfigMediaType`, `ConvertManifest`.
- Dependencies: `content.Store` read/write, `images` media-type helpers/constants, `remotes.MakeRefKey`, OCI manifest types, digest recomputation.
- Integration role: compatibility repair path for old manifests before normal content workflows consume them.
- Risks: changes descriptor digest/size (new blob identity); old manifest is left for GC; only handles manifest (not index/list) by design.
- Study notes: writes GC reference labels (`containerd.io/gc.ref.content.N`) for config+layers to preserve reachability semantics.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/errcode.go`
- Purpose: Defines typed Docker/distribution-style error model and JSON envelope parsing/serialization.
- Important symbols/configuration: `ErrorCode`, `Error`, `Errors`, `ParseErrorCode`, `unexpectedResponseErr`.
- Dependencies: `remoteerrors.NewUnexpectedStatusErr`, std `errors.Join`, JSON marshaling.
- Integration role: `unexpectedResponseErr` enriches plain HTTP status failures with registry-provided typed error payloads; used throughout resolver/fetch/push paths.
- Risks: consumers must handle joined errors (`errors.Is`/`errors.As`) correctly; unknown codes normalize to `ErrorCodeUnknown`.
- Study notes: `Errors.UnmarshalJSON` collapses simple error entries into `ErrorCode` when detail/message are default-like, preserving compact semantics.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/errdesc.go`
- Purpose: Registry for error descriptors (code/value/message/http status) and predefined common distribution errors.
- Important symbols/configuration: `Register`, `ErrorCodeUnknown/Unsupported/Unauthorized/Denied/Unavailable/TooManyRequests`, descriptor maps.
- Dependencies: std `sync` and `sort`.
- Integration role: backing metadata for `ErrorCode` string/message/status behavior in `errcode.go`.
- Risks: runtime registration panics on duplicate code/value; shared maps/slices are global mutable state.
- Study notes: `GetErrorCodeGroup` sorts the returned slice in place (backed by stored slice), so group ordering is globally mutated to sorted order.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/fetcher.go`
- Purpose: Implements remote content fetch (by descriptor/digest), including parallel ranged downloads and content-encoding decode.
- Important symbols/configuration: `dockerFetcher.Fetch`, `FetchByDigest`, `open`, custom async `pipe`/`pipeReader`/`pipeWriter`, `fnOnClose`.
- Dependencies: `dockerBase` request/retry plumbing (`resolver.go`), `images` manifest/index checks, `zstd`/`gzip`/`deflate`, limiter via `Acquire/Release`.
- Integration role: primary blob/manifest pull path used by resolver-provided fetcher, with fallback order: descriptor URLs -> manifests (for manifests) -> blobs.
- Risks: concurrency complexity (goroutines/chunk queue/cancel paths); range-based parallelism depends on registry range correctness; encoded-body + ranged fetch behavior varies by registry; unsupported content-encoding hard-fails.
- Study notes: adaptively downgrades to serial when range ignored (`errContentRangeIgnored`) or small remaining size; uses HTTP read-seeker wrapper for reconnect/seek behavior.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/handler.go`
- Purpose: Maintains distribution-source labels on content and chooses cross-repo mount candidates.
- Important symbols/configuration: `AppendDistributionSourceLabel`, `appendDistributionSourceLabel`, `distributionSourceLabelKey`, `selectRepositoryMountCandidate`.
- Dependencies: `content.Manager`, `images.HandlerFunc`, `labels` validation, `reference.Spec`.
- Integration role: label propagation supports later push optimization (mount-from source repo selection in `pusher.go`).
- Risks: label size limits can skip updates; dedupe/sort logic is string-based and may be sensitive to repo naming edge cases.
- Study notes: mount candidate heuristic prefers longest common path-prefix components with target repo, excluding exact same repo.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/httpreadseeker.go`
- Purpose: Read/seek wrapper over reopenable HTTP body stream with limited retry on unexpected EOF.
- Important symbols/configuration: `httpReadSeeker`, `maxRetry=3`, `Read`, `Seek`, `reader`.
- Dependencies: opener callback from fetcher, `errdefs` for API-level errors, logging.
- Integration role: used by fetch paths to support resumable reads and seeker-like behavior over HTTP responses.
- Risks: repeated `io.ErrUnexpectedEOF` with no progress eventually fails; size `-1` limits `SeekEnd`; reopen logic relies on backend offset support.
- Study notes: proactively closes RC on EOF to satisfy CRI pull progress timeout behavior.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/pusher.go`
- Purpose: Implements remote push flow for blobs/manifests plus upload state tracking and writer interface.
- Important symbols/configuration: `dockerPusher.push`, `pushWriter`, `requestWithMountFrom`, `getManifestPath`, tracker locking via `StatusTrackLocker`.
- Dependencies: `content.Writer` APIs, `images` media-type checks, cross-repo source labels (`selectRepositoryMountCandidate`), request/retry plumbing.
- Integration role: resolver-provided pusher path; handles existence checks, optional mount-from fast path, upload session creation, final commit validation.
- Risks: tracker is process-local abstraction (default in-memory, non-persistent); async goroutine + pipe swap/reset paths are subtle; redirecting upload host strips authorizer on host/scheme change (secure default but can impact auth continuity).
- Study notes: `Writer` can return `ErrUnavailable` to prevent duplicate concurrent upload of same ref; `Commit` validates size + digest + optional `Docker-Content-Digest` header.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/referrers.go`
- Purpose: Fetches OCI referrers list for a subject digest, with endpoint fallback behavior.
- Important symbols/configuration: `FetchReferrers`, `openReferrers`, artifact-type filtering, `QueryFilters`.
- Dependencies: `remotes.FetchReferrersConfig`, fetcher `open`, OCI index decode.
- Integration role: enables SBOM/signature/attestation discovery workflows via OCI referrers APIs or fallback tag scheme.
- Risks: large index rejected by `MaxManifestSize`; fallback (`manifests/<digest-with-colon-replaced>`) depends on registry conventions; not-found normalized to empty list.
- Study notes: validates JSON stream strictness by ensuring EOF after one object decode.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/registry.go`
- Purpose: Defines registry host capabilities and default host/client configuration helpers.
- Important symbols/configuration: `HostCapabilities` flags, `RegistryHost`, `RegistryHosts`, `ConfigureDefaultRegistries`, `DefaultHTTPTransport`, `MatchLocalhost`.
- Dependencies: std `net/http`, `tls`, `net`.
- Integration role: provides host policy objects consumed by resolver/fetcher/pusher request construction and capability filtering.
- Risks: capability misconfiguration can route trusted operations (resolve/push) to untrusted mirrors; localhost matching excludes exotic textual IP forms.
- Study notes: default maps `docker.io` to `registry-1.docker.io`; plain HTTP can be enabled selectively via match funcs.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/resolver.go`
- Purpose: Core registry resolver and HTTP request engine (resolve references, create fetcher/pusher, retries/auth, transport fallback helpers).
- Important symbols/configuration: `NewResolver`, `ResolverOptions`, `dockerResolver.Resolve`, `dockerBase`, `request.do/doWithRetries`, retry policy, `MaxManifestSize`, `NewHTTPFallback`.
- Dependencies: `reference` parsing, `images` media types, `transfer` performance/limiter config, tracing hooks, auth authorizer interface.
- Integration role: central orchestration layer tying hosts/auth/scopes/request lifecycle to fetch/push/referrers subsystems.
- Risks: `MaxManifestSize` constant uses `1048` multiplier (not exact MiB); retry recursion bounded by response count but still repeated network churn; HEAD->GET mutation on 405 is in-place request state change.
- Study notes: resolve trust boundary is explicit: name-to-digest resolve only on hosts with `HostCapabilityResolve`; when digest/size missing from HEAD, GET body is read to compute digest and size.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/resolver_unix.go`
- Purpose: Unix-specific connection-refused detection helper.
- Important symbols/configuration: `isConnError` (`syscall.ECONNREFUSED`).
- Dependencies: `syscall`, `errors`.
- Integration role: used by HTTP fallback logic to decide HTTPS->HTTP retry conditions.
- Risks: narrow errno matching may miss other transient dial failure classes.
- Study notes: build-tag split keeps platform-specific errno handling isolated.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/resolver_windows.go`
- Purpose: Windows-specific connection-refused detection helper.
- Important symbols/configuration: `isConnError` checks both `syscall.ECONNREFUSED` and `windows.WSAECONNREFUSED`.
- Dependencies: `golang.org/x/sys/windows`.
- Integration role: same fallback-decision hook as Unix variant.
- Risks: still intentionally narrow to refused-connection cases only.
- Study notes: mirrors Unix behavior with Windows socket error compatibility.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/scope.go`
- Purpose: Builds and carries registry auth scopes in `context.Context`.
- Important symbols/configuration: `RepositoryScope`, `ContextWithRepositoryScope`, `WithScope`, `ContextWithAppendPullRepositoryScope`, `GetTokenScopes`.
- Dependencies: `reference.Spec`, std `sort`, `url`.
- Integration role: resolver/pusher/fetcher annotate context; authorizer reads scopes for bearer token requests.
- Risks: dedupe is pure string equality and grammar-unaware (`pull,push` vs `push,pull` treated different).
- Study notes: scopes are sorted before dedupe, improving cache stability for common identical scope strings.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/status.go`
- Purpose: Defines upload/push status model and in-memory tracker with optional per-ref locking.
- Important symbols/configuration: `Status`, `PushStatus`, `StatusTracker`, `StatusTrackLocker`, `memoryStatusTracker`, `NewInMemoryTracker`.
- Dependencies: `content.Status`, `moby/locker`, `errdefs`.
- Integration role: used by pusher/pushWriter to coordinate concurrent writers, progress, commit state, and reset/error signaling.
- Risks: default tracker state is volatile (lost on process restart); callers must use locker interface where race-free status transitions matter.
- Study notes: `GetStatus` returns `ErrNotFound`-wrapped miss, which drives push path branching for new vs in-progress refs.

