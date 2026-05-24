# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/multi_span_exporter.go

Source group: `group-033701-d7136197dbda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/grpcstats.go`

**Purpose**
- Wraps OpenTelemetry gRPC stats handlers with a lightweight RPC filter to suppress tracing for specific internal/noisy endpoints.

**Important symbols / configuration**
- `ServerStatsHandler(opts ...otelgrpc.Option)` / `ClientStatsHandler(...)`: construct OTEL handlers and wrap in `statsFilter`.
- `statsFilter`: delegates to `inner stats.Handler` unless `filter(*stats.RPCTagInfo)` matches.
- `filterContextKey`: context marker set in `TagRPC`, checked in `HandleRPC`.
- `defaultStatsFilter`: filters methods ending with:
  - `opentelemetry.proto.collector.trace.v1.TraceService/Export`
  - `Health/Check`

**Dependencies**
- `go.opentelemetry.io/contrib/.../otelgrpc`
- `google.golang.org/grpc/stats`
- `context`, `strings`

**Integration role**
- Prevents self-observability loops (trace exporter RPCs creating more traces) and reduces health-check trace noise for both gRPC server and client paths.

**Risks**
- Suffix matching is brittle: method naming/package changes can silently bypass filtering.
- Coarse filtering may hide useful diagnostics for filtered endpoints when needed.

**Study notes**
- Filter decision occurs at `TagRPC`; skipped RPCs are dropped later in `HandleRPC` via context sentinel.
- Conn-level callbacks (`TagConn`/`HandleConn`) are always delegated.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/multi_span_exporter.go`

**Purpose**
- Fan-out span export/shutdown calls to multiple OTEL `SpanExporter` implementations.

**Important symbols / configuration**
- `type MultiSpanExporter []sdktrace.SpanExporter`
- `ExportSpans(ctx, spans)`: iterates all exporters, aggregates errors with `errors.Join`.
- `Shutdown(ctx)`: same aggregation pattern for shutdown.

**Dependencies**
- `go.opentelemetry.io/otel/sdk/trace`
- stdlib `errors` (aliased `stderrors`) for `Join`
- `context`

**Integration role**
- Enables simultaneous export to multiple backends/sinks from one tracer pipeline.

**Risks**
- Sequential export means one slow exporter delays others.
- No short-circuiting/circuit-breaker; repeated failing exporters continue being called.

**Study notes**
- Empty error list yields `nil` from `errors.Join`, so success path is clean.
- Error aggregation preserves multi-backend failure visibility.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/multispan.go`

**Purpose**
- Minimal placeholder for “shared tracing” across multiple spans, currently selecting only one span.

**Important symbols / configuration**
- `type MultiSpan struct { trace.Span }`
- `NewMultiSpan() *MultiSpan`
- `Add(s trace.Span)`: sets `ms.Span` only if currently `nil` (“first wins”).
- Inline TODO explicitly states temporary/limited behavior.

**Dependencies**
- `go.opentelemetry.io/otel/trace`

**Integration role**
- Provides a single object that can receive candidate spans from multiple sources, but currently behaves as a first-span latch.

**Risks**
- Name suggests multiplexing, but implementation does not forward operations to multiple spans.
- Ordering-sensitive behavior can produce unexpected parent/span selection.

**Study notes**
- This is effectively a compatibility shim, not a true composite span implementation.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/tracing.go`

**Purpose**
- Core tracing helpers for span lifecycle, error recording, context propagation, and HTTP client transport instrumentation.

**Important symbols / configuration**
- `StartSpan(ctx, operationName, opts...)`:
  - Uses noop tracer unless parent span context is valid.
  - If valid parent exists, uses parent’s tracer provider.
  - Adds `span` field into BuildKit logger context (`bklog.WithLogger`).
- `FinishWithError(span, err)`:
  - `RecordError`, optional stacktrace attribute, `SetStatus(codes.Error, err.Error())`, then `End()`.
- `hasStacktrace(err)`:
  - Detects stack support via BuildKit stack type or `pkg/errors` stack trace.
- `exceptionStacktraceKey = "exception.stacktrace"`:
  - Semantic-convention key used when stack trace is available.
- `ContextWithSpanFromContext(ctx, ctx2)`:
  - Copies span from `ctx2` only if `ctx` lacks a valid span.
- HTTP instrumentation:
  - `DefaultTransport = NewTransport(http.DefaultTransport)`
  - `DefaultClient` uses that transport.
  - `NewTransport(rt)` configures `otelhttp.NewTransport` with:
    - composite propagator: `TraceContext` + `Baggage`
    - `otelhttptrace.NewClientTrace(...WithoutSubSpans())`

**Dependencies**
- BuildKit internals: `bklog`, `stack`
- OTEL APIs: trace, propagation, otelhttp, otelhttptrace, attributes/codes
- `github.com/pkg/errors`
- stdlib HTTP + `httptrace`

**Integration role**
- Standardizes tracing behavior across BuildKit components:
  - safe no-op when no active trace
  - consistent error/stack recording
  - outgoing HTTP propagation and client-side trace hooks

**Risks**
- `StartSpan` silently no-ops without valid parent; spans are not created unless upstream context is instrumented.
- `fmt.Sprintf("%+v", stack.Formatter(err))` may be expensive for deep stack traces.
- `WithoutSubSpans()` reduces granularity of HTTP client internals by design.

**Study notes**
- `ContextWithSpanFromContext` is explicitly positioned as an alternative to copying full context cancellation behavior.
- Logging and tracing are coupled at span start via logger field injection.

