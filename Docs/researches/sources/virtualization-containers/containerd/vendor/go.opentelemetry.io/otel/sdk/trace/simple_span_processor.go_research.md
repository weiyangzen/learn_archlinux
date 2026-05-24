# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/simple_span_processor.go

Source group: `group-029083-13b548073cf4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/README.md`
- **Purpose:** Minimal package entrypoint with pkg.go.dev badge for SDK trace package.
- **Important symbols/config:** None.
- **Dependencies:** External docs link only.
- **Integration role:** Documentation stub; no runtime impact.
- **Risks:** No technical risk, but no local guidance beyond package name.
- **Study notes:** Treat as metadata; behavior is in `.go` files.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/batch_span_processor.go`
- **Purpose:** Implements asynchronous batched span export pipeline (`batchSpanProcessor`), including queueing, timed export, flush, and shutdown.
- **Important symbols/config:** `BatchSpanProcessorOptions`, defaults (`DefaultMaxQueueSize`, `DefaultScheduleDelay`, `DefaultExportTimeout`, `DefaultMaxExportBatchSize`), options (`WithMaxQueueSize`, `WithMaxExportBatchSize`, `WithBatchTimeout`, `WithExportTimeout`, `WithBlocking`), sentinel `forceFlushSpan`.
- **Dependencies:** `SpanExporter`, `ReadOnlySpan`, `env` config readers, `observ` metrics, `otel/global` error+debug handling, `trace.SpanContext`.
- **Integration role:** Production-grade processor used by `WithBatcher`; receives `OnEnd` from spans and is coordinated by `TracerProvider` lifecycle (`ForceFlush`/`Shutdown`).
- **Risks:** Backpressure/drop tradeoff (`BlockOnQueueFull` vs drop), exporter errors are surfaced via `otel.Handle` but no retry in processor, queue/batch sizing can cause memory/latency spikes, timeout behavior depends on honoring context in exporter.
- **Study notes:** Key control paths are `OnEnd -> enqueue -> processQueue -> exportSpans`; shutdown sequence is `stopCh` + `drainQueue`; sampled-only enqueue means unsampled spans are ignored early.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/doc.go`
- **Purpose:** Package-level docs for SDK tracing.
- **Important symbols/config:** Declares import path and points to OpenTelemetry concepts + internal experimental package.
- **Dependencies:** Documentation references only.
- **Integration role:** Developer-facing package description.
- **Risks:** None at runtime.
- **Study notes:** Confirms this package is the SDK side (not API-only).

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/event.go`
- **Purpose:** Defines exported `Event` model attached to spans.
- **Important symbols/config:** `Event{Name, Attributes, DroppedAttributeCount, Time}`.
- **Dependencies:** `attribute.KeyValue`, `time.Time`.
- **Integration role:** Used in span storage (`recordingSpan.events`) and read-only snapshots/export.
- **Risks:** Mutable slices (`Attributes`) require caller discipline if reused externally.
- **Study notes:** Drop accounting is explicit via `DroppedAttributeCount`.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/evictedqueue.go`
- **Purpose:** Generic FIFO with capacity-based eviction and drop counting for events/links.
- **Important symbols/config:** `evictedQueue[T]`, constructors `newEvictedQueueEvent`, `newEvictedQueueLink`, methods `add`, `copy`.
- **Dependencies:** `slices.Clone`, `global.Warn`, `sync.Once`.
- **Integration role:** Core bounded storage behind span events/links.
- **Risks:** Eviction uses `copy` shift O(n) per overflow; large limits under heavy churn can be CPU-expensive.
- **Study notes:** First-drop warning logs only once (`logDroppedOnce`), reducing log spam.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/id_generator.go`
- **Purpose:** Defines `IDGenerator` interface and default random implementation.
- **Important symbols/config:** `IDGenerator.NewIDs`, `IDGenerator.NewSpanID`, `randomIDGenerator`, `defaultIDGenerator`.
- **Dependencies:** `math/rand/v2`, `binary.NativeEndian`, `trace.TraceID/SpanID`.
- **Integration role:** Injected into `TracerProvider`; used on every span start when IDs are needed.
- **Risks:** Custom generators can break uniqueness/validity guarantees; compatibility comments indicate API stability constraints.
- **Study notes:** Loops enforce non-zero valid IDs before returning.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/link.go`
- **Purpose:** Defines exported `Link` model connecting spans/traces.
- **Important symbols/config:** `Link{SpanContext, Attributes, DroppedAttributeCount}`.
- **Dependencies:** `trace.SpanContext`, `attribute.KeyValue`.
- **Integration role:** Span link storage, sampling input (`SamplingParameters.Links`), export snapshot.
- **Risks:** Attribute slice mutability if shared.
- **Study notes:** Cross-trace correlation structure; drop count mirrors event pattern.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/provider.go`
- **Purpose:** Implements SDK `TracerProvider`: tracer creation/caching, processor registration, flush/shutdown lifecycle, configuration options.
- **Important symbols/config:** `TracerProvider`, `tracerProviderConfig`, option APIs (`WithBatcher`, `WithSyncer`, `WithSampler`, `WithIDGenerator`, `WithResource`, `WithSpanLimits`, `WithRawSpanLimits`), env config application (`samplerFromEnv` path).
- **Dependencies:** `resource`, `instrumentation.Scope`, `SpanProcessor`, `Sampler`, `IDGenerator`, `observ`, `atomic.Pointer` state storage.
- **Integration role:** Central orchestrator for entire trace SDK pipeline; all `tracer.Start` calls route through this provider’s sampler/limits/processors.
- **Risks:** Concurrency complexity around shutdown/register/unregister; `WithSpanLimits` deprecated semantics can surprise (auto-defaulting non-positive values), while `WithRawSpanLimits` can disable everything if zero-valued.
- **Study notes:** Double-checked shutdown guards avoid deadlocks/races; processor list is copy-on-write via atomic pointer for low-contention reads.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/sampler_env.go`
- **Purpose:** Parses sampler selection from environment variables.
- **Important symbols/config:** `OTEL_TRACES_SAMPLER`, `OTEL_TRACES_SAMPLER_ARG`; supported names (`always_on`, `always_off`, `traceidratio`, `parentbased_*`); typed errors for unsupported sampler and invalid ratio.
- **Dependencies:** `os.LookupEnv`, `strconv.ParseFloat`, sampler constructors from `sampling.go`.
- **Integration role:** Used during provider initialization to build default sampler when not overridden.
- **Risks:** Invalid env values silently fall back to `TraceIDRatioBased(1.0)` with returned error; if errors are ignored upstream behavior may be broader sampling than intended.
- **Study notes:** Parent-based ratio path wraps parsed ratio sampler; naming typo `samplerParsedBasedAlwaysOff` is internal-only but hurts readability.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/sampling.go`
- **Purpose:** Defines sampler interfaces, decisions, and concrete sampler implementations.
- **Important symbols/config:** `Sampler`, `SamplingParameters`, `SamplingDecision` (`Drop`, `RecordOnly`, `RecordAndSample`), `SamplingResult`; samplers `AlwaysSample`, `NeverSample`, `TraceIDRatioBased`, `ParentBased`, `AlwaysRecord`, and parent-based option setters.
- **Dependencies:** `trace.SpanContextFromContext`, `trace.TraceState`, `attribute`, `binary.BigEndian`.
- **Integration role:** `tracer.newSpan` calls `ShouldSample`; decision determines recording/sampled flags and downstream processor/export behavior.
- **Risks:** Misconfigured parent-based delegates can unintentionally up/down-sample; ratio edge behavior clamps to fixed samplers for <=0 or >=1.
- **Study notes:** `AlwaysRecord` is key for metrics-style processors: dropped for export can still be recorded/processed locally (`RecordOnly`).

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/simple_span_processor.go`
- **Purpose:** Implements synchronous immediate export processor (`simpleSpanProcessor`).
- **Important symbols/config:** `NewSimpleSpanProcessor`, `OnEnd`, `Shutdown`, no-op `ForceFlush`, instrumentation IDs via `nextSimpleProcessorID`.
- **Dependencies:** `SpanExporter`, `observ`, `otel.Handle`, mutex/once for lifecycle safety.
- **Integration role:** Used by `WithSyncer`; useful for tests/debug, discouraged for production.
- **Risks:** High latency/overhead on request path since export is synchronous; exporter lock contention can impact throughput.
- **Study notes:** Shutdown zeroes exporter under lock before async exporter shutdown to avoid deadlock if exporter itself emits spans.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/snapshot.go`
- **Purpose:** Immutable read-only span snapshot implementation backing `ReadOnlySpan`.
- **Important symbols/config:** `snapshot` struct + full `ReadOnlySpan` method set.
- **Dependencies:** `resource.Resource`, `instrumentation.Scope`, `attribute`, `trace`.
- **Integration role:** Created in `recordingSpan.snapshot()` and passed to processors/exporters.
- **Risks:** Snapshot stores slices by copy decisions from producer path; correctness depends on producer cloning semantics (handled in `span.go` for events/links).
- **Study notes:** Maintains backward compatibility via deprecated `InstrumentationLibrary()`.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/span.go`
- **Purpose:** Core span implementation: read-write recording spans, non-recording spans, attribute/event/link handling, truncation, end lifecycle, snapshot generation.
- **Important symbols/config:** Interfaces `ReadOnlySpan`, `ReadWriteSpan`; structs `recordingSpan`, `nonRecordingSpan`, `Status`; critical methods `SetAttributes`, `AddEvent`, `AddLink`, `RecordError`, `End`, `snapshot`; helpers `truncateAttr`, `truncate`, `isRecording/isSampled`.
- **Dependencies:** Provider limits (`SpanLimits`), semantic conventions for exceptions (`semconv`), `runtime/trace` task integration, synchronization primitives, attribute/link/event models.
- **Integration role:** Runtime data plane of tracing: spans created by `tracer.go`, consumed by processors/exporters via snapshots.
- **Risks:** Hot-path locking on many operations; large attribute churn triggers dedupe/map work; truncation and limit semantics can drop data silently except warning logs; panic-handling in `End` adds event then re-panics (intentional but important operationally).
- **Study notes:** Attribute dedupe is deferred for performance; event/link queues are bounded FIFO with eviction; `origCtx` optimization preserves context for instrumentation without extra allocations.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/span_exporter.go`
- **Purpose:** Defines exporter contract at end of trace pipeline.
- **Important symbols/config:** `SpanExporter` with `ExportSpans(ctx, []ReadOnlySpan)` and `Shutdown(ctx)`.
- **Dependencies:** `context.Context`, `ReadOnlySpan`.
- **Integration role:** Implemented by OTLP/other backends; invoked by simple/batch processors.
- **Risks:** Contract requires honoring context deadlines and implementing retries internally; processor treats returned errors as unrecoverable.
- **Study notes:** Interface stability warnings (“DO NOT CHANGE”) indicate strict compatibility expectations.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/span_limits.go`
- **Purpose:** Defines span resource limits and defaults, with env-based constructor.
- **Important symbols/config:** `SpanLimits` fields and defaults; `NewSpanLimits()` reads `env` package values.
- **Dependencies:** `internal/env` getters for all limit knobs.
- **Integration role:** Provider configuration feeds span behavior in `span.go` and tracer construction.
- **Risks:** Mis-set zero/negative values have strong effects (disable vs unlimited depending on field and option API used).
- **Study notes:** Distinguish semantics of defaults/new limits from `WithSpanLimits` vs `WithRawSpanLimits` in provider options.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/span_processor.go`
- **Purpose:** Defines span processor interface and wrapper state for one-time shutdown.
- **Important symbols/config:** `SpanProcessor` (`OnStart`, `OnEnd`, `Shutdown`, `ForceFlush`), `spanProcessorState`, `spanProcessorStates`.
- **Dependencies:** `context`, `sync.Once`.
- **Integration role:** Abstraction used by provider, tracer, and concrete processors (simple/batch).
- **Risks:** Processor implementations must avoid blocking in start/end hooks to prevent app-path latency.
- **Study notes:** `spanProcessorState.state` prevents double shutdown per processor instance.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/tracer.go`
- **Purpose:** Implements SDK tracer span start path, including parent resolution, ID generation, sampling decision, processor callbacks, and runtime trace integration.
- **Important symbols/config:** `tracer.Start`, `newSpan`, `newRecordingSpan`, `newNonRecordingSpan`, `runtimeTracer`.
- **Dependencies:** `TracerProvider` (sampler, ID generator, limits, processors), `trace` API configs/options, `observ.Tracer`.
- **Integration role:** Entry point used by instrumentation to create spans; bridges API-level `trace.Tracer` calls to SDK internals.
- **Risks:** Sampling/ID decisions are central correctness path; bad custom sampler/ID generator propagates globally. `OnStart` callbacks run synchronously for recording spans, so processor slowness impacts start latency.
- **Study notes:** Child span counting only applies when parent is SDK `recordingSpan`; non-recording spans still get valid IDs and context propagation.

