# Research: sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/start_time_context.go

Source group: `group-027866-e8b1ed1843ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/LICENSE`
- **Purpose:** Declares redistribution and usage terms for vendored `otelhttp` code.
- **Important terms/configuration:** Apache License 2.0 core terms (copyright/patent grants, redistribution conditions, NOTICE handling, warranty disclaimer, liability limits), plus an additional Go Authors BSD-style notice block.
- **Dependencies:** Legal dependency for compliant distribution; not a runtime/code dependency.
- **Integration role:** Governs how this vendored module can be modified and redistributed inside Buildah.
- **Risks:** Compliance risk if NOTICE/copyright/license text is omitted in binary/source redistribution.
- **Study notes:** Treat as dual-attribution obligations in one file; keep this text intact when updating vendor code.

### FILE: `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/common.go`
- **Purpose:** Shared primitives for HTTP instrumentation.
- **Important symbols/configuration:**
  - `ReadBytesKey`, `ReadErrorKey`, `WroteBytesKey`, `WriteErrorKey`: span attribute keys for body IO telemetry.
  - `Filter`: request predicate used to include/exclude tracing.
  - `newTracer(tp)`: creates tracer with `ScopeName` + `Version`.
- **Dependencies:** `net/http`, OTel `attribute`, `trace`.
- **Integration role:** Foundational helpers consumed by handler/transport/config.
- **Risks:** If attribute keys change, dashboards/queries may break.
- **Study notes:** `newTracer` centralizes instrumentation identity, so scope/version consistency is enforced here.

### FILE: `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/config.go`
- **Purpose:** Option system and runtime config assembly for both server middleware and client transport.
- **Important symbols/configuration:**
  - `config` struct carries tracer/meter providers, propagators, filters, span options, event toggles, naming hooks, metric attribute hook.
  - `newConfig`: defaults propagator/meter provider from global OTel; conditionally builds tracer; always builds meter with instrumentation version.
  - Option constructors: `WithTracerProvider`, `WithMeterProvider`, `WithPublicEndpointFn`, `WithPropagators`, `WithSpanOptions`, `WithFilter`, `WithMessageEvents`, `WithSpanNameFormatter`, `WithClientTrace`, `WithServerName`, deprecated `WithMetricAttributesFn`.
  - `Event` enum: `ReadEvents`, `WriteEvents`.
- **Dependencies:** `context`, `net/http`, `httptrace`, OTel API packages.
- **Integration role:** Single configuration entry point used by `NewMiddleware` and `NewTransport`.
- **Risks:** Global-provider fallback can surprise users in mixed-instrumentation apps; deprecated metric hook implies migration pressure to `Labeler`.
- **Study notes:** Public endpoint mode changes parent/child semantics to new-root + link behavior.

### FILE: `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/doc.go`
- **Purpose:** Package-level documentation.
- **Important symbols/configuration:** Declares package intent: wrap handlers to add tracing.
- **Dependencies:** None beyond Go doc system.
- **Integration role:** Canonical short description surfaced by `go doc`.
- **Risks:** Minimal; stale docs can mislead if behavior evolves.
- **Study notes:** Keep aligned with middleware + transport scope (traces and metrics, not only tracing).

### FILE: `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/handler.go`
- **Purpose:** Server-side HTTP middleware that creates spans and records HTTP metrics.
- **Important symbols/configuration:**
  - `middleware` struct holds operational config (tracer, propagators, filters, semconv adapter, label hooks).
  - `NewHandler`/`NewMiddleware`: entry points; default span kind server and default span name formatter.
  - `serveHTTP`: core flow:
    1. Apply filters.
    2. Extract remote context via propagator.
    3. Build span attrs/options; optionally treat as public endpoint (`WithNewRoot` + link remote span).
    4. Resolve tracer (configured, parent provider, or global).
    5. Honor `ContextWithStartTime`.
    6. Wrap request body and response writer for byte/error accounting and optional read/write events.
    7. Propagate labeler through context.
    8. Run next handler; rename span post-routing via `r.Pattern` if available.
    9. Set span status/attrs and record metrics.
- **Dependencies:** `httpsnoop`, OTel core APIs, internal `request` wrappers and `semconv` module.
- **Integration role:** Main inbound instrumentation path for `net/http` servers.
- **Risks:** 
  - Runtime overhead from wrappers/events on hot paths.
  - Custom filters/formatters/metric hooks can add latency.
  - Wrong public-endpoint policy can distort trace topology.
- **Study notes:** Not mutating `r.Body` when nil/`http.NoBody` is a deliberate identity-preservation detail.

### FILE: `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/labeler.go`
- **Purpose:** Thread-safe mechanism for adding custom metric attributes per request context.
- **Important symbols/configuration:**
  - `Labeler` with mutex-protected `Add` and copy-on-read `Get`.
  - `ContextWithLabeler`, `LabelerFromContext` for context injection/retrieval.
- **Dependencies:** `context`, `sync`, OTel `attribute`.
- **Integration role:** Extension point for application code to enrich metrics emitted by handler/transport.
- **Risks:** Unbounded attribute growth if misused; high-cardinality labels can blow up metric cost.
- **Study notes:** If not present in context, retrieval returns a usable but disconnected labeler unless reinjected.

### FILE: `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/start_time_context.go`
- **Purpose:** Allows caller-provided request start time to be used for traces/metrics.
- **Important symbols/configuration:**
  - `ContextWithStartTime`
  - `StartTimeFromContext`
- **Dependencies:** `context`, `time`.
- **Integration role:** Enables upstream timing alignment (e.g., when request processing began before middleware execution).
- **Risks:** Incorrect injected timestamps skew latency metrics and span timing.
- **Study notes:** Single-value context key; later injections overwrite earlier ones.

### FILE: `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/transport.go`
- **Purpose:** Client-side `http.RoundTripper` instrumentation for outbound traces and metrics.
- **Important symbols/configuration:**
  - `Transport` struct mirrors middleware config patterns for client use.
  - `NewTransport`: default base transport and client span-kind option.
  - `RoundTrip` flow:
    1. Apply filters.
    2. Resolve tracer.
    3. Start span; optionally install `httptrace.ClientTrace`.
    4. Ensure labeler in context.
    5. Clone request (avoid mutating original), wrap request body (including `GetBody` retries) for request-size accounting.
    6. Set request trace attrs and inject propagation headers.
    7. Execute underlying round trip.
    8. Record metrics regardless of success/failure.
    9. On error: set error attrs/status, end span.
    10. On success: wrap response body so span ends on EOF/close; set response attrs/status.
  - `wrappedBody`: atomic-safe one-time byte recording + span end behavior.
- **Dependencies:** `net/http`, `httptrace`, `sync/atomic`, OTel APIs, internal `request` and `semconv`.
- **Integration role:** Standard outbound instrumentation layer for HTTP clients.
- **Risks:**
  - If response body is never fully read/closed, span completion may be delayed.
  - Extra wrapping may affect performance-sensitive clients.
  - Custom attribute hooks can introduce high-cardinality metrics.
- **Study notes:** Careful retry handling via wrapped `GetBody` avoids misreporting request size on failed body regeneration.

### FILE: `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/version.go`
- **Purpose:** Declares instrumentation module version constant.
- **Important symbols/configuration:** `Version = "0.68.0"`.
- **Dependencies:** Referenced by tracer/meter initialization for instrumentation version tagging.
- **Integration role:** Ensures telemetry includes precise library version metadata.
- **Risks:** If vendor code is patched without version bump, provenance/debugging can be ambiguous.
- **Study notes:** Scope/version pairing (`ScopeName` + `Version`) is central to telemetry identity.

