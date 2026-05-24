# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/start_time_context.go

Source group: `group-034129-efe0e59f5e04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/LICENSE`
- **Purpose**: Declares redistribution and usage terms for this vendored `otelhttp` package.
- **Important terms/configuration**:
  - Includes full **Apache License 2.0** text (copyright + patent grant, NOTICE/attribution rules, warranty disclaimer).
  - Also includes a separate **Go Authors 3-clause BSD-style notice** block at the end.
- **Dependencies**: Legal dependency for compliant source/binary redistribution.
- **Integration role**: Governs how Moby can vendor, modify, and redistribute this subtree.
- **Risks**:
  - Missing NOTICE/license propagation in downstream distribution can create compliance issues.
  - Mixed-license text means packaging/release tooling must preserve both notice sets.
- **Study notes**: Treat as metadata, not runtime code; relevant for legal review and release automation.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/common.go`
- **Purpose**: Shared constants/types and tracer creation helper.
- **Important symbols/configuration**:
  - Attribute keys: `ReadBytesKey`, `ReadErrorKey`, `WroteBytesKey`, `WriteErrorKey`.
  - `Filter func(*http.Request) bool` controls per-request trace inclusion.
  - `newTracer(tp)` binds tracer to `ScopeName` + `Version`.
- **Dependencies**: `net/http`, OTel `attribute`, `trace`.
- **Integration role**: Core primitives consumed by both server middleware and client transport.
- **Risks**: Custom attribute keys (`http.read_bytes`, etc.) may not match all backend semantic conventions.
- **Study notes**: `newTracer` centralizes instrumentation identity; version/scope consistency comes from here.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/config.go`
- **Purpose**: Option-driven configuration model for handler and transport instrumentation.
- **Important symbols/configuration**:
  - `config` fields include tracer/meter providers, propagators, filters, span naming, message events, client trace hook, metric attribute hook.
  - `newConfig` defaults: global propagator + global meter provider; builds meter with `ScopeName`/`Version`; tracer only prebuilt when `TracerProvider` is set.
  - Options: `WithTracerProvider`, `WithMeterProvider`, `WithPublicEndpointFn`, `WithPropagators`, `WithSpanOptions`, `WithFilter`, `WithMessageEvents`, `WithSpanNameFormatter`, `WithClientTrace`, `WithServerName`, deprecated `WithMetricAttributesFn`.
- **Dependencies**: OTel API (`otel`, `trace`, `metric`, `propagation`, `attribute`), `httptrace`.
- **Integration role**: Shared constructor path that normalizes defaults across server/client wrappers.
- **Risks**:
  - `WithMetricAttributesFn` is deprecated; continued use increases migration debt.
  - Expensive filters/formatters run per request and can add latency.
- **Study notes**: Public endpoint mode switches parent/child relation to root+link behavior for inbound context.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/doc.go`
- **Purpose**: Package-level documentation stub.
- **Important symbols/configuration**: Declares package import path and high-level intent (wrap handlers for tracing).
- **Dependencies**: None beyond package declaration.
- **Integration role**: Entry-point docs for generated GoDoc.
- **Risks**: Minimal; docs are brief and omit metrics/client details.
- **Study notes**: Use alongside `handler.go` and `transport.go` for actual behavior.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/handler.go`
- **Purpose**: HTTP server middleware that creates spans, records HTTP metrics, and wraps body/response I/O.
- **Important symbols/configuration**:
  - `middleware` struct stores config (tracer, propagators, filters, span naming, events, server name, semconv helper).
  - `NewHandler` / `NewMiddleware` apply defaults: `SpanKindServer`, default span name formatter.
  - `serveHTTP` flow:
    - Applies `Filter`s.
    - Extracts inbound context via propagators.
    - Builds span attrs from `semconv.RequestTraceAttrs`.
    - Supports public-endpoint behavior (`WithNewRoot` + link remote span context).
    - Honors `StartTimeFromContext`.
    - Wraps request body (`request.NewBodyWrapper`) and response writer (`request.NewRespWriterWrapper` + `httpsnoop.Wrap`).
    - Optionally emits per-read/per-write span events.
    - Renames span with `r.Pattern` after mux routing.
    - Sets response trace attrs/status and records metrics via `semconv.RecordMetrics`.
  - `metricAttributesFromRequest` bridges deprecated metric attribute hook.
- **Dependencies**: `github.com/felixge/httpsnoop`, OTel APIs, internal `request` and `semconv` packages, `net/http`.
- **Integration role**: Main server-side observability hook for inbound HTTP in instrumented services.
- **Risks**:
  - Filters and custom attribute funcs execute on hot path.
  - Span name can change post-routing (`r.Pattern`), which may affect cardinality expectations.
  - Body/response wrapping can interact with unusual `http.ResponseWriter` implementations.
- **Study notes**: Key extension points are filters, span name formatter, labeler context, and public-endpoint link semantics.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/labeler.go`
- **Purpose**: Context-carried mutable attribute collector for request-scoped metric labels.
- **Important symbols/configuration**:
  - `Labeler` with mutex-protected `attributes`.
  - `Add` appends attributes; `Get` returns a defensive copy.
  - `ContextWithLabeler` / `LabelerFromContext` for context injection/extraction.
- **Dependencies**: `context`, `sync`, OTel `attribute`.
- **Integration role**: Allows application/middleware code to add custom metric attributes consumed later in handler/transport metric recording.
- **Risks**:
  - If a new `Labeler` is used but not reinserted into context when absent, added labels are dropped (API warns about this).
  - Unbounded `Add` usage can grow per-request memory.
- **Study notes**: Thread-safe by mutex; intended for concurrent handler code paths.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/start_time_context.go`
- **Purpose**: Context utility for overriding request start time used by traces/metrics.
- **Important symbols/configuration**:
  - `ContextWithStartTime(parent, time.Time)`.
  - `StartTimeFromContext(ctx) time.Time` (zero value if absent).
- **Dependencies**: `context`, `time`.
- **Integration role**: Lets upstream components set an earlier start timestamp (e.g., queued or pre-accept time) for more accurate latency accounting.
- **Risks**: Incorrect/non-monotonic injected times skew latency metrics and span timing.
- **Study notes**: Handler checks zero time and only overrides when explicitly set.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/transport.go`
- **Purpose**: Client-side `http.RoundTripper` instrumentation for outbound requests.
- **Important symbols/configuration**:
  - `Transport` wraps base `RoundTripper`; defaults to `http.DefaultTransport`.
  - `NewTransport` defaults: `SpanKindClient`, span name `HTTP <METHOD>`.
  - `RoundTrip` flow:
    - Applies filters.
    - Starts client span (tracer from config/context/global fallback).
    - Optional `httptrace.ClientTrace` injection.
    - Clones request and injects propagation headers.
    - Wraps request body (including `GetBody`) to measure request bytes read for retries.
    - Records metrics regardless of success/failure.
    - On error: sets `error.type`, span error status, ends span immediately.
    - On success: wraps response body with `wrappedBody`; span ends on EOF or `Close`.
  - `wrappedBody`:
    - Tracks bytes read via atomics.
    - Uses CAS (`atomic.Bool`) to record read-byte total exactly once.
    - Preserves `io.ReadWriteCloser` for protocol-switch bodies.
- **Dependencies**: OTel APIs, OTel semconv `v1.40.0` error attr, internal `request`/`semconv`, `httptrace`, `sync/atomic`.
- **Integration role**: Primary outbound HTTP telemetry bridge (context propagation + client spans + HTTP client metrics).
- **Risks**:
  - Span completion depends on body consumption/closure; leaked response bodies leak open spans.
  - Wrapping `GetBody`/body for retries is subtle; custom transports/body behaviors may expose edge cases.
  - Additional metric attributes can increase cardinality.
- **Study notes**: Critical behavior is deferred span end tied to response body lifecycle, not `RoundTrip` return.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/version.go`
- **Purpose**: Single source of instrumentation version string.
- **Important symbols/configuration**: `const Version = "0.68.0"`.
- **Dependencies**: None.
- **Integration role**: Used in tracer/meter instrumentation metadata for scope versioning.
- **Risks**: Version drift between vendored code and external expectations can complicate telemetry debugging.
- **Study notes**: Correlate with emitted instrumentation scope in backend when validating runtime behavior.

