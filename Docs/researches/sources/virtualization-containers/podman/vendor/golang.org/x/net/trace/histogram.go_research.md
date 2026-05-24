# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/trace/histogram.go

Source group: `group-035836-760a24d586a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/net/trace/events.go`

- **Purpose**: Implements long-lived object event logging (`EventLog`) and `/debug/events` HTML rendering, including family grouping and “time since last error” bucket views.
- **Important symbols/configuration**:
  - `EventLog` interface: `Printf`, `Errorf`, `Finish`.
  - `NewEventLog(family, title)` captures creation stack and registers in family map.
  - Global error-age `buckets` (`total`, `<10s`, `<1m`, ... `errors`) drive UI counts/filtering.
  - `maxEventsPerLog = 100`; overflow discards oldest and injects synthetic `"(N events discarded)"`.
  - Refcount lifecycle via `ref/unref` and freelist `freeEventLogs` (chan size 1000).
  - `RenderEvents` parses query (`fam`, `b`, optional `exp`) and renders `eventsHTML`.
- **Dependencies**:
  - Go stdlib: `net/http`, `html/template`, `runtime`, `sync`, `sync/atomic`, `time`, etc.
  - Internal coupling to `trace.go` via shared helper `elapsed` used in template FuncMap.
- **Integration role**:
  - Backing store/UI path for long-lived diagnostics (connections/workers/etc.), complementary to short-lived request traces in `trace.go`.
  - Uses package-global family registry (`families`, `famMu`) for cross-instance aggregation.
- **Risks / caveats**:
  - `RenderEvents(..., sensitive bool)` ignores `sensitive`; no redaction path in events template.
  - `Events()` returns internal slice directly under read lock then unlocks; caller reads without copy (potential data race if concurrently mutated).
  - `eventFamily.remove` is linear scan; acceptable at small scale but can degrade with many logs.
  - TODO notes indicate lock-scope/perf debt (`Count` loop and non-ring-buffer implementation).
- **Study notes**:
  - Error recency filtering is based only on `LastErrorTime`; logs with no errors disappear from non-`total` buckets.
  - Stack rendering intentionally skips `runtime.*` frames for readability.
  - Memory reuse pattern (channel freelist + explicit reset) is central to this package’s low-allocation design.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/net/trace/histogram.go`

- **Purpose**: Provides histogram/statistics implementation for latency distributions used by trace family timeseries and HTML rendering.
- **Important symbols/configuration**:
  - `histogram` implements `timeseries.Observable`.
  - `bucketCount = 38`; buckets are power-of-two ranges via `getBucket`/`bucketBoundary`.
  - Single-bucket optimization: `value` + `valueCount` avoids slice allocation until needed (`allocateBuckets`).
  - Stats helpers: `total`, `average`, `variance`, `standardDeviation`, `median`, `percentileBoundary`.
  - Scaling/aggregation hooks: `Add`, `CopyFrom`, `Multiply`, `Clear`, `New`.
  - HTML helpers: `newData`, `html`, `distTmpl` produce distribution table and bar graph.
- **Dependencies**:
  - `golang.org/x/net/internal/timeseries` interface contract.
  - Stdlib `math`, `html/template`, `bytes`, `sync`, `log`.
- **Integration role**:
  - Consumed by `trace.go` family latency series (`MinuteHourSeries`) for minute/hour/total latency views in `/debug/requests`.
- **Risks / caveats**:
  - No internal locking; assumes caller/outer structure synchronizes concurrent access.
  - `percentileBoundary` relies on rounded rank and bucket interpolation; estimates can be coarse for sparse/skewed data.
  - `newData` calls `allocateBuckets`, mutating state during render-prep (safe only if externally synchronized).
- **Study notes**:
  - Last bucket upper bound uses `math.MaxInt64`, so tail is open-ended.
  - `sum` and `sumOfSquares` are maintained incrementally, enabling cheap mean/stddev over rolling merged observables.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/net/trace/trace.go`

- **Purpose**: Core request-tracing system for short-lived operations plus `/debug/requests` and `/debug/events` handlers, trace lifecycle, bucketing, and latency histograms.
- **Important symbols/configuration**:
  - HTTP paths: `debugRequestsPath`, `debugEventsPath`; auto-registered in `init()`.
  - Auth hook: `AuthRequest(req) (any, sensitive)` defaults to localhost-only access.
  - `Trace` interface: `LazyLog`, `LazyPrintf`, `SetError`, `SetRecycler`, `SetTraceInfo`, `SetMaxEvents`, `Finish`.
  - Global stores:
    - Active traces: `activeTraces map[string]*traceSet`.
    - Completed families: `completedTraces map[string]*family`.
  - Bucketing:
    - `bucketsPerFamily = 9` duration/error buckets (`minCond` thresholds + `errorCond`).
    - `tracesPerBucket = 10`; fixed ring-buffer retention per bucket.
  - Event retention:
    - `maxEventsPerTrace = 10` default.
    - On overflow, discards middle events with in-place `discarded` marker to preserve beginning/end context.
  - Object reuse:
    - Refcounted `trace` objects with freelist `traceFreeList` (chan size 1000).
- **Dependencies**:
  - Stdlib: `net/http`, `context`, `sync`, `atomic`, `html/template`, `runtime`, etc.
  - Internal `timeseries` package and local `histogram` implementation.
  - `RenderEvents` from `events.go`.
- **Integration role**:
  - Main observability endpoint for request behavior: active/completed request lists, expanded event logs, sensitivity redaction, and latency histograms.
  - Context propagation via `NewContext`/`FromContext` allows request-scoped trace access across call chains.
- **Risks / caveats**:
  - `init()` panics if `/debug/requests` already registered, explicitly guarding duplicate vendored copies in one binary.
  - `traceBucket.Copy` wrap logic uses `if x == b.length { x = 0 }`; ring wrap should be against `tracesPerBucket` and may misindex when `start != 0`.
  - `Events()` accessor returns internal event slice (no defensive copy), exposing potential concurrent read/write race.
  - `DebugUseAfterFinish` is expensive and intentionally debug-only; enabling in production hurts performance.
  - Recycler callbacks run in goroutines; caller-provided recycler must be thread-safe and non-blocking enough.
- **Study notes**:
  - `show_sensitive=0` query can force-hide sensitive logs even for authorized users; cannot force-show if auth denies.
  - Active trace listing is intentionally capped (`maxActiveTraces = 20`) to limit `/debug/requests` cost.
  - Family allocation for completed traces is triggered asynchronously on first `New`, reducing request-path latency.

