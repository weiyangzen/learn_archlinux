# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/net/trace/histogram.go

Source group: `group-037619-f22002b8a8ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/trace/events.go`

**Purpose**
- Implements long-lived object event logging (`EventLog`) and `/debug/events` HTML rendering.
- Groups logs by `family`, and filters groups by “time since last error” buckets.

**Important symbols / configuration**
- `maxEventsPerLog = 100`: hard cap per event log; oldest entries are collapsed into a synthetic “(N events discarded)” entry.
- `buckets []bucket`: error-age filters (`total`, `<10s`, `<1m`, …, `errors`).
- `EventLog` interface: `Printf`, `Errorf`, `Finish`.
- `NewEventLog(family, title)`: allocates log, captures creator stack via `runtime.Callers`, registers in family map.
- `eventFamily`: per-family registry with `add/remove/Count/Copy`.
- Refcount lifecycle: `eventLog.ref/unref` + `freeEventLogs` freelist channel.
- `RenderEvents`: builds family/bucket counts, parses `fam`/`b`/`exp`, sorts logs, renders template.

**Dependencies**
- Standard lib: `net/http`, `html/template`, `runtime`, `sync`, `sync/atomic`, `time`, etc.
- Internal coupling: uses `elapsed` template func defined in `trace.go`.

**Integration role**
- Companion to request tracing in `trace.go`; this file covers persistent object logs (e.g., connections/fetchers) rather than request traces.
- `Events` HTTP handler in `trace.go` delegates to `RenderEvents`.

**Risks / caveats**
- `RenderEvents` has TODO about counting outside family lock window; counts can race with concurrent updates (eventually consistent UI).
- `Events()` returns internal slice directly under lock release; callers currently read-only, but mutation would be unsafe.
- `sensitive` argument is accepted by `RenderEvents` but not applied for redaction in template path.
- Freelist/object reuse requires correct `Finish` + ref discipline; misuse can retain stale logs or leak memory.

**Study notes**
- Good example of low-overhead observability: capped buffers, refcounted snapshots, lazy UI rendering.
- Error recency bucketing is a practical triage pattern for noisy fleets.

---

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/trace/histogram.go`

**Purpose**
- Implements power-of-two bucket histograms for latency/statistics, plus HTML distribution rendering for `/debug/requests`.

**Important symbols / configuration**
- `bucketCount = 38`: fixed bucket space.
- `histogram` fields: `sum`, `sumOfSquares`, `buckets`, plus single-bucket fast path (`value`, `valueCount`).
- `addMeasurement(value int64)`: records sample and bucket.
- Stats API: `total`, `average`, `variance`, `standardDeviation`, `median`, `percentileBoundary`.
- `Add/Clear/CopyFrom/Multiply/New`: implements `timeseries.Observable`.
- Rendering path: `newData()` -> `distTmpl().Execute(...)` -> `html()`.

**Dependencies**
- `golang.org/x/net/internal/timeseries` interface integration.
- Standard lib: `math`, `html/template`, `sync`.

**Integration role**
- Used by `trace.go` per family latency series (`MinuteHourSeries`) with microsecond samples.
- Supplies HTML fragment embedded in `/debug/requests` latency views (minute/hour/total).

**Risks / caveats**
- Percentile estimation is bucket-based interpolation, not exact quantile.
- `newData()` forces bucket allocation (mutates representation) even for mostly single-value histograms.
- No explicit locking in `histogram`; thread safety depends on caller synchronization in `trace.go` (`LatencyMu`).
- Upper tail compressed into final bucket (`math.MaxInt64` bound for display), reducing precision for extreme values.

**Study notes**
- Single-value optimization is an interesting memory/CPU tradeoff before full bucket allocation.
- Power-of-two buckets favor broad latency distributions with cheap updates.

---

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/trace/trace.go`

**Purpose**
- Core request tracing system for short-lived operations, exposing `/debug/requests` and wiring `/debug/events`.
- Manages active/completed traces, bucketing, redaction, and latency timeseries.

**Important symbols / configuration**
- HTTP paths: `debugRequestsPath`, `debugEventsPath`; registered in `init()`.
- `AuthRequest`: pluggable auth/sensitivity policy (default localhost-only full access).
- `Trace` interface: `LazyLog`, `LazyPrintf`, `SetError`, `SetRecycler`, `SetTraceInfo`, `SetMaxEvents`, `Finish`.
- Limits:
- `maxActiveTraces = 20`
- `maxEventsPerTrace = 10`
- `tracesPerBucket = 10`
- `bucketsPerFamily = 9`
- Buckets in `newFamily()`: latency thresholds (`>=0ms ... >=100s`) + `errors`.
- Lifecycle:
- `New(...)`: creates trace, adds to `activeTraces`, triggers family allocation.
- `Finish()`: removes from active, inserts into matching completed buckets, records latency sample, unrefs.
- Event retention: when full, middle events are collapsed into `discarded` marker.
- Rendering: `Render(...)` parses query flags (`fam`, `b`, `exp`, `rtraced`, `show_sensitive`), emits summary/expanded tables and histogram.

**Dependencies**
- Internal: `histogram.go` (latency stats), `events.go` (`RenderEvents`/event logs).
- External internal pkg: `golang.org/x/net/internal/timeseries`.
- Standard lib concurrency/HTTP/template/runtime packages.

**Integration role**
- This is the hub module: API surface used by instrumented code, in-memory store, and debug UI handlers.
- Provides context propagation helpers (`NewContext`, `FromContext`) for trace handoff.

**Risks / caveats**
- Active trace selection (`traceSet.FirstN`) scans map and sorts; intentionally shifts cost to debug endpoint but can still be expensive under heavy active cardinality.
- `traceBucket.Copy` wrap logic uses `if x == b.length { x = 0 }`; ring wrap should conceptually reference capacity (`tracesPerBucket`), worth careful review.
- `Events()`/`Trace.Events()` return underlying slices without copy; callers must treat as immutable.
- `LazyPrintf` retains argument references until trace disposal (explicitly documented); can pin memory unexpectedly.
- `DebugUseAfterFinish` adds stack capture/logging overhead and should remain off in production.

**Study notes**
- Strong example of “debug endpoint pays the cost” design: low request-path overhead, richer on-demand introspection.
- Sensitive-data flow is explicit at event level (`Sensitive`) and render-time (`ShowSensitive`), including forced redaction via query (`show_sensitive=0`).

