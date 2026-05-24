# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/internal/observ/simple_span_processor.go

Source group: `group-034200-fb1098825372`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/internal/observ/batch_span_processor.go`
- **Purpose:** Implements internal metrics instrumentation (`BSP`) for `BatchSpanProcessor` behavior: queue size/capacity observation and processed-span counting, including queue-full error classification.
- **Important symbols/config:**
  - `ScopeName`, `SchemaURL`: instrumentation scope + semconv schema binding.
  - `ErrQueueFull`: prebuilt `error.type=queue_full` attribute.
  - `BSPComponentName(id)`: stable component identity (`batching_span_processor/<id>` style).
  - `NewBSP(id, qLen, qMax)`: creates instruments, registers callback for async queue gauges, builds attribute sets for normal vs queue-full processed counts.
  - `Processed`, `ProcessedQueueFull`, `Shutdown`.
- **Dependencies:**
  - OTel metrics API (`otel`, `metric`, `attribute`), OTel SDK versioning (`sdk.Version()`), semantic conventions (`semconv`, `otelconv`).
  - `x.Observability.Enabled()` feature gate (experimental/internal switch).
  - Callback depends on caller-provided `qLen()` and static `qMax`.
- **Integration role:** Called by trace SDK processor internals to emit standardized SDK self-observability metrics; uses shared global meter provider and semantic attribute model.
- **Risks/edge cases:**
  - Partial initialization allowed: constructor may return non-nil `*BSP` with aggregated `err` from failed metric setup (`errors.Join`), so callers must handle returned error.
  - `Shutdown()` assumes `reg` is valid; behavior depends on metric SDK if callback registration failed.
  - `qLen()` is invoked from metric callback path; expensive or blocking implementations can impact collection.
- **Study notes:** Pattern demonstrates OTel internal observability style: best-effort metric wiring, precomputed attribute sets for low overhead, async observation for queue state + sync counters for events.

---

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/internal/observ/doc.go`
- **Purpose:** Package doc for `observ`; states this package provides observability instrumentation for OTel trace SDK internals.
- **Important symbols/config:** Only package declaration/import path comment; no runtime logic.
- **Dependencies:** None beyond Go package docs.
- **Integration role:** Anchors package intent for internal metric instrumentation files.
- **Risks:** None in code; potential drift if docs aren’t updated with package scope changes.
- **Study notes:** Confirms this package is internal-supporting infrastructure, not application-facing API.

---

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/internal/observ/simple_span_processor.go`
- **Purpose:** Implements `SSP` metrics instrumentation for `SimpleSpanProcessor`, counting processed spans and tagging processing errors.
- **Important symbols/config:**
  - `measureAttrsPool`: `sync.Pool` of `[]attribute.KeyValue` pointers to reduce allocations when adding transient error attributes.
  - `SSP` struct: holds counter instrument, default add options, and base attrs.
  - `SSPComponentName(id)`, `NewSSP(id)`, `SpanProcessed(ctx, err)`, `addOption(err)`.
  - Error tagging via `semconv.ErrorType(err)` only when `err != nil`.
- **Dependencies:**
  - Same OTel stack as BSP (`otel`, `metric`, `attribute`, `sdk`, `semconv`, `otelconv`).
  - `x.Observability.Enabled()` gate.
  - `sync.Pool` for perf-sensitive hot path.
- **Integration role:** Used by simple processor path to emit per-span processed metric with consistent component attributes and optional error-type dimension.
- **Risks/edge cases:**
  - Like BSP, constructor can return initialized object plus non-nil error on metric creation failure.
  - `addOption(err)` allocates a new `[]metric.AddOption` wrapper each error case (small but per-error cost).
  - `semconv.ErrorType(err)` classification quality depends on error values propagated by caller.
- **Study notes:** Good example of balancing metric dimensionality and allocation control; pool usage avoids repeated attribute slice allocs in error paths.

---

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/internal/observ/tracer.go`
- **Purpose:** Provides `Tracer`-level SDK self-observability metrics: spans started (`SDKSpanStarted`) and live span count (`SDKSpanLive` up/down).
- **Important symbols/config:**
  - `meterOpts`: scope-wide meter options (`sdk.Version()`, `SchemaURL`).
  - `Tracer` struct: `enabled` flag + `live`/`started` instruments.
  - `NewTracer()`, `Enabled()`, `SpanStarted()`, `SpanLive()`, `SpanEnded()`, internal `spanLive()`.
  - State enums and keys (`parentState*`, `samplingState*`, `spanStartedKey`, `spanLiveKey`) and precomputed option maps (`spanStartedOpts`, `spanLiveOpts`) for all attribute combinations.
- **Dependencies:**
  - OTel API/SDK metric packages, trace API (`trace.SpanContext`, `trace.Span`), semantic conversion helpers (`otelconv`), observability gate.
- **Integration role:** Hooks into tracer lifecycle to emit normalized dimensions:
  - Parent origin: none/local/remote.
  - Sampling result: drop/record_only/record_and_sample.
  - Live count partitioned by sampled vs not sampled.
- **Risks/edge cases:**
  - `SpanStarted` sampling classification uses `span.IsRecording()` and `span.SpanContext().IsSampled()`, so mapping assumes these reflect final start-time decision.
  - If instruments are disabled (`instrument.Enabled(ctx)==false`), events are skipped; expected but can surprise during partial pipeline disablement.
  - Precomputed map lookups rely on exhaustive key sets; current definitions are complete for present states.
- **Study notes:** Strong low-overhead design: precomputed `metric.AddOption` sets avoid per-call attribute construction in hot start/end paths; clear dimensional taxonomy for backend analysis.

