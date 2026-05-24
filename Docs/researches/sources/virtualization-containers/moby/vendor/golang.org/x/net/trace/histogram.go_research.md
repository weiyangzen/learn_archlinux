# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/trace/histogram.go

Source group: `group-034278-7804023ded91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/trace/events.go`

- **Purpose:** Implements `EventLog` for long-lived object tracing and renders `/debug/events` HTML (family summary + per-log expanded view with stack and recent entries).
- **Important symbols/configuration:** `maxEventsPerLog=100`; error-age `buckets` (`total`, `<10s`, `<1m`, ...); global `families` map guarded by `famMu`; `eventFamily` with `Count`/`Copy`; `eventLog` with refcount (`ref`/`unref`), freelist (`freeEventLogs`), append/discard behavior.
- **Dependencies:** stdlib (`net/http`, `html/template`, `runtime`, `sync`, `atomic`, `time`, etc.); shared `elapsed` formatter from `trace.go`; template helper funcs (`elapsed`, `trimSpace`).
- **Integration role:** `trace.Events` handler (in `trace.go`) authorizes and calls `RenderEvents`; `NewEventLog` registers logs by family; `Finish` deregisters and returns objects to freelist.
- **Risks/edge cases:** `RenderEvents(..., sensitive bool)` currently ignores `sensitive` (no redaction path for event-log text); `Events()` returns internal slice without copy (safe for current template path but not defensive API design); discard path does per-event `fmt.Sprintf`, and TODO notes possible allocation pressure.
- **Study notes:** Track lifecycle carefully (`NewEventLog` -> `family.add` -> `Finish` -> `remove` -> `unref`); understand “error recency” filtering via `LastErrorTime`; review lock layering (`famMu` vs per-family `mu`) and the TODO about count-loop placement.

---

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/trace/histogram.go`

- **Purpose:** Histogram implementation for request-latency stats used by `/debug/requests` latency views.
- **Important symbols/configuration:** `bucketCount=38` (power-of-two buckets); compact single-bucket optimization (`value`/`valueCount`) before allocating full `buckets`; stats methods (`average`, `variance`, `standardDeviation`, `median`, `percentileBoundary`); HTML rendering via `distTmpl`.
- **Dependencies:** `golang.org/x/net/internal/timeseries` (`Observable` contract: `Add`, `Clear`, `CopyFrom`, `Multiply`, `New`); stdlib math/template/log/bytes/sync.
- **Integration role:** `trace.finish` records elapsed microseconds into family `MinuteHourSeries`; `Render` in `trace.go` pulls minute/hour/total observables and renders histogram HTML.
- **Risks/edge cases:** Not internally synchronized (caller must lock, which `trace.go` does via `LatencyMu`); percentile math is bucket-estimated (not exact quantiles); `newData()` forces bucket allocation, changing internal representation (not semantics).
- **Study notes:** Verify `Multiply` semantics in timeseries context (scales weighted counts, not value domain); inspect how minute/hour windows are aged in `timeseries` package to interpret displayed latency correctly.

---

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/trace/trace.go`

- **Purpose:** Core tracing package for short-lived request traces and HTTP debug endpoints `/debug/requests` and `/debug/events` (the latter delegated to `events.go`).
- **Important symbols/configuration:** Public `Trace` interface (`LazyLog`, `LazyPrintf`, `SetError`, `SetRecycler`, `SetTraceInfo`, `SetMaxEvents`, `Finish`); auth hook `AuthRequest`; global stores `activeTraces` and `completedTraces`; per-family `Buckets` (latency/error conditions) + `Latency` series; caps: `tracesPerBucket=10`, `maxActiveTraces=20`, `maxEventsPerTrace=10`.
- **Dependencies:** stdlib HTTP/template/concurrency/runtime; internal `timeseries`; local histogram implementation; automatic handler registration in `init`.
- **Integration role:** Entry point used by application code (`trace.New`, optional `NewContext`/`FromContext`); on `Finish`, trace is removed from active set, bucketed into completed-family views, and latency sample is added for histogram pages.
- **Risks/edge cases:** `init` panics if `/debug/requests` already registered (detects duplicate trace package copies); lazy events can pin referenced memory until trace discard; `SetRecycler` runs callbacks in goroutines, so recycler must be concurrency-safe; `Events()` returns underlying event slice (best-effort debug path, not deep-copied); sensitive redaction applies to request traces in template, not event logs.
- **Study notes:** Follow refcount ownership (`New`/bucket copies/active views/free list) to avoid leaks; understand bucket conditions (`minCond`, `errorCond`) and query args (`fam`, `b`, `exp`, `rtraced`, `show_sensitive`) to interpret debug UI behavior.

