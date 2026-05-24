# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/internal/observ/simple_span_processor.go

Source group: `group-029085-074a589d4129`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/internal/observ/batch_span_processor.go`

- **Purpose**: Implements internal metrics instrumentation (`BSP`) for the SDK BatchSpanProcessor, including queue size/capacity observation and processed-span counting.
- **Important symbols/configuration**:
  - `ScopeName`, `SchemaURL`: instrumentation scope/schema identity.
  - `ErrQueueFull`: standardized `error.type=queue_full` attribute value.
  - `BSPComponentName(id)`: `component.name` formatter (`batching_span_processor/<id>` style).
  - `NewBSP(id, qLen, qMax)`: builds instruments, registers callback for queue gauges, prepares add-options for normal vs queue-full processed counts.
  - `Processed` / `ProcessedQueueFull`: increment shared processed counter with different attribute sets.
- **Dependencies**:
  - OTel metric API (`otel`, `metric`, `attribute`), SDK versioning (`sdk.Version()`), semantic conventions (`semconv`, `otelconv`), feature gate (`sdk/internal/x.Observability`).
  - Uses Go `errors.Join` to return aggregated setup failures.
- **Integration role**:
  - Called by trace SDK BatchSpanProcessor internals to publish self-observability metrics.
  - `Shutdown()` unregisters callback; lifecycle must be tied to processor shutdown.
- **Risks**:
  - `Shutdown()` calls `b.reg.Unregister()` unguarded; if `reg` is zero-value due to partial init, behavior depends on metric SDK implementation.
  - `NewBSP` can return non-nil `*BSP` with non-nil `error`; callers must not ignore returned error or they may run with partially missing metrics.
  - Callback executes `qLen()` on collection path; expensive/locking queue length functions can impact scrape/collection latency.
- **Study notes**:
  - Attribute sets are precomputed (`WithAttributeSet`) to reduce per-call overhead.
  - Queue size/capacity are observed via callback instruments; processed counts are synchronous counters.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/internal/observ/doc.go`

- **Purpose**: Package doc stub declaring `observ` as trace SDK observability instrumentation package.
- **Important symbols/configuration**: Only package comment and import path declaration.
- **Dependencies**: None beyond Go package system.
- **Integration role**: Documentation anchor for internal package; no runtime behavior.
- **Risks**: None in code logic.
- **Study notes**: Confirms this package is intentionally scoped to SDK internal observability, not user-facing APIs.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/internal/observ/simple_span_processor.go`

- **Purpose**: Implements self-observability metrics (`SSP`) for SimpleSpanProcessor span processing outcomes.
- **Important symbols/configuration**:
  - `measureAttrsPool`: `sync.Pool` for reusable `[]attribute.KeyValue` buffers to limit allocations when attaching error attributes.
  - `SSP` struct: stores processed counter instrument, default add options, and base attrs.
  - `SSPComponentName(id)`: builds `component.name`.
  - `NewSSP(id)`: creates `sdk.processor.span.processed` counter and baseline attributes (`component.name`, `component.type`).
  - `SpanProcessed(ctx, err)`: increments metric by 1; includes `error.type` attribute when `err != nil`.
- **Dependencies**:
  - OTel metric + semantic convention packages (`otel`, `metric`, `attribute`, `semconv`, `otelconv`), feature gate (`x.Observability`), `sync.Pool`.
- **Integration role**:
  - Intended for calls from SimpleSpanProcessor processing path to record success/failure counts with low allocation overhead.
- **Risks**:
  - `addOption(err)` allocates a fresh `[]metric.AddOption` wrapper when `err != nil`; small but non-zero hot-path cost under high error rates.
  - Error classification uses `semconv.ErrorType(err)`; quality depends on upstream error typing/wrapping discipline.
  - Same partial-init pattern: object may be returned with non-nil error if instrument creation fails.
- **Study notes**:
  - Uses `WithAttributeSet(attribute.NewSet(...))` rather than `WithAttributes(...)` for efficiency/canonicalization.
  - Pool stores pointer-to-slice to avoid copying slice headers on `sync.Pool` Get/Put.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/internal/observ/tracer.go`

- **Purpose**: Provides `Tracer` instrumentation for SDK tracer-level metrics: started spans and live spans.
- **Important symbols/configuration**:
  - `meterOpts`: shared meter options (`sdk.Version`, `SchemaURL`).
  - `Tracer{enabled, live, started}` with `NewTracer()` feature-gated by `x.Observability`.
  - `SpanStarted(ctx, psc, span)`: computes attribute combination from parent origin (`none/local/remote`) and sampling result (`drop/record_only/record_and_sample`).
  - `SpanLive` / `SpanEnded`: up/down tracking of currently live spans.
  - Precomputed maps `spanStartedOpts` and `spanLiveOpts`: static attribute-set lookup tables to avoid per-call attribute construction.
- **Dependencies**:
  - OTel metric/tracing packages (`metric`, `trace`, `otelconv`), global meter provider, feature gate.
  - Uses `errors.Join` for multi-error setup reporting.
- **Integration role**:
  - Hook points for tracer lifecycle events in SDK internals: span creation and end transitions.
  - Enables dimensional metrics for parent provenance and sampling behavior.
- **Risks**:
  - Correctness depends on caller symmetry: each `SpanStarted` should eventually pair with `SpanEnded`; otherwise live-span metric drifts.
  - `SpanStarted` sampling classification uses `span.IsRecording()` and sampled bit; misordered lifecycle calls could misclassify if span state changes unexpectedly.
  - As with other constructors, partial metric init can return usable `Tracer` plus error; caller error handling is important.
- **Study notes**:
  - Fast-path checks `instrument.Enabled(ctx)` prevent unnecessary work when metric stream disabled.
  - Option maps encode all parent/sampling combinations explicitly, making telemetry dimensions stable and predictable.

