# Research: sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/start_time_context.go

Source group: `group-035533-1dc5f032a051`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/LICENSE`
- **Purpose**: Declares redistribution/usage terms for vendored `otelhttp` code.
- **Important symbols/configuration**: Apache License 2.0 terms (copyright, patent grant, redistribution conditions, warranty/liability disclaimers) plus an additional Go Authors BSD-style notice.
- **Dependencies**: Legal dependency for compliant redistribution; no runtime effect.
- **Integration role**: Governs how Podman can vendor, modify, and redistribute this instrumentation package.
- **Risks**: Compliance risk if NOTICE/license retention or modification notices are missed during redistribution.
- **Study notes**: Two license blocks coexist; downstream packaging should preserve both.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/common.go`
- **Purpose**: Shared primitives for HTTP instrumentation.
- **Important symbols/configuration**:
  - Attribute keys: `ReadBytesKey`, `ReadErrorKey`, `WroteBytesKey`, `WriteErrorKey`.
  - `Filter` type: request-level trace inclusion predicate.
  - `newTracer(tp)` builds tracer with `ScopeName` + `Version`.
- **Dependencies**: `net/http`, OTel `attribute`, `trace`.
- **Integration role**: Central constants/types used by handler and transport for trace event/attribute semantics.
- **Risks**: Attribute names are part of telemetry contract; changing them breaks downstream queries/dashboards.
- **Study notes**: `newTracer` ties instrumentation identity to scope/version for observability tooling.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/config.go`
- **Purpose**: Option-driven config system for server middleware and client transport instrumentation.
- **Important symbols/configuration**:
  - `config` fields: tracer/meter providers, propagators, filters, span options, span naming, client trace hook, public endpoint logic, metric attributes hook.
  - `newConfig` defaults: global propagator + global meter provider; conditional tracer initialization from provider; meter always created with scope/version.
  - Options: `WithTracerProvider`, `WithMeterProvider`, `WithPublicEndpointFn`, `WithPropagators`, `WithSpanOptions`, `WithFilter`, `WithMessageEvents`, `WithSpanNameFormatter`, `WithClientTrace`, `WithServerName`, deprecated `WithMetricAttributesFn`.
- **Dependencies**: `context`, `net/http`, `httptrace`, OTel APIs (`otel`, `trace`, `metric`, `propagation`, `attribute`).
- **Integration role**: Shared configuration surface consumed by `handler.go` and `transport.go`.
- **Risks**:
  - Misconfigured filters can silently disable tracing.
  - Deprecated metric hook may create upgrade debt.
  - Public endpoint mode changes parent/child relationship semantics.
- **Study notes**: Tracer can be lazily derived from current span/provider if not explicitly set elsewhere.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/doc.go`
- **Purpose**: Package-level docs and import path declaration.
- **Important symbols/configuration**: Declares package intent (wrapping handlers for tracing).
- **Dependencies**: None runtime.
- **Integration role**: Documentation only.
- **Risks**: None technical.
- **Study notes**: Confirms package scope: HTTP handler instrumentation entrypoints.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/handler.go`
- **Purpose**: Server-side middleware that creates spans, captures HTTP attrs/events, and records metrics.
- **Important symbols/configuration**:
  - `middleware` struct stores resolved config and semconv helper.
  - `NewHandler`/`NewMiddleware` constructors with defaults (`SpanKindServer`, default span name formatter).
  - `serveHTTP`: filter gate, context extraction, span options/linking for public endpoints, tracer selection fallback, start-time override, request/response wrappers, pattern-based span rename, status/byte/error attrs, metric recording.
  - Uses `Labeler` context attributes and optional request-derived metric attrs.
- **Dependencies**:
  - External: `github.com/felixge/httpsnoop`, OTel APIs.
  - Internal: `internal/request` wrappers, `internal/semconv` server conventions.
- **Integration role**: Primary inbound instrumentation path for HTTP servers.
- **Risks**:
  - Per-read/per-write events can be high-cardinality/noisy at scale.
  - Filter/public-endpoint logic directly affects trace topology.
  - Wrapping response/body layers may impact edge behavior if downstream depends on concrete types (mitigated via `httpsnoop` interface preservation).
- **Study notes**: `r.Pattern` rename support aligns span names with mux route templates after routing.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/labeler.go`
- **Purpose**: Context-carried collector for custom metric attributes.
- **Important symbols/configuration**:
  - `Labeler` with mutex-protected `Add` and copy-on-read `Get`.
  - `ContextWithLabeler` and `LabelerFromContext`.
- **Dependencies**: `context`, `sync`, OTel `attribute`.
- **Integration role**: Extension point for application code to enrich otelhttp metrics without mutating instrumentation internals.
- **Risks**:
  - If caller uses returned fallback labeler without inserting into context, added attrs are dropped (explicitly documented).
  - Unbounded attribute appends can increase metric cardinality/cost.
- **Study notes**: Thread-safe design supports concurrent handler activity.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/start_time_context.go`
- **Purpose**: Allows overriding request start timestamp via context.
- **Important symbols/configuration**:
  - `ContextWithStartTime`
  - `StartTimeFromContext`
- **Dependencies**: `context`, `time`.
- **Integration role**: Used by handler to backdate span timestamp and request-duration metric start.
- **Risks**: Incorrect injected times can skew latency metrics and trace chronology.
- **Study notes**: Single key overwrite semantics; later injection wins.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/transport.go`
- **Purpose**: Client-side `http.RoundTripper` wrapper for outbound tracing/metrics.
- **Important symbols/configuration**:
  - `Transport` struct and `NewTransport` (default base `http.DefaultTransport`; defaults `SpanKindClient`, method-based span name).
  - `RoundTrip`: filter gate, tracer fallback, span start, optional `httptrace`, context labeler, request clone, request-body wrapping (incl. `GetBody` retries), context propagation inject, metric recording for success/failure, error status tagging.
  - `wrappedBody` + `newWrappedBody`: delays span end until response body EOF/close; tracks read bytes with atomic fields and one-time recording.
- **Dependencies**:
  - Stdlib: `http`, `httptrace`, `io`, `sync/atomic`, `time`.
  - OTel: `trace`, `propagation`, `codes`, semconv error attr.
  - Internal: `internal/request`, `internal/semconv` client conventions.
- **Integration role**: Primary outbound instrumentation path for HTTP clients/transports.
- **Risks**:
  - If response body is never closed/read to EOF, span can remain open longer than intended.
  - Wrapping `GetBody`/request body interacts with retry behavior; errors intentionally zero request-size record.
  - Metric attribute expansion can raise cardinality.
- **Study notes**: Explicit request cloning honors RoundTripper contract (no mutation of original request).

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/version.go`
- **Purpose**: Declares instrumentation library version.
- **Important symbols/configuration**: `const Version = "0.68.0"`.
- **Dependencies**: None runtime.
- **Integration role**: Used in tracer/meter instrumentation metadata for scope versioning.
- **Risks**: Version drift against vendored code can mislabel telemetry provenance if manually edited.
- **Study notes**: Ties directly to `newTracer` and `newConfig` meter creation.

