# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/internal/handler.go

Source group: `group-034139-91ab68fdc92e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/internal/handler.go`

- **Purpose**: Defines a package-level error hook (`Handle`) used by bridge internals to report conversion/usage errors.
- **Important symbols/configuration**:
  - `var Handle = otel.Handle`: defaults to OpenTelemetry global error handler; intentionally overridable in tests.
- **Dependencies**:
  - `go.opentelemetry.io/otel` for global error handling.
- **Integration role**:
  - Centralizes non-fatal error reporting from bridge code (notably tracer context/option conversion paths).
- **Risks**:
  - Global mutable variable can be replaced at runtime; careless test overrides can leak across tests or race in parallel tests.
- **Study notes**:
  - This is a classic test seam: low logic, high impact for observability of bridge failures.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/internal/span.go`

- **Purpose**: Implements an OpenCensus `SpanInterface` wrapper over an OpenTelemetry `trace.Span`, enabling OC callers to operate on OTEL spans.
- **Important symbols/configuration**:
  - `type Span struct { otelSpan trace.Span }`
  - `NewSpan(s trace.Span) *octrace.Span`
  - Event constants: `MessageSendEvent`, `MessageReceiveEvent`
  - Attribute keys: `UncompressedKey`, `CompressedKey`
  - `SetStatus` maps OC status to OTEL codes via `codes.Code(max(0, status.Code))`
  - `AddLink` drops OC `LinkType`; forces `TraceFlags: trace.FlagsSampled` for unknown sampling state.
- **Dependencies**:
  - OpenCensus: `go.opencensus.io/trace`
  - OpenTelemetry: `trace`, `codes`, `attribute`
  - Internal adapters: `oc2otel` (attrs, contexts), `otel2oc` (span context back-conversion)
  - `fmt` for formatted annotations.
- **Integration role**:
  - Core bridge layer translating OC span operations (`Annotate`, `AddAttributes`, links, status, message events) into OTEL span API calls.
- **Risks**:
  - Link conversion semantics change: OC `LinkType` is discarded.
  - Sampling assumption in links (`FlagsSampled`) may overstate provenance.
  - Message event methods ignore first parameter (message ID), so OC metadata is partially lost.
  - Status conversion depends on `max` behavior and numeric cast expectations.
- **Study notes**:
  - Good file to understand fidelity gaps between OC and OTEL models.
  - Most data mapping is delegated to `oc2otel` helpers; inspect those for exact attribute/context translation details.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/internal/tracer.go`

- **Purpose**: Implements an OpenCensus `Tracer` backed by an OpenTelemetry `trace.Tracer`.
- **Important symbols/configuration**:
  - `type Tracer struct { otelTracer trace.Tracer }`
  - `StartSpan`: converts OC `StartOption` via `oc2otel.StartOptions`; reports conversion errors through `Handle`; starts OTEL span and wraps with `NewSpan`.
  - `StartSpanWithRemoteParent`: clears local span (`ContextWithSpan(ctx, nil)`), sets remote parent context, then delegates to `StartSpan`.
  - `FromContext`: wraps `trace.SpanFromContext(ctx)`.
  - `NewContext`: only accepts spans created by this bridge (`*Span` via `s.Internal()`), else reports error and returns original context.
- **Dependencies**:
  - `context`, `fmt`
  - OpenCensus trace interfaces
  - OpenTelemetry trace context APIs
  - Internal `oc2otel` converters and package-level `Handle`.
- **Integration role**:
  - Entry point for OC instrumentation to create/propagate spans while executing on OTEL runtime.
  - Enforces bridge-owned span type for context injection to avoid mixing incompatible tracer internals.
- **Risks**:
  - If option conversion fails, span still starts (with partial/default options); failures are only surfaced via error handler.
  - `NewContext` silently degrades by returning parent context when given foreign span type; callers may miss propagation unless error handler is monitored.
- **Study notes**:
  - Context parenting behavior is explicit and important: remote-parent path deliberately removes any local span before setting remote context.

