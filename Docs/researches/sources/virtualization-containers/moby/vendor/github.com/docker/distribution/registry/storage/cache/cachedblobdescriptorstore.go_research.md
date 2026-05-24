# Research: sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/storage/cache/cachedblobdescriptorstore.go

Source group: `group-033300-d69b2b3f3ada`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/storage/cache/cache.go`

**Purpose**
- Defines cache-layer interfaces/helpers for blob descriptor metadata in Docker Distribution storage.
- Standardizes validation criteria before descriptors are accepted into cache implementations.

**Important symbols / configuration**
- `BlobDescriptorCacheProvider`:
  - Extends `distribution.BlobDescriptorService` (global descriptor operations).
  - Adds `RepositoryScoped(repo string)` for repo-local cache views.
- `ValidateDescriptor(desc distribution.Descriptor) error`:
  - Enforces `desc.Digest.Validate()`.
  - Rejects negative `desc.Size`.
  - Rejects empty `desc.MediaType`.

**Dependencies**
- `github.com/docker/distribution` for descriptor/service contracts.
- `fmt` for structured validation errors.

**Integration role**
- Acts as a contract boundary for cache backends (e.g., in-memory/Redis implementations elsewhere).
- `ValidateDescriptor` is a shared admission gate to keep cache data quality consistent across providers/scopes.

**Risks**
- Validation is strict on media type presence; callers with incomplete descriptors will fail caching.
- No semantic checks beyond digest/size/media type (e.g., digest-descriptor mismatch policies are not handled here).

**Study notes**
- Key architectural point: global + repository-scoped cache is explicit in interface design.
- Track where `ValidateDescriptor` is called to understand whether validation is universally enforced or best-effort.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/storage/cache/cachedblobdescriptorstore.go`

**Purpose**
- Implements a read-through cache wrapper (`cachedBlobStatter`) over a blob descriptor backend.
- Adds cache hit/miss/request metrics and optional error logging via pluggable tracker.

**Important symbols / configuration**
- `Metrics` struct: simple counters (`Requests`, `Hits`, `Misses`) for tracker implementations.
- `Logger` + `MetricsTracker` interfaces:
  - `Hit()`, `Miss()`, `Metrics()`, `Logger(context.Context)`.
  - Decouples storage logic from logging/metrics backend.
- `cacheCount` (`prometheus` labeled counter):
  - Labels used: `"Request"`, `"Hit"`, `"Miss"`.
- Constructors:
  - `NewCachedBlobStatter(...) distribution.BlobDescriptorService`
  - `NewCachedBlobStatterWithMetrics(...) distribution.BlobStatter`
- Core methods:
  - `Stat`: try cache; on miss/expected unknown, fallback to backend; then backfill cache.
  - `Clear`: clears cache then backend.
  - `SetDescriptor`: writes to cache only (logs on failure, does not propagate error).

**Dependencies**
- `github.com/docker/distribution` for blob service/statter types and `ErrBlobUnknown`.
- `github.com/opencontainers/go-digest` for digest keys.
- `github.com/docker/distribution/metrics` (`prometheus` alias) for global counter.

**Integration role**
- Sits between registry storage callers and authoritative descriptor backend.
- Improves read latency and backend load by caching successful backend stats.
- Exposes observability hooks for registry operators via Prometheus + optional tracker logger.

**Risks**
- `SetDescriptor` ignores cache write errors (returns `nil`), potentially hiding cache degradation.
- `Clear` fails fast on cache clear error and may skip backend clear, risking divergence.
- Uses `goto fallback`; behavior is correct but can reduce readability/maintainability.
- Metrics label values are hardcoded strings; typos or cardinality changes would affect dashboards.

**Study notes**
- Miss policy is specifically keyed to `distribution.ErrBlobUnknown`; other cache errors are logged and treated as misses.
- Backfill happens only after successful backend `Stat`, making it a standard read-through pattern.
- Compare this wrapper with any repo-scoped cache wrappers to understand full cache hierarchy behavior.

