# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/control/control.go

Source group: `group-033555-1d494dc4693f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/control/control.go`

### Purpose
Implements BuildKit’s main gRPC control plane server (`controlapi.ControlServer`) plus OTLP trace export and a read-only content API. It wires sessions, solver execution, cache import/export, worker introspection, GC/prune, and build history into one controller.

### Important Symbols / Configuration
- `type Opt`: dependency injection container for all runtime services (session/worker managers, cache resolvers, history DB, leases/content store, trace exporter, GC hooks, entitlements, provenance env).
- `type Controller`: runtime coordinator with:
  - `solver *llbsolver.Solver`
  - `history *history.Queue`
  - `buildCount int64` (atomic active-build tracking)
  - throttled funcs: `throttledGC`, `throttledReleaseUnreferenced`
- `NewController(opt Opt)`:
  - initializes history queue and solver
  - creates throttled GC/release callbacks
  - schedules deferred GC trigger.
- RPC handlers:
  - Build flow: `Solve`, `Status`, `Session`
  - Maintenance: `DiskUsage`, `Prune`, internal `gc()`
  - Metadata: `ListWorkers`, `Info`
  - History: `ListenBuildHistory`, `UpdateBuildHistory`
  - Tracing: `Export` (OTLP `TraceServiceServer`)
- Compatibility/migration:
  - `translateLegacySolveRequest` upgrades deprecated request fields.
  - `compat.ValidateCompatibilityVersion`.
- Cache option handling:
  - `findDuplicateCacheOptions`, `cacheOptKey`
  - mode/error parsers for cache export (`min|max`, `ignore-error` bool).
- Small utility conversion helpers:
  - `toPBGCPolicy`, `toPBBuildkitVersion`, `toPBCDIDevices`, `entitlementsFromPB`.
- `roContentStore`: wrapper enforcing read-only behavior for registered content service.
- Header stamping:
  - `sendTimestampHeader` with `buildkit-current-timestamp`.

### Dependencies
Heavy integration with BuildKit internals:
- Solver/LLB: `llbsolver`, `frontend`, `proc`, `compat`, `pb`
- Workers/cache: `worker.Controller`, `solver.CacheManager`, `remotecache`, `bboltcachestorage`
- Sessions/gateway: `session.Manager`, `grpchijack`, `controlgateway`
- History/provenance/attestations: `history.Queue`, `attestations`, `provenancetypes`
- Containerd content exposure: `contentserver`, `content.Store`
- Telemetry: OTel SDK exporter + OTLP trace proto
- Concurrency: `errgroup`, atomic counters, throttling helpers.

### Integration Role
This file is the orchestration boundary between external API requests and internal build execution machinery. It normalizes request formats, validates compatibility, resolves exporters/importers/processors, then delegates actual solve/prune/status operations to workers/solver/history subsystems. It also enforces operational hygiene (GC cadence, cache metadata release, lease cleanup when idle).

### Risks / Edge Cases
- Concurrency/state:
  - `didPrune` in `Prune` is shared across goroutine paths; behavior is simple but deserves race-awareness review.
  - GC and prune run asynchronously/throttled; cleanup timing is intentionally eventual.
- Legacy translation:
  - `translateLegacySolveRequest` has FIXME notes about possible duplicate appends.
- Cache dedup semantics:
  - special-case for `inline`; registry dedup key uses `ref`, others hash attrs/type.
- Multi-worker TODO in `Solve`:
  - exporter resolution currently tied to default worker.
- Read-only content service:
  - write/update/delete/abort always fail by design; callers must tolerate errors.
- Error handling is mixed strict/best-effort (e.g., history finalize ignored on delete path, release-unreferenced errors logged).

### Study Notes
- Start with `Solve` for end-to-end request path; it exercises most helper logic.
- Then trace maintenance lifecycle: `Prune` + `gc()` + throttled `ReleaseUnreferenced`.
- Cross-reference:
  - `llbsolver.Solve` contract for exporter/cache/proc behavior
  - `history.Queue` semantics for finalize/delete/listen
  - worker `Prune` and `DiskUsage` implementations for policy effects.

