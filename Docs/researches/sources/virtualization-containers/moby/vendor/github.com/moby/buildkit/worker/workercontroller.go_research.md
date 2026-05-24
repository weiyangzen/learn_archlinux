# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/workercontroller.go

Source group: `group-033711-ef91f3d32720`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/cacheresult.go`
- **Purpose:** Implements `solver.CacheResultStorage` for worker-backed results: persist/restore solver results via worker/ref IDs, probe existence, and best-effort remote descriptor loading.
- **Important symbols/config:**
  - `NewCacheResultStorage(*Controller)` wires storage to worker registry.
  - `Save(res, createdAt)` enforces retain policy (`SetCachePolicyRetain`) on `ImmutableRef` before returning `solver.CacheResult{ID, CreatedAt}`.
  - `parseWorkerRef` / `getWorkerRef` use `workerID::refID` identity format.
  - `LoadRemotes(..., compressionopt, g)` defaults compression to `compression.Default` when nil, toggles `all=false` in that case.
- **Dependencies:** `solver` result/cache interfaces, `Controller.Get`, `Worker.LoadRef`, `WorkerRef.GetRemotes`, BuildKit `cache/config`, `session.Group`, compression config.
- **Integration role:** Bridge between solver cache records and concrete worker cache refs across potentially multiple workers.
- **Risks:**
  - `LoadRemotes` swallows remote-load errors (`return nil, nil`) by design; failures can be silent.
  - ID parsing is strict (`len(parts)==2`), so malformed IDs hard-fail.
  - `Exists` is “load + release”; existence semantics depend on `LoadRef(hidden=true)` behavior.
- **Study notes:** Track where IDs are constructed (`WorkerRef.ID`) and consumed (solver cache DB/export paths) to understand cross-worker cache portability limits.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/filter.go`
- **Purpose:** Adapts `Worker` fields to containerd filter engine so worker lists can be queried with filter expressions.
- **Important symbols/config:**
  - `adaptWorker(w)` exposes filterable roots: `id`, `labels`.
  - `checkMap(fieldpath, labels)` joins remaining path with `"."` for label-key lookup.
- **Dependencies:** `containerd/v2/pkg/filters` adaptor contract; `Worker.ID()` and `Worker.Labels()`.
- **Integration role:** Used by controller `List(filterStrings...)` for worker selection.
- **Risks:**
  - Label lookup depends on dotted-path join; unusual label key/path combinations may be non-obvious.
  - Only `id` and `labels` are filterable, so queries on other worker metadata cannot work here.
- **Study notes:** Review accepted filter syntax from containerd filters to know exact matching behavior (`==`, `~=`, etc.) when debugging worker selection.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/result.go`
- **Purpose:** Defines worker-scoped solver result wrapper (`WorkerRef`) around `cache.ImmutableRef`, including stable ID format and remote retrieval override hook.
- **Important symbols/config:**
  - `WorkerRef{ImmutableRef, Worker}` and `ID()` => `workerID::refID` (`refID` empty when nil).
  - `GetRemotes(...)` prefers worker override interface for Moby integration; falls back to `ImmutableRef.GetRemotes`.
  - `NewWorkerRefResult` returns `solver.Result` impl (`workerRefResult`).
- **Dependencies:** BuildKit cache API, solver result interface, session group, cache ref config.
- **Integration role:** Canonical in-memory form exchanged between solver and worker cache storage (`cacheresult.go`).
- **Risks:**
  - `workerRefResult.Clone()` appears to mutate `r.ImmutableRef` instead of `r2.ImmutableRef`; this may violate clone expectations and aliasing safety.
  - `ID()` always includes separator even with nil ref (`workerID::`), so downstream parsers must handle empty ref IDs.
- **Study notes:** Verify clone semantics against solver expectations and upstream BuildKit version history; this is a high-value correctness checkpoint.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/worker.go`
- **Purpose:** Declares core `Worker` interface and `Infos` provider abstraction for BuildKit execution/cache workers.
- **Important symbols/config:**
  - `Worker` includes lifecycle (`Close`), identity (`ID`, `Labels`), platform/version, cache/ref IO, op/source resolution, export/prune, execution, lease/GC, CDI device manager.
  - `Infos` exposes `DefaultCacheManager()` and `WorkerInfos()`.
- **Dependencies:** Broad BuildKit subsystems (`cache`, `solver`, `executor`, `exporter`, `frontend`, `session`, containerd snapshot store, leases, CDI).
- **Integration role:** Central contract implemented by concrete worker backends; consumed by controller, solver bridge, and API surfaces.
- **Risks:**
  - Large interface surface increases implementation burden and version-coupling risk for alternative workers.
  - Methods like `LoadRef`, `FromRemote`, GC/prune have cross-component consistency requirements; mismatches can cause cache leaks or missing refs.
- **Study notes:** Map concrete worker implementations to this interface to identify which methods are overridden/customized (especially `GetRemotes` behavior via type assertion in `result.go`).

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/workercontroller.go`
- **Purpose:** Maintains in-process worker registry, default worker selection, filtering, info exposure, and graceful close.
- **Important symbols/config:**
  - `Controller.workers []Worker` (ordered; index 0 is default).
  - `Add` is explicitly **not thread-safe**.
  - `List(filterStrings...)` uses containerd filter parser + `adaptWorker`.
  - `GetDefault`, `Get(id)`, `WorkerInfos`, and `Infos()` wrapper (`infosController`).
  - `Close()` aggregates errors via `errors.Join`.
- **Dependencies:** Worker interface, filter adaptor, client worker info structs, cache manager via `Infos`.
- **Integration role:** Entry point for worker discovery/selection used by cache-result loading and likely scheduler/control-plane paths.
- **Risks:**
  - No synchronization around `workers`; concurrent `Add/List/Get/Close` can race if callers do not serialize access.
  - Default worker policy is insertion-order only; misordering can silently shift default behavior.
  - `Get(id)` is linear scan; acceptable for small sets but not scalable for large clusters.
- **Study notes:** Investigate caller-side locking/initialization sequence to confirm thread-safety assumptions are upheld.

