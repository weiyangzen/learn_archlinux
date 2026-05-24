# Research: sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/trace_nongo11.go

Source group: `group-034120-47852334e64f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/basetypes.go`
- **Purpose:** Defines core trace data primitives and event/status structs shared across span creation/export paths.
- **Important symbols/config:** `TraceID`, `SpanID` with hex `String()`; `Annotation`; `Attribute` + constructors (`BoolAttribute`, `Int64Attribute`, `Float64Attribute`, `StringAttribute`); `LinkType`/`Link`; `MessageEventType`/`MessageEvent`; `Status`.
- **Dependencies:** `fmt`, `time`.
- **Integration role:** Base types are embedded in `SpanContext`, `SpanData`, and span mutation APIs in `trace.go`/`trace_api.go`.
- **Risks:** `Attribute.value` and map fields use `interface{}` (runtime type assumptions); status `Code` is free-form int32 (caller can use non-standard codes).
- **Study notes:** Treat this as the schema layer for in-memory trace representation.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/config.go`
- **Purpose:** Maintains global tracing configuration with partial-update semantics.
- **Important symbols/config:** `Config` fields: `DefaultSampler`, internal `IDGenerator`, per-span caps (`Max*PerSpan`); defaults (`32/128/32/32`); `ApplyConfig`.
- **Dependencies:** `sync`, `go.opencensus.io/trace/internal`.
- **Integration role:** `trace.go` reads `config` atomically when starting spans; limits control LRU/FIFO containers.
- **Risks:** `ApplyConfig` ignores zero/non-positive values, so “set to 0” cannot be expressed through this API.
- **Study notes:** Global state update is copy-on-write under `configWriteMu` + `atomic.Value`.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/doc.go`
- **Purpose:** Package-level user documentation and usage contract.
- **Important symbols/config:** Recommends `RegisterExporter`, `ApplyConfig`, `StartSpan`, `span.End`.
- **Dependencies:** None at runtime.
- **Integration role:** Defines intended operational model (context-propagated span tree + sampling/export pipeline).
- **Risks:** Docs warn that `AlwaysSample` can be high-cost in production.
- **Study notes:** Good entry point before reading implementation files.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/evictedqueue.go`
- **Purpose:** FIFO capped queue for span annotations/message events/links with drop accounting.
- **Important symbols/config:** `evictedQueue{queue, capacity, droppedCount}`, `add`.
- **Dependencies:** None.
- **Integration role:** Used by `span` in `trace.go` for capped event retention.
- **Risks:** Not internally synchronized; correctness depends on caller locking (`span.mu`).
- **Study notes:** Evicts oldest item on overflow, preserving recent events.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/export.go`
- **Purpose:** Exporter registration and exported `SpanData` payload definition.
- **Important symbols/config:** `Exporter` interface; `RegisterExporter`/`UnregisterExporter`; atomic `exporters` map snapshot; `SpanData` fields including dropped counters.
- **Dependencies:** `sync`, `sync/atomic`, `time`.
- **Integration role:** `span.End()` in `trace.go` snapshots exporters and emits `SpanData`.
- **Risks:** Exporters must be concurrent and fast; slow exporter can block end path if not async itself.
- **Study notes:** Registration is lock+copy+store for lock-free read on hot path.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/lrumap.go`
- **Purpose:** LRU wrapper for capped attributes plus eviction counting.
- **Important symbols/config:** `lruMap{cacheKeys, cache, droppedCount}`; `newLruMap`; `add/get/keys/len`.
- **Dependencies:** `github.com/golang/groupcache/lru`.
- **Integration role:** `span.AddAttributes` uses this to cap attribute count and report dropped count in `SpanData`.
- **Risks:** `keys()` order is map iteration order (non-deterministic); not synchronized internally.
- **Study notes:** Tracks key set separately because upstream `lru.Cache` does not expose full key listing.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/sampling.go`
- **Purpose:** Sampling policy primitives and built-in samplers.
- **Important symbols/config:** `Sampler`, `SamplingParameters`, `SamplingDecision`; `ProbabilitySampler`, `AlwaysSample`, `NeverSample`; default probability constant `1e-4`.
- **Dependencies:** `encoding/binary`.
- **Integration role:** `startSpanInternal` applies sampler depending on parent/local/remote semantics.
- **Risks:** Negative/NaN fractions collapse to 0 due to `!(fraction >= 0)` check; behavior is intentional but subtle.
- **Study notes:** Probability sampling derives decision from high 63 bits of trace ID for stable per-trace decisions.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/spanbucket.go`
- **Purpose:** Time-gated circular buffer buckets for span sampling in local span store.
- **Important symbols/config:** `samplePeriod = 1s`; `defaultLatencies` boundaries; `bucket` methods (`add`, `size`, `span`, `resize`); `latencyBucket` and bounds mapping.
- **Dependencies:** `time`.
- **Integration role:** Used by `spanStore` to retain representative spans by latency and error class.
- **Risks:** `add` drops spans arriving before `nextTime` (rate limiting by bucket); can hide dense bursts.
- **Study notes:** `resize` preserves newest `n` when shrinking.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/spanstore.go`
- **Purpose:** Local in-process span store for zPages/internal diagnostics (active, error, latency buckets).
- **Important symbols/config:** Global `spanStores` map with `ssmu`; `internalOnly` bridge assigned to `go.opencensus.io/internal.Trace`; APIs `Report*`, `ConfigureBucketSizes`; `spanStore.finished`.
- **Dependencies:** `sync`, `time`, `go.opencensus.io/internal`.
- **Integration role:** `startSpanInternal` registers active spans when local store enabled; `End` routes completed `SpanData` to store.
- **Risks:** Shared global storage can grow by span name cardinality; bucket sizes bounded by `maxBucketSize` but method-name explosion still possible.
- **Study notes:** Error spans keyed by status code; success spans keyed by latency buckets.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/status_codes.go`
- **Purpose:** Defines gRPC-aligned status code constants for `Span.SetStatus`.
- **Important symbols/config:** `StatusCodeOK` through `StatusCodeUnauthenticated` (0–16).
- **Dependencies:** None.
- **Integration role:** Callers set these on spans; `spanStore` buckets non-zero codes as errors.
- **Risks:** Constants are advisory; API still accepts any int32 code.
- **Study notes:** Mirrors Google RPC code proto mapping.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/trace.go`
- **Purpose:** Core tracer/span implementation: context parenting, ID generation, sampling, event recording, export, local store integration.
- **Important symbols/config:** `span` struct with mutex-protected mutable data and capped containers; `SpanContext`/`TraceOptions`; start APIs (`StartSpan`, `StartSpanWithRemoteParent`, `startSpanInternal`); mutation methods (`AddAttributes`, `Annotate`, message/link methods); `End`; global `config`; `defaultIDGenerator`.
- **Dependencies:** `context`, `crypto/rand`, `encoding/binary`, `fmt`, `math/rand`, `sync`, `sync/atomic`, `time`, `go.opencensus.io/internal`, `go.opencensus.io/trace/tracestate`.
- **Integration role:** Central runtime path tying together config, sampler, exporter registry, span store, and Go execution tracer hooks.
- **Risks:** Heavy use of global mutable state; interface{} conversions (`value.(Type)`) rely on controlled writes; exporter callbacks run inline in `End`.
- **Study notes:** Recording is disabled for unsampled spans unless local span store is enabled; `End` is idempotent via `sync.Once`.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/trace_api.go`
- **Purpose:** Public API façade and abstraction layer (`Tracer`, `SpanInterface`, wrapper `Span`).
- **Important symbols/config:** `DefaultTracer`; package-level forwarding funcs (`StartSpan`, `FromContext`, etc.); `Span` wrapper delegates to internal implementation.
- **Dependencies:** `context`.
- **Integration role:** Stable API surface decouples callers from concrete `span` implementation and supports alternative tracer implementations.
- **Risks:** Wrapper depends on non-nil `internal` in non-nil `*Span`; code guards for nil receiver but not for malformed wrapper construction.
- **Study notes:** `NewSpan` wraps any `SpanInterface`, enabling substitution in tests/custom tracers.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/trace_go11.go`
- **Purpose:** Go 1.11+ runtime trace integration hook.
- **Important symbols/config:** Build tag `go1.11`; `startExecutionTracerTask` uses `runtime/trace.NewTask` when enabled.
- **Dependencies:** `context`, `runtime/trace`.
- **Integration role:** `StartSpan*` in `trace.go` calls this to align OpenCensus spans with runtime tracing tasks.
- **Risks:** Minimal; guarded by `t.IsEnabled()` to avoid overhead when runtime tracing off.
- **Study notes:** Returns no-op end function when tracing disabled.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/trace_nongo11.go`
- **Purpose:** Compatibility fallback for pre-Go-1.11 builds.
- **Important symbols/config:** Build tag `!go1.11`; no-op `startExecutionTracerTask`.
- **Dependencies:** `context`.
- **Integration role:** Keeps call sites in `trace.go` uniform across toolchains.
- **Risks:** No runtime trace task correlation on old Go versions.
- **Study notes:** Pure stub; behaviorally inert.

