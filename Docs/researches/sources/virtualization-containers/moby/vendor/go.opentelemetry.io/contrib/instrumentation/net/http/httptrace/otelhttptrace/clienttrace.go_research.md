# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace/clienttrace.go

Source group: `group-034127-90dad4c7266d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace/LICENSE`
- **Purpose:** Defines redistribution and usage terms for vendored `otelhttptrace` code.
- **Important terms/configuration:** Apache-2.0 core terms (copyright/patent grants, patent-termination on litigation, NOTICE/attribution requirements, warranty/liability disclaimers, trademark limits), plus an additional Go Authors BSD-3-Clause-style notice block.
- **Dependencies:** Legal dependency for compliance, not runtime code.
- **Integration role:** Governs how Moby can vendor, modify, and redistribute this instrumentation package.
- **Risks:** Compliance risk if redistributed without preserving license texts/notices or marking modifications; legal ambiguity risk if teams overlook the extra Go Authors notice.
- **Study notes:** Treat this directory as mixed-attribution Apache-2.0 + preserved third-party notice content; ensure SBOM/license scanning captures both.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace/api.go`
- **Purpose:** Minimal helper to attach OpenTelemetry HTTP client trace callbacks to a request context.
- **Important symbols/configuration:** `W3C(ctx, req)` calls `httptrace.WithClientTrace(ctx, NewClientTrace(ctx))`, then returns updated context and `req.WithContext(ctx)`.
- **Dependencies:** `context`, `net/http`, `net/http/httptrace`, and local `NewClientTrace`.
- **Integration role:** Entry-point convenience API for callers that want tracing with one call.
- **Risks:** If callers ignore returned request/context, instrumentation is silently not applied.
- **Study notes:** This function does not inject headers; propagation is handled separately (`Inject`).

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace/clienttrace.go`
- **Purpose:** Core implementation of `httptrace.ClientTrace` callbacks that emit OTel spans/events/attributes for DNS, connect, TLS, send/receive, headers, and informational responses.
- **Important symbols/configuration:** `ScopeName`; HTTP attribute keys; options `WithoutSubSpans`, `WithRedactedHeaders`, `WithoutHeaders`, `WithInsecureHeaders`, `WithTracerProvider`; constructor `NewClientTrace`; lifecycle methods `start/end`; helpers `getParentContext`, `span`, `sliceToString`, `sm2s`.
- **Dependencies:** OTel (`otel`, `attribute`, `codes`, `trace`), Go `httptrace`, `tls`, `textproto`, sync primitives, and internal semantic conventions `internal/semconv`.
- **Integration role:** Bridges low-level `net/http/httptrace` events into telemetry, using either sub-spans (default) or events on a root span.
- **Risks:** Potential sensitive-data exposure with `WithInsecureHeaders`; ordering edge-cases handled via reverse start/end logic are complex and could be brittle; attribute serialization for MIME headers uses map iteration (`sm2s`), so output order is non-deterministic; span lifecycle depends on callback sequencing.
- **Study notes:** The `activeHooks` map + mutex is the state machine; `hookMap/parentHook` enforce parent-child relation under `http.getconn`; defaults intentionally redact auth/cookie headers.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace/httptrace.go`
- **Purpose:** Context propagation helpers for extracting/injecting tracing metadata to/from HTTP headers.
- **Important symbols/configuration:** `Option`/`WithPropagators`; `Extract(ctx, req, opts...)` returns computed request attrs + baggage + `SpanContext`; `Inject(ctx, req, opts...)` writes propagation headers.
- **Dependencies:** OTel propagation/baggage/trace/attribute APIs, `net/http`, and internal `semconv`.
- **Integration role:** Complements callback tracing by handling wire propagation and generating server-side-style semantic attributes from request metadata.
- **Risks:** Uses global propagator by default, so behavior can vary with process-wide config; `Extract` hardcodes network transport `"tcp"` and uses `ContentLength` as read-bytes input, which may be imprecise for some transports/body patterns.
- **Study notes:** This file is propagation-focused and separate from callback span lifecycle in `clienttrace.go`.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace/version.go`
- **Purpose:** Defines instrumentation package version constant.
- **Important symbols/configuration:** `const Version = "0.68.0"`.
- **Dependencies:** None beyond package scope.
- **Integration role:** Used when creating tracer instrumentation metadata (`trace.WithInstrumentationVersion(Version)`).
- **Risks:** Version drift if vendored code is partially updated.
- **Study notes:** Good anchor for correlating behavior with upstream contrib release `0.68.0`.

