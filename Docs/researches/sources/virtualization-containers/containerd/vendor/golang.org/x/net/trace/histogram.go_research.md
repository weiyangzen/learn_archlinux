# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/net/trace/histogram.go

Source group: `group-029131-8ddd789ebb84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/net/trace/events.go`

- **Purpose**: Implements long-lived `EventLog` collection and `/debug/events` rendering (family-level counts, filtered views by “time since last error”, optional expanded details with stack + event lines).
- **Important symbols/config**:
  - `maxEventsPerLog = 100`: per-log retention cap.
  - `buckets []bucket`: error-age filters (`total`, `<10s`, `<1m`, …, `errors`).
  - `EventLog` interface: `Printf`, `Errorf`, `Finish`.
  - `eventLog` internals: append-only events, `LastErrorTime`, discard counter, reference count (`refs`), creation stack.
  - `freeEventLogs` channel: object reuse freelist.
- **Dependencies**: Uses stdlib `net/http`, `html/template`, `runtime`, `sync/atomic`, locks (`famMu`, per-family/per-log mutexes). Shared helper `elapsed` comes from `trace.go`.
- **Integration role**:
  - `NewEventLog` registers logs into family registry (`families` map).
  - `Finish` unregisters and decrements refcount.
  - `RenderEvents` powers the HTTP debug endpoint wired by `Events` handler in `trace.go`.
- **Risks/notes**:
  - `RenderEvents(..., sensitive bool)` currently ignores `sensitive`; no redaction path for event log bodies in this file.
  - `Events()` returns internal slice directly under read lock; callers currently read-only, but this exposes mutable backing storage if misused.
  - TODO indicates non-ring discard path causes copies when at cap.
- **Study notes**:
  - Event overflow behavior keeps a synthetic first line `"(N events discarded)"`.
  - Error recency filtering is based solely on `LastErrorTime`; non-error-only logs fall out of nonzero-age buckets.

---

### `sources/virtualization-containers/containerd/vendor/golang.org/x/net/trace/histogram.go`

- **Purpose**: Implements latency/value histogram math + HTML rendering used by trace request statistics.
- **Important symbols/config**:
  - `bucketCount = 38`, power-of-two buckets (`[0,1)`, `[2,4)`, etc.; top bucket open-ended).
  - Single-bucket optimization: `value` + `valueCount`; sentinel `valueCount == -1` means full bucket array allocated.
  - Statistics API: `total`, `average`, `variance`, `standardDeviation`, `median`, `percentileBoundary`.
  - Implements `timeseries.Observable`: `Add`, `Clear`, `CopyFrom`, `Multiply`, `New`.
  - Rendering: `newData()` + `distTmpl()` + `html()`.
- **Dependencies**: `golang.org/x/net/internal/timeseries`, stdlib math/template/log/bytes/sync.
- **Integration role**:
  - Used by `trace.go` family latency series (`MinuteHourSeries`) to render minute/hour/total histograms in `/debug/requests`.
- **Risks/notes**:
  - Percentiles are estimated from bucket interpolation, not exact sample quantiles.
  - `newData()` forces bucket allocation (intentional for rendering), which mutates internal representation.
  - `sum` is `int64`; very large sustained measurements could theoretically overflow.
- **Study notes**:
  - Bucket boundaries come from `1 << bucket`; bucket 0 starts at `0`.
  - HTML bar widths are normalized against largest non-empty bucket (`maxHTMLBarWidth`).

---

### `sources/virtualization-containers/containerd/vendor/golang.org/x/net/trace/trace.go`

- **Purpose**: Core request-tracing system (`Trace` lifecycle), aggregation/storage, and `/debug/requests` + `/debug/events` HTTP endpoint registration/serving.
- **Important symbols/config**:
  - Endpoints: `debugRequestsPath`, `debugEventsPath`; `init()` registers handlers and panics on duplicate `/debug/requests` registration (detects multiple package copies).
  - Auth: `AuthRequest` default allows localhost only and controls “sensitive visibility”.
  - `Trace` API: `LazyLog`, `LazyPrintf`, `SetError`, `SetRecycler`, `SetTraceInfo`, `SetMaxEvents`, `Finish`.
  - Retention limits: `maxEventsPerTrace=10`, `tracesPerBucket=10`, `maxActiveTraces=20`, `bucketsPerFamily=9`.
  - Classification: duration buckets (`minCond`) + `errorCond`.
  - Latency analytics: per-family `timeseries.MinuteHourSeries` of `histogram` samples (microseconds).
- **Dependencies**: stdlib `net/http`, `context`, concurrency primitives, templates; internal `timeseries`; local `histogram` and event rendering from sibling files.
- **Integration role**:
  - `New` creates active trace and family bootstrap.
  - `Finish` moves trace from active set to completed buckets, updates latency series, and handles refcount lifecycle.
  - `Render` assembles page data (families, active/completed traces, histogram windows, redaction behavior).
- **Risks/notes**:
  - `Trace.Events()` returns internal slice directly (same exposure pattern as `events.go`).
  - Event truncation discards middle entries (keeps early/late context + discard marker), which may hide causal steps.
  - `SetRecycler` callbacks run in goroutines; implementations must be concurrency-safe and non-blocking.
  - `traceBucket.Copy` wrap condition uses `if x == b.length { x = 0 }`; this is unusual for ring traversal and worth careful verification during deeper audit.
- **Study notes**:
  - Sensitive event rendering can only be reduced (`show_sensitive=0`), not escalated by query param.
  - `DebugUseAfterFinish` adds heavy diagnostics and disables trace object reuse.

