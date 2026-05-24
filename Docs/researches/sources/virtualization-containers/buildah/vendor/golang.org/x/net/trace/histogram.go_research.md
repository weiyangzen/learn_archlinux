# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/net/trace/histogram.go

Source group: `group-028099-feee3f53d449`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/trace/events.go`

- Purpose: Implements `EventLog` for long-lived object tracing and renders `/debug/events` HTML (family summary + per-log expanded detail).
- Important symbols/configuration: `maxEventsPerLog=100`; error-age `buckets` (`total`, `<10s`, `<1m`, …, `errors`); global `families` map guarded by `famMu`; `eventFamily` add/remove/count/copy; `eventLog` refcount (`ref/unref`) + freelist (`freeEventLogs`).
- Dependencies: `net/http` request parsing, `html/template` rendering, `runtime.Callers` + `runtime.FuncForPC` stack formatting, `sync/atomic` lifecycle accounting.
- Integration role: `trace.Events` handler (in `trace.go`) calls `RenderEvents`; families are keyed by logical subsystem (`NewEventLog(family, title)`), and UI can filter logs by “time since last error.”
- Risks: `RenderEvents(..., sensitive bool)` currently ignores `sensitive`; `Events()` returns internal slice directly (read path relies on external discipline); discard path does array copy on overflow (explicit TODO notes ring buffer improvement).
- Study notes: Track object lifetime `NewEventLog -> getEventFamily.add -> Finish/remove -> unref/free`; understand “recent error” semantics (`LastErrorTime`, `hasRecentError`) because bucket counts depend on it.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/trace/histogram.go`

- Purpose: Power-of-two bucket histogram for request-latency stats plus HTML distribution rendering.
- Important symbols/configuration: `bucketCount=38`; bucket ranges via `bucketBoundary(1<<bucket)`; optimized single-bucket mode (`value` + `valueCount`) before full `buckets` allocation; stats APIs (`average`, `variance`, `standardDeviation`, `median`, `percentileBoundary`).
- Dependencies: `golang.org/x/net/internal/timeseries.Observable` contract (`Add`, `Clear`, `CopyFrom`, `Multiply`, `New`), `math`, `html/template`.
- Integration role: Used by `trace.go` family latency series (`MinuteHourSeries`) and rendered in `/debug/requests` as minute/hour/total histograms.
- Risks: Histogram object is not internally synchronized (caller must serialize access); percentile interpolation is approximate and bucket-granular; `newData()` forces bucket allocation (changes representation state, though not logical values).
- Study notes: Focus on representation transitions (`valueCount` states: `0` empty, `>0` single value, `-1` full buckets) and how scaling/copy preserve invariants.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/trace/trace.go`

- Purpose: Core trace system for short-lived requests; registers `/debug/requests` and `/debug/events`; provides `Trace` API and context helpers.
- Important symbols/configuration: endpoints `debugRequestsPath`, `debugEventsPath`; auth hook `AuthRequest`; runtime controls `DebugUseAfterFinish`; limits (`bucketsPerFamily=9`, `tracesPerBucket=10`, `maxActiveTraces=20`, `maxEventsPerTrace=10`); family latency windows (minute/hour/total).
- Dependencies: `timeseries.MinuteHourSeries` (with `histogram` observables), `net/http` + templates, `sync`/`atomic`, `runtime` (use-after-finish diagnostics), `context` propagation (`NewContext`, `FromContext`).
- Integration role: `New/Finish` drive lifecycle from active set (`activeTraces`) to completed family buckets (`completedTraces`), classify by duration/error conditions, and feed latency histograms; `Render` produces the `/debug/requests` UI with summary/expanded/traced/sensitive toggles.
- Risks: Uses shared mutable state with multiple locks (`activeMu`, `completedMu`, per-trace/per-bucket locks), so future edits can easily introduce lock-order/contention issues; `AuthRequest` default trusts localhost `RemoteAddr` (deployments behind proxies must override); events are retained until trace eviction (memory pinning via `LazyLog`/`LazyPrintf`).
- Study notes: Read lifecycle in order (`New -> addEvent/Lazy* -> Finish -> bucketing + latency Add -> unref/free`), then inspect discard behavior (middle-drop strategy with recyclable callbacks) and template query parsing (`fam`, `b`, `exp`, `rtraced`, `show_sensitive`).

