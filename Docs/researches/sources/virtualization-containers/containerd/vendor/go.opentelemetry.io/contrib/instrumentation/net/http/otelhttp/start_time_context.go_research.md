# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/start_time_context.go

Source group: `group-029045-fb61c33f9819`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/LICENSE`

- Purpose: Defines redistribution and contribution terms for vendored `otelhttp` code.
- Important symbols/configuration: Apache License 2.0 terms (copyright/patent grant, redistribution conditions, NOTICE handling, warranty disclaimer, liability limitation) plus an additional Go Authors BSD-style notice block.
- Dependencies: Legal/compliance dependency, not runtime code.
- Integration role: Governs how containerd can vendor, modify, and redistribute this instrumentation package.
- Risks:
  - Missing license/notice propagation in downstream binaries or source distributions can create compliance issues.
  - Mixed license notices require careful attribution tracking.
- Study notes:
  - Pay attention to Apache §4 redistribution conditions and NOTICE requirements.
  - Extra Go Authors clause means attribution checks should include both sections.

---

### FILE: `.../otelhttp/common.go`

- Purpose: Shared primitives for instrumentation (attribute keys, filter type, tracer construction helper).
- Important symbols/configuration:
  - `ReadBytesKey`, `ReadErrorKey`, `WroteBytesKey`, `WriteErrorKey`.
  - `type Filter func(*http.Request) bool`.
  - `newTracer(tp)` binds tracer to `ScopeName` + `Version`.
- Dependencies: `net/http`, OTel `attribute`, OTel `trace`.
- Integration role: Used by handler/transport paths to standardize telemetry key names and tracer identity.
- Risks:
  - Attribute key names are stability-sensitive for dashboards/queries.
  - Misunderstood `Filter` semantics can silently disable tracing.
- Study notes:
  - `newTracer` centralizes instrumentation scope metadata; version drift here affects telemetry attribution.

---

### FILE: `.../otelhttp/config.go`

- Purpose: Option pattern and default configuration assembly for both HTTP server middleware and client transport instrumentation.
- Important symbols/configuration:
  - `config` fields: tracer/meter providers, propagators, span options, filters, public endpoint behavior, message events, span naming, client trace hook, deprecated metric attribute function.
  - `newConfig(opts...)` defaults to global propagator + global meter provider; conditionally sets `Tracer`; always initializes `Meter` with scope/version.
  - Option constructors: `WithTracerProvider`, `WithMeterProvider`, `WithPublicEndpointFn`, `WithPropagators`, `WithSpanOptions`, `WithFilter`, `WithMessageEvents`, `WithSpanNameFormatter`, `WithClientTrace`, `WithServerName`, deprecated `WithMetricAttributesFn`.
- Dependencies: `context`, `net/http`, `httptrace`, OTel core (`otel`, `trace`, `metric`, `propagation`, `attribute`).
- Integration role: Single configuration contract consumed by `handler.go` and `transport.go`.
- Risks:
  - Subtle default behavior: `Tracer` may remain nil until runtime fallback.
  - Deprecated `WithMetricAttributesFn` may be removed; migrations should prefer `Labeler`.
  - Expensive filter/name formatter functions can add hot-path overhead.
- Study notes:
  - `WithPublicEndpointFn` changes parent/child relationship to new-root + optional link, which affects trace topology interpretation.

---

### FILE: `.../otelhttp/doc.go`

- Purpose: Package-level documentation and import path declaration for `otelhttp`.
- Important symbols/configuration: Package comment only.
- Dependencies: None beyond Go doc tooling.
- Integration role: Describes intended use: wrapping handlers to add tracing.
- Risks: Minimal runtime risk; docs are terse and may omit deeper behavior assumptions.
- Study notes: Treat as entry-point orientation, not authoritative behavior spec.

---

### FILE: `.../otelhttp/handler.go`

- Purpose: Server-side HTTP middleware that creates server spans and emits HTTP metrics.
- Important symbols/configuration:
  - `middleware` struct carries operation name, tracer/propagator/options, filters, event flags, label/metric hooks, semantic-convention helper.
  - `NewHandler` / `NewMiddleware` establish defaults: server span kind and default span name formatter.
  - `serveHTTP` flow:
    - apply filters (skip instrumentation if any false),
    - extract incoming context via propagators,
    - build span options from request semconv attrs + configured options,
    - public endpoint mode can force new root and add link to remote parent,
    - tracer fallback from request span provider or global provider,
    - optional start-time override from context,
    - body/response wrappers for bytes/error accounting and optional read/write events,
    - context labeler propagation,
    - span rename with `r.Pattern` when available,
    - status/attributes/metrics recording at end.
- Dependencies:
  - External: `github.com/felixge/httpsnoop`.
  - OTel APIs and internal helpers: `internal/request`, `internal/semconv`, labeler/start-time helpers.
- Integration role:
  - Primary inbound instrumentation layer for `net/http` servers.
  - Bridges trace context extraction, semantic attrs, and metric emission.
- Risks:
  - Middleware ordering affects `r.Pattern` availability and final span naming.
  - Filters can unintentionally drop observability.
  - Wrapping request/response objects can interact with nonstandard handlers if assumptions are broken.
  - Deprecated metric attribute path still supported, creating future upgrade debt.
- Study notes:
  - `httpsnoop.Wrap` preserves extra `ResponseWriter` interfaces while intercepting core methods.
  - Metrics include labeler attributes + optional request-derived attributes.

---

### FILE: `.../otelhttp/labeler.go`

- Purpose: Context-carried mutable attribute collector for adding custom metric dimensions during request handling.
- Important symbols/configuration:
  - `Labeler` with mutex-protected slice and methods `Add`, `Get` (copy-on-read).
  - `ContextWithLabeler` and `LabelerFromContext`.
- Dependencies: `context`, `sync`, OTel `attribute`.
- Integration role:
  - Used by handler/transport instrumentation to merge user-added attributes into emitted metrics.
- Risks:
  - If a labeler is not inserted into context used by instrumentation, added attributes may be dropped (`LabelerFromContext` returns detached new instance when missing).
  - Unbounded attribute accumulation can increase cardinality and metric cost.
- Study notes:
  - Thread-safe design supports concurrent additions within request lifecycle.
  - Context key type is unexported, preventing accidental collisions.

---

### FILE: `.../otelhttp/start_time_context.go`

- Purpose: Allows callers to inject an explicit request start time into context for span timestamp and duration metric calculation.
- Important symbols/configuration:
  - `ContextWithStartTime(parent, time.Time)`.
  - `StartTimeFromContext(ctx) time.Time` (zero value if absent).
- Dependencies: `context`, `time`.
- Integration role:
  - Consumed in `handler.go` to backdate span start and duration baseline.
- Risks:
  - Incorrect injected time skews latency metrics and trace timing.
  - Comment mentions “labeller” (typo/copy artifact), indicating doc quality issue but not runtime impact.
- Study notes:
  - Only one start time can be stored (later writes override prior context value).

---

### FILE: `.../otelhttp/transport.go`

- Purpose: Client-side `http.RoundTripper` instrumentation for outbound HTTP spans and metrics.
- Important symbols/configuration:
  - `Transport` struct wraps base round tripper plus tracer/propagator/options/filter/client trace hooks and semconv helper.
  - `NewTransport` defaults: client span kind + `"HTTP <METHOD>"` span naming.
  - `RoundTrip` flow:
    - filter gate,
    - tracer fallback,
    - start span,
    - optional `httptrace.ClientTrace` injection,
    - ensure labeler in context,
    - clone request before mutation,
    - wrap request body and `GetBody` for request-size accounting across retries,
    - inject propagation headers,
    - execute base round tripper,
    - always record metrics (including error path),
    - on error: set `error.type` attr + error status + end span,
    - on success: wrap response body so span ends on EOF/close; set response attrs/status.
  - `wrappedBody`:
    - tracks bytes read atomically,
    - records error status on read/write failures,
    - ensures byte recording occurs once via `atomic.Bool`,
    - ends span on EOF or close.
- Dependencies:
  - Go stdlib HTTP/trace/atomic/time/io.
  - OTel core, OTel semconv v1.40.0.
  - Internal wrappers/helpers: `internal/request`, `internal/semconv`.
- Integration role:
  - Drop-in transport wrapper for instrumented outbound calls from containerd components using `net/http`.
- Risks:
  - Spans remain open until response body close/EOF; callers that leak bodies cause delayed/never-ended spans.
  - Custom transports with unusual retry/body semantics may affect request-size accounting.
  - Attribute cardinality risk if custom metric attributes are high-cardinality.
- Study notes:
  - Request cloning respects RoundTripper contract (no mutation of original request).
  - Body wrapper preserves `io.ReadWriteCloser` behavior for protocol switch responses.

---

### FILE: `.../otelhttp/version.go`

- Purpose: Declares instrumentation library version constant.
- Important symbols/configuration: `const Version = "0.68.0"`.
- Dependencies: None.
- Integration role:
  - Used in tracer/meter instrumentation metadata for scope version tagging.
- Risks:
  - Version mismatch with vendored package contents can mislead observability and dependency audits.
- Study notes:
  - Correlate with upstream contrib release when diagnosing behavior differences.

