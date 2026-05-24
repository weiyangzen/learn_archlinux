# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/simple_span_processor.go

Source group: `group-034198-b9a1bfd3d116`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/README.md`
- **Purpose:** Minimal package entrypoint; points to `go.opentelemetry.io/otel/sdk/trace` API docs.
- **Important symbols/config:** None in file; acts as package-level pointer only.
- **Integration role:** Documentation anchor for vendored SDK trace package.
- **Risks/study notes:** No behavioral content; all real mechanics are in Go sources.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/batch_span_processor.go`
- **Purpose:** Implements async batching/export pipeline (`batchSpanProcessor`) for ended spans.
- **Important symbols/config:** `BatchSpanProcessorOptions`, defaults (`DefaultMaxQueueSize=2048`, `DefaultScheduleDelay=5s`, `DefaultExportTimeout=30s`, `DefaultMaxExportBatchSize=512`), options (`WithMaxQueueSize`, `WithBatchTimeout`, `WithExportTimeout`, `WithBlocking`, etc.).
- **Dependencies:** `SpanExporter`, env helpers (`internal/env`), observability hooks (`internal/observ`), OTel/global error logging.
- **Integration role:** Core production processor used by `WithBatcher`; accepts spans via `OnEnd`, queues sampled spans, exports on timer or batch size, supports `ForceFlush` and `Shutdown`.
- **Risks:** Queue overflow drop behavior (unless `WithBlocking`), exporter errors are only reported via `otel.Handle` (no internal retry), flush/shutdown sequencing complexity (sentinel `forceFlushSpan`, goroutine sync) is correctness-critical.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/doc.go`
- **Purpose:** Package-level docs for SDK tracing support.
- **Important symbols/config:** Declares package import path and references experimental feature docs.
- **Integration role:** Canonical package documentation surface.
- **Risks/study notes:** No runtime logic.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/event.go`
- **Purpose:** Defines span event data model (`Event`).
- **Important symbols/config:** `Name`, `Attributes`, `DroppedAttributeCount`, `Time`.
- **Dependencies:** `attribute.KeyValue`.
- **Integration role:** Used by `recordingSpan` event queue and exported snapshots.
- **Risks/study notes:** Drop counters must be interpreted with span limits for accurate telemetry quality assessment.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/evictedqueue.go`
- **Purpose:** Generic FIFO bounded queue with eviction accounting for events/links.
- **Important symbols/config:** `evictedQueue[T]`, `capacity`, `droppedCount`, one-time warning logging.
- **Dependencies:** `slices.Clone`, `internal/global` logger.
- **Integration role:** Backing store for span `events` and `links` in `recordingSpan`.
- **Risks:** O(n) shift on eviction (`copy` of slice) can be hot under sustained overflow; warning logs only once so persistent drops require metrics/counters, not logs.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/id_generator.go`
- **Purpose:** Defines pluggable trace/span ID generation interface and default RNG implementation.
- **Important symbols/config:** `IDGenerator` interface, `randomIDGenerator`, `defaultIDGenerator()`.
- **Dependencies:** `math/rand/v2`, `binary.NativeEndian`, `trace.TraceID/SpanID`.
- **Integration role:** `TracerProvider` uses it in `tracer.newSpan` for root/new span IDs.
- **Risks:** Uses pseudo-random source from `rand/v2`; custom generators must preserve non-zero valid IDs and uniqueness assumptions.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/link.go`
- **Purpose:** Defines span link data model (`Link`) for cross-span/trace relations.
- **Important symbols/config:** `SpanContext`, `Attributes`, `DroppedAttributeCount`.
- **Dependencies:** `trace.SpanContext`, `attribute.KeyValue`.
- **Integration role:** Stored in span link queue; emitted in snapshots/export.
- **Risks/study notes:** Attribute drop count is per-link and depends on `AttributePerLinkCountLimit`.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/provider.go`
- **Purpose:** Implements SDK `TracerProvider` lifecycle, tracer creation/cache, processor registration, flush/shutdown.
- **Important symbols/config:** `TracerProvider`, `tracerProviderConfig`, options (`WithBatcher`, `WithSyncer`, `WithSampler`, `WithIDGenerator`, `WithResource`, `WithSpanLimits`, `WithRawSpanLimits`), env application.
- **Dependencies:** `resource`, `instrumentation.Scope`, `SpanProcessor` states (`sync.Once`), sampler env parser, observability hooks.
- **Integration role:** Central orchestrator connecting sampler/ID generation/span limits/resources with tracers/processors/exporters.
- **Risks:** Concurrency-sensitive shutdown/registration paths; `WithSpanLimits` mutates zero/negative values to defaults while `WithRawSpanLimits` keeps raw semantics (easy misconfiguration trap).

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/sampler_env.go`
- **Purpose:** Maps `OTEL_TRACES_SAMPLER` and `OTEL_TRACES_SAMPLER_ARG` env vars to sampler instances.
- **Important symbols/config:** Supported names (`always_on`, `always_off`, `traceidratio`, parent-based variants), parse errors for invalid ratios.
- **Dependencies:** `os`, `strconv`, `strings`; sampler constructors from `sampling.go`.
- **Integration role:** Used during provider config bootstrap (`tracerProviderOptionsFromEnv`).
- **Risks:** Invalid/unsupported values return errors (handled via `otel.Handle`) and fall back behavior may silently differ from operator intent.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/sampling.go`
- **Purpose:** Implements sampling abstractions and built-in sampler strategies.
- **Important symbols/config:** `Sampler`, `SamplingParameters`, `SamplingDecision` (`Drop`, `RecordOnly`, `RecordAndSample`), `SamplingResult`, samplers (`AlwaysSample`, `NeverSample`, `TraceIDRatioBased`, `ParentBased`, `AlwaysRecord`).
- **Dependencies:** `trace.SpanContextFromContext`, `attribute`, `binary.BigEndian`.
- **Integration role:** Called by `tracer.newSpan` to decide recording/sampled flags and tracestate propagation.
- **Risks:** `AlwaysRecord` can increase processor load dramatically; ratio and parent composition choices directly change telemetry volume/cost and continuity semantics.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/simple_span_processor.go`
- **Purpose:** Implements synchronous immediate-export processor (`simpleSpanProcessor`).
- **Important symbols/config:** `NewSimpleSpanProcessor`, `OnEnd` exports one span at a time, `Shutdown` zeroes exporter then shuts down safely, `ForceFlush` no-op.
- **Dependencies:** `SpanExporter`, mutex/once sync, observability hooks, global warnings.
- **Integration role:** Alternative processor path (`WithSyncer`) mainly for tests/debugging/examples.
- **Risks:** High latency/overhead in production; lock/export path can backpressure request threads.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/snapshot.go`
- **Purpose:** Immutable read-only span state container implementing `ReadOnlySpan`.
- **Important symbols/config:** `snapshot` struct fields mirror span export surface (timing, attrs/events/links, drops, status, scope/resource).
- **Dependencies:** `instrumentation.Scope`, `resource.Resource`, `trace.SpanContext`.
- **Integration role:** Created from `recordingSpan.snapshot()` and passed to processors/exporters.
- **Risks/study notes:** Snapshot fidelity depends on lock timing at `End`; intended to prevent post-end mutation visibility.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/span.go`
- **Purpose:** Core span implementation for recording and non-recording spans, mutation APIs, limits enforcement, snapshotting, and end/export trigger.
- **Important symbols/config:** `ReadOnlySpan`, `ReadWriteSpan`, `recordingSpan`, `nonRecordingSpan`, `Status`, attribute/event/link truncation and dedupe, panic-to-exception event handling in `End`.
- **Dependencies:** OTel API packages (`trace`, `attribute`, `codes`, semconv), runtime stack/runtime trace, span limits via provider.
- **Integration role:** Primary runtime object created by `tracer`; on `End`, snapshots and sends to registered processors.
- **Risks:** Concurrency and lock discipline are critical; dedupe/truncate behavior affects attribute order and retained keys; high-cardinality attributes/events can still create overhead even with drops.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/span_exporter.go`
- **Purpose:** Defines exporter contract at end of trace pipeline.
- **Important symbols/config:** `SpanExporter` with `ExportSpans(ctx, []ReadOnlySpan)` and `Shutdown(ctx)`.
- **Dependencies:** `context`.
- **Integration role:** Implemented by OTLP/Jaeger/etc exporters; called by span processors synchronously.
- **Risks:** SDK expects exporter to honor context deadlines and implement retries internally; exporter errors are treated unrecoverable by SDK caller.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/span_limits.go`
- **Purpose:** Defines span/event/link/attribute limits and default/env-driven initialization.
- **Important symbols/config:** `SpanLimits` fields and defaults (most 128, attribute value length unlimited `-1`), `NewSpanLimits()` reads env keys.
- **Dependencies:** `internal/env`.
- **Integration role:** Applied at `TracerProvider` creation and enforced inside `recordingSpan`.
- **Risks:** Zero/negative semantics differ by field and by option path (`WithSpanLimits` vs `WithRawSpanLimits`), easy source of unintended total drop/unbounded growth.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/span_processor.go`
- **Purpose:** Defines processor lifecycle contract and state wrapper.
- **Important symbols/config:** `SpanProcessor` methods (`OnStart`, `OnEnd`, `ForceFlush`, `Shutdown`), `spanProcessorState` with `sync.Once`.
- **Dependencies:** `context`, `sync`.
- **Integration role:** Abstraction used by provider to chain simple/batch/custom processors safely across lifecycle.
- **Risks/study notes:** Processor implementations must be non-blocking on start/end and cancellation-aware on flush/shutdown to avoid global tracing stalls.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/tracer.go`
- **Purpose:** Implements SDK tracer that starts spans, performs parent/sampling decisions, invokes processors, and runtime trace bridging.
- **Important symbols/config:** `tracer.Start`, `newSpan`, `newRecordingSpan`, `newNonRecordingSpan`, child-count tracking, instrumentation observability hooks.
- **Dependencies:** `TracerProvider` config (sampler/id generator/limits), OTel `trace` APIs, `internal/observ`, runtime tracing via `runtime/trace` task in span implementation.
- **Integration role:** Entrypoint used by instrumentation libraries; turns API span starts into concrete SDK span objects and processing callbacks.
- **Risks:** Sampling decisions affect both trace flags and recording path; processor `OnStart` is synchronous so expensive processors impact hot request path.

