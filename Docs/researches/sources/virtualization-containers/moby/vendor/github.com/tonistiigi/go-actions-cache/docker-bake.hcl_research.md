# Research: sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-actions-cache/docker-bake.hcl

Source group: `group-034040-b5d76f1dff89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-actions-cache/.gitignore`
- **Purpose:** Excludes local build/development artifacts from this vendored module.
- **Important symbols/configuration:** `bin/` and `vendor/` are ignored; comment recommends global ignore for editor/tool files.
- **Dependencies:** None (Git behavior only).
- **Integration role:** Keeps vendored subtree clean when developing/testing this module in-place inside `moby`.
- **Risks:** Ignoring `vendor/` can hide local dependency changes during debugging if someone expects them to be tracked.
- **Study notes:** Confirms this vendor copy supports local module-mode development, not just frozen vendoring.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-actions-cache/Dockerfile`
- **Purpose:** Multi-stage build for running tests and exporting Go coverage for the module.
- **Important symbols/configuration:** `GO_VERSION`, `XX_VERSION`; stages `xx`, `base`, `test`, `test-coverage`; secret mounts for `GITHUB_TOKEN` and `ACTIONS_RUNTIME_TOKEN`; cache mounts for Go modules/build cache.
- **Dependencies:** `tonistiigi/xx`, `golang:alpine`, `git`, `openssl`, BuildKit features (`--mount=type=secret`, cache mounts).
- **Integration role:** Standardized CI/containerized test runner for the vendored project, emits `/tmp/coverage.txt`.
- **Risks:** Requires BuildKit + secrets wiring; tests may rely on live GitHub Actions cache env/token settings.
- **Study notes:** `CGO_ENABLED=0 xx-go test ... ./...` indicates cross-friendly, static-oriented test execution path.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-actions-cache/LICENSE`
- **Purpose:** Declares MIT license terms for this third-party code.
- **Important symbols/configuration:** Copyright holder `Tõnis Tiigi`, year `2021`.
- **Dependencies:** Legal metadata only.
- **Integration role:** Enables redistribution in `moby` vendor tree under permissive terms.
- **Risks:** Low technical risk; compliance risk if license text is omitted in downstream redistribution.
- **Study notes:** No custom clauses beyond standard MIT.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-actions-cache/api.md`
- **Purpose:** Reverse-engineered/collected API notes for GitHub Actions cache service behavior.
- **Important symbols/configuration:** Env vars `ACTIONS_CACHE_URL`, `ACTIONS_RUNTIME_TOKEN`, `ACTIONS_RESULTS_URL`; v1 endpoints (`GET /cache`, `POST /caches`, `PATCH /caches/[id]`, finalize `POST /caches/[id]`); notes on `version` namespacing and key prefix matching.
- **Dependencies:** GitHub Actions runtime token model and cache service semantics.
- **Integration role:** Documentation baseline that matches implementation in `cache.go`/`cache_v2.go`.
- **Risks:** Described behavior is captured from toolkit-era APIs and may drift; lock semantics (“already reserved”) can cause stuck keys after crashes.
- **Study notes:** Important operational caveat: inline workflow scripts do not automatically see cache runtime env vars.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-actions-cache/cache.go`
- **Purpose:** Core cache client for Actions cache APIs (v1 and v2 routing), token parsing, load/save flows, retries, and entry download.
- **Important symbols/configuration:**  
  - Globals: `UploadConcurrency=4`, `UploadChunkSize=32MiB`, `defaultUserAgent`, `Log`, `noValidateToken`.  
  - Types: `Cache`, `Opt`, `Scope`, `Permission`, `Blob`, `Entry`, `HTTPError`, `GithubAPIError`.  
  - Key funcs: `TryEnv`, `New`, `Load`, `Save`, `SaveMutable`, `reserve/commit/upload`, `doWithRetries`, `parseRetryAfter`, `checkResponse`, `decryptToken`.
- **Dependencies:** `jwt/v5` for unverified claim parsing, `x/sync/errgroup`, `utfbom`, stdlib HTTP/crypto/time; external `openssl` binary for encrypted token decryption path.
- **Integration role:** Main abstraction used by callers to discover runtime credentials, query caches, upload/download blobs, and enumerate keys via REST helper.
- **Risks:**  
  - `SaveMutable` returns `nil` on upload failure (`if err := c.upload(...); err != nil { return nil }`), potentially masking failed writes.  
  - JWT claims are parsed unverified (expected in this context but worth noting).  
  - `version()` currently hashes a constant suffix, not key/path content, increasing collision/shared-namespace coupling versus upstream-style versioning.
- **Study notes:** `TryEnv` supports forced API version selection and optional encrypted token transport (`GHCACHE_TOKEN_ENC`), which is mainly test-oriented.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-actions-cache/cache_v2.go`
- **Purpose:** Implements GitHub cache service v2 (Twirp endpoints + Azure Blob signed URL upload/download).
- **Important symbols/configuration:** `reserveV2`, `uploadV2`, `commitV2`, `loadV2`, `newRequestV2`, `urlV2`; shared `azureOptions` retry policy (max retries 10, delay tuning).
- **Dependencies:** Azure SDK (`azcore`, `policy`, `azblob/blob`, `azblob/blockblob`), plus core client machinery from `cache.go`.
- **Integration role:** Alternate transport path selected by `Cache.IsV2`; keeps external interface (`Load/Save`) stable while backend changes.
- **Risks:**  
  - Signed URLs can expire mid-read; mitigated by one-time reload logic, but repeated expiry/failures can still surface.  
  - Comment indicates `UploadStream` constraints; behavior may change with Azure SDK versions.
- **Study notes:** v2 uses JSON POST RPC-style endpoints, not REST-like v1 paths; response model is `ok + signed_*_url`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-actions-cache/docker-bake.hcl`
- **Purpose:** Buildx Bake configuration for testing, coverage export, and go module validation/update tasks.
- **Important symbols/configuration:** Variables for cache env toggles (`ACTIONS_CACHE_SERVICE_V2`, `ACTIONS_RESULTS_URL`, `ACTIONS_CACHE_API_FORCE_VERSION`); targets `test`, `validate-gomod`, `gomod`; default group runs `test`.
- **Dependencies:** Docker Buildx Bake, Dockerfiles (including `hack/dockerfiles/gomod.Dockerfile`), CI secrets.
- **Integration role:** Reproducible local/CI task orchestration around the Dockerfile stages.
- **Risks:** Secret/env misconfiguration can silently alter test coverage of v1/v2 branches.
- **Study notes:** `test` target outputs coverage artifact into `${DESTDIR}/coverage`, useful for vendor-module maintenance pipelines.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-actions-cache/readerat.go`
- **Purpose:** Adapts streaming HTTP bodies into a `ReaderAtCloser` abstraction used by cache download/upload helpers.
- **Important symbols/configuration:** `ReaderAtCloser` interface; `readerAtCloser` state machine with lazy reopen by offset; `toReaderAtCloser`; `rc` adapter converting `ReaderAt` to `Reader`.
- **Dependencies:** `io` only.
- **Integration role:** Enables random-access-like consumption over endpoints that may only expose sequential streams, and supports resume/reopen behavior.
- **Risks:** Not thread-safe; concurrent `ReadAt` calls can corrupt shared `offset`/connection state.
- **Study notes:** Optimizes path when underlying stream already implements `io.ReaderAt` by caching `ra`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-actions-cache/rest.go`
- **Purpose:** Wrapper for GitHub REST API listing Actions cache keys across repo refs/scopes.
- **Important symbols/configuration:** `RestAPI`, `CacheKey`, `NewRestAPI`, `ListKeys`, paging via `perPage=100`, API version header `2022-11-28`.
- **Dependencies:** GitHub REST endpoint `https://api.github.com/repos/{repo}/actions/caches`; bearer token auth; shared `Opt.Client`.
- **Integration role:** Used by `Cache.AllKeys` to gather key inventory per scope.
- **Risks:**  
  - Response status codes are not explicitly checked before JSON decode.  
  - `resp.Body.Close()` is not deferred immediately; decode errors may leak body handles.
- **Study notes:** Pagination uses `total_count` heuristic (`total > page*perPage`) rather than Link headers.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/go-actions-cache/retry.go`
- **Purpose:** Centralized backoff coordination for request retries, including shared delay queue behavior.
- **Important symbols/configuration:** `BackoffPool` fields (`queue`, `timer`, `backoff`, `target`), constants `minBackoff=1s`, `maxBackoff=90s`; methods `Wait`, `Delay`, `Reset`, `trigger`.
- **Dependencies:** `context`, `sync`, `time`, `pkg/errors`.
- **Integration role:** Used by `Cache.doWithRetries` to throttle retries (especially after 429 or retry-after handling).
- **Risks:** Queue/timer coupling is subtle; misuse from multiple independent workflows sharing one pool may induce cross-request coupling delays.
- **Study notes:** Backoff doubles after timer trigger, resets to zero on successful response paths via `Reset()`.

