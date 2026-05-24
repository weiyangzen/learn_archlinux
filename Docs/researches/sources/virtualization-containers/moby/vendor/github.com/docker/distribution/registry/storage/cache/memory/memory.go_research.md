# Research: sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/storage/cache/memory/memory.go

Source group: `group-033301-5b88d2f5754d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/storage/cache/memory/memory.go`

**Purpose**
- Implements an in-process, map-backed `BlobDescriptorCacheProvider` for Docker Distribution.
- Provides both global blob descriptor caching and repository-scoped caching layers.

**Important Symbols / Configuration**
- `inMemoryBlobDescriptorCacheProvider`
  - `global *mapBlobDescriptorCache`: shared cache across repos.
  - `repositories map[string]*mapBlobDescriptorCache`: per-repo caches.
  - `mu sync.RWMutex`: protects `repositories` map and repo cache pointer setup.
- `NewInMemoryBlobDescriptorCacheProvider()`
  - Initializes empty global/per-repo maps.
- `RepositoryScoped(repo string)`
  - Validates repo name via `reference.ParseNormalizedNamed`.
  - Returns `repositoryScopedInMemoryBlobDescriptorCache` (may start with nil repo cache and lazy-allocate on first set).
- `SetDescriptor` (provider-level)
  - Writes only when digest is currently unknown.
  - Optionally writes canonical mapping under `desc.Digest` when digest/algorithm differ.
- `repositoryScopedInMemoryBlobDescriptorCache`
  - `SetDescriptor` lazily creates per-repo cache, writes repo cache, then propagates to global cache.
- `mapBlobDescriptorCache`
  - Core map store with `Stat`, `Clear`, `SetDescriptor`.
  - Validates digest (`dgst.Validate`) and descriptor (`cache.ValidateDescriptor`) on writes.

**Dependencies**
- `github.com/docker/distribution` (`Descriptor`, `BlobDescriptorService`, `ErrBlobUnknown`)
- `github.com/docker/distribution/registry/storage/cache` (`ValidateDescriptor`)
- `github.com/distribution/reference` (repository name normalization/validation)
- `github.com/opencontainers/go-digest` (digest type/validation)
- `sync`, `context` from stdlib

**Integration Role**
- Acts as the memory implementation behind Distribution’s blob descriptor cache abstraction.
- Supports fast descriptor stat/lookups during blob access flows, with repo-local and global visibility.
- Likely used as a non-persistent cache backend in registry runtime (no durability across restarts).

**Risks / Edge Cases**
- Unbounded growth: no TTL/eviction; long-lived process may accumulate descriptor entries.
- Non-persistent: cache loss on process restart.
- Repo-scoped wrapper staleness risk:
  - `RepositoryScoped` captures `repository` pointer at creation.
  - If created before repo cache allocation by another wrapper, `Stat`/`Clear` in that older wrapper can keep seeing `nil` and return `ErrBlobUnknown`.
- Locking style:
  - `repositoryScoped` `Stat`/`Clear` uses parent `Lock` (not `RLock`) just to read pointer; safe but may reduce concurrency.
- Canonical mapping branch checks both algorithm and digest inequality; behavior is conservative and may miss some non-canonical remap cases.

**Study Notes**
- Read alongside cache interface definitions and callers to confirm expected semantics of “do nothing if already known”.
- Verify whether repo-scoped cache wrappers are short-lived per request; if so, stale-pointer risk impact is reduced.
- Compare with redis/other cache backends to understand intended consistency and canonical digest handling.

