# Research: sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/start_time_context.go

Source group: `group-037437-007d91cd6e4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/LICENSE`
- **Purpose:** Declares redistribution/use terms for vendored `otelhttp` code (Apache-2.0) plus an additional BSD-style notice for Go Authors code.
- **Important legal configuration:**  
  - Apache-2.0 grants copyright/patent rights with conditions (retain license/notice, mark modifications).  
  - Patent grant terminates on patent litigation initiation.  
  - Warranty/liability disclaimers are explicit (`AS IS`).
- **Dependencies:** Legal dependency for compliance, not runtime.
- **Integration role:** Governs how this vendored subtree can be modified and redistributed inside this repository/project artifacts.
- **Risks:** Missing NOTICE/license propagation in binaries/images can create compliance exposure.
- **Study notes:** Track both Apache and embedded Go BSD-style obligations when packaging downstream.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/common.go`
- **Purpose:** Shared primitives for HTTP instrumentation.
- **Important symbols/config:**  
  - Attribute keys: `http.read_bytes`, `http.read_error`, `http.wrote_bytes`, `http.write_error`.  
  - `Filter` type (`func(*http.Request) bool`) controls trace inclusion.  
  - `newTracer(tp)` binds tracer to `ScopeName` + `Version`.
- **Dependencies:** `net/http`, OTel `attribute`, `trace`.
- **Integration role:** Base building blocks consumed by handler/transport and option plumbing.
- **Risks:** High-cardinality/error-string attributes can inflate telemetry cost if upstream wrappers use them aggressively.
- **Study notes:** These keys are package-level contract points for event/summary semantics.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/config.go`
- **Purpose:** Option/config system used by both server middleware and client transport instrumentation.
- **Important symbols/config:**  
  - `config` fields include tracer/meter providers, propagators, filters, span options, message events, span naming, public-endpoint behavior, client trace hook, metric attribute hook.  
  - `newConfig` defaults to global propagator + global meter provider; creates `Meter` always, `Tracer` only if provider explicitly set.  
  - Option constructors: `WithTracerProvider`, `WithMeterProvider`, `WithPublicEndpointFn`, `WithPropagators`, `WithSpanOptions`, `WithFilter`, `WithMessageEvents`, `WithSpanNameFormatter`, `WithClientTrace`, `WithServerName`, deprecated `WithMetricAttributesFn`.
- **Dependencies:** `context`, `net/http`, `httptrace`, OTel core packages.
- **Integration role:** Central extension surface for caller customization without exposing internals.
- **Risks:**  
  - `WithMetricAttributesFn` deprecated; future removal risk.  
  - Expensive filters/formatters run per request and can add latency.
- **Study notes:** `PublicEndpointFn` is key for trust-boundary modeling (link vs child span).

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/doc.go`
- **Purpose:** Package-level docs; states `otelhttp` wraps handlers to add tracing.
- **Important symbols/config:** No executable symbols.
- **Dependencies:** None runtime.
- **Integration role:** Minimal API intent statement for package importers.
- **Risks:** Doc is brief; behavior details live in other files.
- **Study notes:** Treat as high-level entry point only.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/handler.go`
- **Purpose:** Server-side middleware/handler instrumentation (traces + metrics).
- **Important symbols/config:**  
  - `middleware` struct stores resolved runtime config.  
  - Constructors: `NewHandler`, `NewMiddleware`.  
  - `serveHTTP` flow: filter check → context extraction → span start options → optional public-endpoint root+link logic → body/response wrappers → invoke next handler → finalize span attrs/status + emit metrics.  
  - Uses `Labeler` and deprecated `metricAttributesFn` to enrich metric attributes.
- **Dependencies:** `httpsnoop`, OTel packages, internal `request` wrappers and `semconv`.
- **Integration role:** Core inbound HTTP instrumentation layer for `net/http` servers.
- **Risks:**  
  - Per-request wrappers/events/attrs add overhead.  
  - Span naming can change post-handler when `r.Pattern` appears (important for dashboards/aggregation).  
  - Public endpoint misconfiguration can break parent-child topology expectations.
- **Study notes:** `StartTimeFromContext` lets upstream layers backdate request start for more accurate latency accounting.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/labeler.go`
- **Purpose:** Context-carried mutable attribute collector for metric enrichment.
- **Important symbols/config:**  
  - `Labeler` with mutex-protected `Add`/`Get`.  
  - `ContextWithLabeler` and `LabelerFromContext`.
- **Dependencies:** `context`, `sync`, OTel `attribute`.
- **Integration role:** Enables application code/middleware to inject per-request metric labels consumed later by handler/transport metrics emission.
- **Risks:**  
  - Unbounded attribute additions may increase metric cardinality/cost.  
  - If caller uses returned fallback labeler without putting it in context, added attrs are dropped (documented behavior).
- **Study notes:** Thread-safe accumulation suggests expected multi-goroutine request handling cases.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/start_time_context.go`
- **Purpose:** Context helpers for overriding trace/metric start timestamp.
- **Important symbols/config:** `ContextWithStartTime`, `StartTimeFromContext`, private context key type.
- **Dependencies:** `context`, `time`.
- **Integration role:** Allows upstream components to preserve true request start across middleware boundaries.
- **Risks:** Incorrect or zero/invalid timestamps skew latency metrics and span timing.
- **Study notes:** Comment typo references “labeller”; function is about start time, not labels.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/transport.go`
- **Purpose:** Client-side `http.RoundTripper` instrumentation for outgoing requests.
- **Important symbols/config:**  
  - `Transport` struct + `NewTransport`.  
  - `RoundTrip` flow: filters → tracer resolution → span start → optional `httptrace` injection → request clone/body wrapping → context propagation headers → base roundtrip → metrics recording on both success/error → wrapped response body controls span end and read-byte accounting.  
  - `wrappedBody` tracks read/write errors, byte counts, and ensures one-time record via atomic CAS.
- **Dependencies:** `net/http`, `httptrace`, `io`, `sync/atomic`, OTel (`codes`, `semconv`), internal `request` and `semconv`.
- **Integration role:** Standard outbound instrumentation wrapper for any HTTP client stack using `RoundTripper`.
- **Risks:**  
  - Span end is tied to response body consumption/close; leaked/unclosed bodies produce long/open spans.  
  - Retry paths depend on `GetBody`; failures there drop request-size data.  
  - Added wrappers/atomics introduce some overhead on hot paths.
- **Study notes:** Correctly clones request to satisfy `RoundTripper` contract (avoids mutating original request).

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/version.go`
- **Purpose:** Declares instrumentation library version constant.
- **Important symbols/config:** `const Version = "0.68.0"`.
- **Dependencies:** None.
- **Integration role:** Used when creating tracer/meter instrumentation scope metadata.
- **Risks:** Version drift between vendored code and expectations can affect telemetry attribution/debugging.
- **Study notes:** Scope version tagging is important when comparing behavior across upgrades.

