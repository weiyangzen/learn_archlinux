# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/memorycachestorage.go

Source group: `group-033611-1d7a771b1364`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/cachekey.go`
- **Purpose:** Defines cache key primitives (`CacheKey`, `CacheKeyWithSelector`) used to represent op-level cache identity plus dependency linkage.
- **Important symbols/configuration:** `NewCacheKey`, `TraceFields`, `Deps` (defensive clone), `clone`, `ids` map keyed by `*cacheManager`, `indexIDs` for edge-index matching.
- **Dependencies:** `digest` (OCI digest), `sync.RWMutex`, stdlib `maps`/`slices`.
- **Integration role:** Core data object shared by scheduler, cache manager, exporter, and edge-index logic.
- **Risks:** `TraceFields` dependency map uses fixed keys (`"id"`, `"selector"`) per dep-group map, so multiple entries in same group overwrite each other in logs.
- **Study notes:** Distinguish `digest` (op cachemap digest), `vtx` (LLB vertex digest), and `ID` (cache-manager-specific resolved key).

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/cachemanager.go`
- **Purpose:** Main cache manager implementation for query/load/save of cache records and persistence of cache key graph links.
- **Important symbols/configuration:** `Query`, `Records`, `Load`, `LoadWithParents`, `Save`, `getID`, `ensurePersistentKey`, `getIDFromDeps`, `rootKey`.
- **Dependencies:** `CacheKeyStorage`, `CacheResultStorage`, `identity`, `cachedigest`, `bklog/logrus`, `sync`.
- **Integration role:** Bridges abstract solver cache operations with storage backend and result backend; canonicalizes per-manager key IDs.
- **Risks:** Recursive `ensurePersistentKey` can be expensive on deep graphs; `getID` mutates `CacheKey.ids` lazily and is lock-sensitive; `LoadWithParents` cleanup correctness depends on `filterResults` map-key semantics.
- **Study notes:** `Query` both discovers and backfills missing links, so reads can mutate metadata graph.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/cacheopts.go`
- **Purpose:** Context plumbing for cache options lookup (including ancestor states) and progress-controller retrieval.
- **Important symbols/configuration:** `CacheOpts`, `WithCacheOptGetter`, `withAncestorCacheOpts`, `walkAncestors`, `ProgressControllerFromContext`.
- **Dependencies:** `context`, solver `state` graph traversal, `bklog`, `progress`.
- **Integration role:** Enables late-bound cache-load helpers (e.g., remote providers/progress wiring) without affecting cache key computation.
- **Risks:** Ancestor traversal relies on active-state map lookups; missing parents only logged as warning, potentially dropping useful opts silently.
- **Study notes:** `includeAncestors=false` intentionally short-circuits after current state.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/cachestorage.go`
- **Purpose:** Defines storage interfaces and data records for cache metadata and cache-result materialization.
- **Important symbols/configuration:** `CacheKeyStorage`, `CacheResultStorage`, `CacheResult`, `CacheInfoLink`, `ErrNotFound`.
- **Dependencies:** `compression`, `session`, OCI `digest`, `time`.
- **Integration role:** Contract boundary separating solver logic from concrete metadata/result persistence backends.
- **Risks:** Interface guarantees are semantic (not enforced); backend implementations must preserve graph/link consistency.
- **Study notes:** `CacheInfoLink` `(Input, Output, Digest, Selector)` is the structural edge descriptor used everywhere.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/combinedcache.go`
- **Purpose:** Aggregates multiple cache managers into a unified view with an optional preferred `main` manager.
- **Important symbols/configuration:** `NewCombinedCacheManager`, `Query` dedupe/priority, `Load` (rehydrate into main), `Records` with `Priority`.
- **Dependencies:** `errgroup`, `sync`, `digest`, base `CacheManager`.
- **Integration role:** Allows mixing default/local cache with extra cache sources while preferring main cache IDs/records.
- **Risks:** `Load` assumes first result after sorting/collection is desired; copy-back to main during load can add latency and side effects.
- **Study notes:** `ID()` hashes member manager IDs, giving stable combined identity for dedupe at higher layers.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/debug.go`
- **Purpose:** Scheduler debug instrumentation toggled by env vars.
- **Important symbols/configuration:** `BUILDKIT_SCHEDULER_DEBUG`, `BUILDKIT_SCHEDULER_DEBUG_STEPS`, numerous `debugScheduler*` helpers.
- **Dependencies:** `bklog`, solver `edge` internals, `go-csvvalue`.
- **Integration role:** Provides deep state-transition/request tracing without changing scheduling logic.
- **Risks:** Step filtering logic appears inconsistent (`steps[0]` handling and `strings.Contains(name, v)` direction), so targeted debugging may misfire.
- **Study notes:** Heavy logging paths are guarded by `e.debug` to reduce runtime overhead.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/edge.go`
- **Purpose:** Implements per-vertex-edge state machine for cache probing, dependency orchestration, and execution/load decisions.
- **Important symbols/configuration:** `edgeStatusType`, `unpark`, `recalcCurrentState`, `desiredStateDep`, `execIfPossible`, `process*` handlers, slow-cache phases.
- **Dependencies:** scheduler pipes, `activeOp`, cache manager APIs, `bklog`, `errors`, `digest`.
- **Integration role:** Core runtime unit driven by scheduler; converts incoming desired state into outgoing dependency/async requests.
- **Risks:** Highly stateful logic with many flags (`noCacheMatchPossible`, `keysDidChange`, phase skipping) is correctness-sensitive; subtle ordering bugs can cause deadlocks or missed cache hits.
- **Study notes:** `keysDidChange` gates both execution postponement and edge merge checks, making it critical for determinism.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/exporter.go`
- **Purpose:** Exports cache DAG records/results from `CacheKey` chains into external `CacheExporterTarget`.
- **Important symbols/configuration:** `exporter.ExportTo`, recursive `addBacklinks`, `mergedExporter`, `compareCacheRecord`, `CacheExportMode*` behavior.
- **Dependencies:** cache manager backend traversal, result storage remote loading, `cerrdefs`, `digest`, `slices`.
- **Integration role:** Converts in-memory/cache-backend metadata into transferable cache artifacts with dependency links and optional remotes.
- **Risks:** Recursive export with backlinks can be expensive; errors from dependency exporter calls are often ignored (`continue`), potentially dropping subchains silently.
- **Study notes:** Context carries memoization maps (`backlinkKey`, `resKey`) to prevent duplicate traversal and recursion loops.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/index.go`
- **Purpose:** In-memory index for detecting equivalent edges and supporting merge opportunities.
- **Important symbols/configuration:** `edgeIndex`, `LoadOrStore`, `enforceLinked`, `enforceIndexID`, `getAllMatches`, `release*`.
- **Dependencies:** `identity`, `CacheInfoLink`, `CacheKey.Deps/indexIDs`.
- **Integration role:** Scheduler calls this to discover collision/match candidates after key updates.
- **Risks:** Recursive linking/releasing across deps can become costly; relies on consistent `CacheKey` dep structure and selectors.
- **Study notes:** Matching is intersection-based across input positions, mirroring cache-manager dependency match semantics.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/jobs.go`
- **Purpose:** Orchestrates solver lifecycle: active vertex/state graph, job registration, shared-op dedup, progress/tracing wiring, and provenance traversal.
- **Important symbols/configuration:** `Solver`, `state`, `Job`, `load/loadUnlocked`, `deleteIfUnreferenced`, `sharedOp` (`CacheMap`, `Exec`, `CalcSlowCache`), `withAncestorCacheOpts`.
- **Dependencies:** scheduler, cache managers, progress/tracing, flightcontrol, session, compatibility helpers.
- **Integration role:** Central coordination layer connecting graph loading, execution scheduling, caching, and per-job context.
- **Risks:** Complex lock layering (`Solver.mu`, `state.mu`, job locks) plus mutable active graph can create subtle race/deadlock surfaces if modified.
- **Study notes:** `vertexWithCacheOptions` digest rewriting (`ignorecache` variant) is key to cache-merging semantics.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/memorycachestorage.go`
- **Purpose:** In-memory implementation of both cache metadata storage and result storage.
- **Important symbols/configuration:** `inMemoryStore` maps (`byID`, `byResult`), link/backlink maintenance, `emptyBranchWithParents`, `inMemoryResultStore`.
- **Dependencies:** `sync`, `bkmaps.SyncMap`, solver storage interfaces.
- **Integration role:** Default backend used by `NewInMemoryCacheManager`; useful for ephemeral/local solves and tests.
- **Risks:** Entire dataset is process-memory only; `WalkIDsByResult` uses write lock where read lock would suffice (contention risk).
- **Study notes:** `WalkBacklinks` rewrites digest via `rootKey(l.Digest, l.Output)` before callback, aligning exported keys with root-key namespace.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/progress.go`
- **Purpose:** Streams job progress into `client.SolveStatus` messages.
- **Important symbols/configuration:** `Job.Status`, `vertexStream.append/markCached/encore`.
- **Dependencies:** progress reader, client progress structs, `bklog`, `slices` sorting.
- **Integration role:** User-facing status/event adapter from internal progress bus.
- **Risks:** Heuristic auto-marking of inputs as cached (when downstream starts) may hide nuanced timing if upstream updates are delayed.
- **Study notes:** `encore()` synthesizes completion/canceled states for incomplete vertices on stream shutdown.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/resolvercache.go`
- **Purpose:** Per-job lock/value memoization for resolver-style shared work; plus combined wrapper across multiple caches.
- **Important symbols/configuration:** `resolverCache.Lock`, waiter channels, value accumulation, `combinedResolverCache`.
- **Dependencies:** `sync`, `slices`, `ResolverCache` interface.
- **Integration role:** Prevents duplicate remote resolution and shares resolution outcomes across merged/concurrent steps.
- **Risks:** Waiters block unbounded until release; misuse (missing release) deadlocks contenders.
- **Study notes:** Combined cache acquires sublocks in parallel and rolls back on first error.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/result.go`
- **Purpose:** Reference-sharing and split-release semantics for `Result`/`CachedResult` objects.
- **Important symbols/configuration:** `SharedResult`, `splitResult`, `SharedCachedResult`, `SplitResultProxy`, atomic release semaphore.
- **Dependencies:** `sync`, `atomic`, `bklog`, `errors`.
- **Integration role:** Enables safe cloning of results across scheduler/cache/export paths while releasing underlying resource exactly once.
- **Risks:** Double-release logs errors but indicates lifecycle misuse upstream.
- **Study notes:** `Clone()` mutates holder (`r.main`) to one half of split pair, returning the other.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/scheduler.go`
- **Purpose:** Event-driven scheduler loop for edge state-machine execution and inter-edge request piping.
- **Important symbols/configuration:** `scheduler.loop`, `dispatch`, `signal`, `build`, `newPipe`, `newRequestWithFunc`, `mergeTo`.
- **Dependencies:** internal `pipe`, `cond.StatefulCond`, edge factory, solver error defs.
- **Integration role:** Runtime engine that repeatedly unparks edges, processes updates, and handles merges.
- **Risks:** Correctness depends on strict incoming/outgoing invariants; violations trigger hard scheduler errors and forced failures.
- **Study notes:** Merge rewires both incoming and outgoing pipes and cancels old outgoing receivers to reschedule cleanly.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/types.go`
- **Purpose:** Core solver type system and interfaces (graph model, results, cache/export contracts, op/job APIs).
- **Important symbols/configuration:** `Vertex`, `Edge`, `Result`, `CachedResult`, `CacheManager`, `CacheMap`, `CacheExportOpt`, `Op`, `JobContext`.
- **Dependencies:** session, OCI content/descriptors, protobuf progress group, compression.
- **Integration role:** Stable abstraction boundary between solver core and concrete worker/op/cache/export implementations.
- **Risks:** Many semantics are convention-based (e.g., `CacheMap.Opts` must not affect key); violations by implementations can break cache correctness.
- **Study notes:** `CacheMap.Deps` combines selector-based and content-based strategies, which explains two-phase cache flow in `edge.go`.

