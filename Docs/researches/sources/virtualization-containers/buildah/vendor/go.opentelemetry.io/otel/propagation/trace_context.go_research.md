# Research: sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/propagation/trace_context.go

Source group: `group-027881-31d0d17f5f55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/propagation/README.md`
- **Purpose**: Minimal package entrypoint; mainly links to Go package docs.
- **Important symbols/config**: None (badge + title only).
- **Dependencies**: External docs at `pkg.go.dev`.
- **Integration role**: Acts as lightweight pointer for vendored package consumers.
- **Risks**: No behavioral risk; documentation here is intentionally incomplete.
- **Study notes**: Real implementation details are in `propagation.go`, `trace_context.go`, `baggage.go`.

---

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/propagation/baggage.go`
- **Purpose**: Implements W3C Baggage propagation (`baggage` HTTP header) for context inject/extract.
- **Important symbols/config**:
  - `Baggage` type implements `TextMapPropagator`.
  - Constants: `baggageHeader = "baggage"`, `maxMembers = 64` (W3C limit).
  - `Inject`: serializes `baggage.FromContext(ctx).String()`.
  - `Extract`: chooses single-value or multi-value extraction based on `ValuesGetter`.
  - `extractMultiBaggage`: merges parsed members across repeated headers, caps at `maxMembers`.
- **Dependencies**:
  - `go.opentelemetry.io/otel/baggage` for parse/build/context attach.
  - `go.opentelemetry.io/otel/internal/errorhandler` for parse/build errors.
- **Integration role**: Supplies baggage propagation in middleware/transports; intended to compose with trace propagation.
- **Risks**:
  - Parse failures are reported to error handler but mostly non-fatal (silent drop behavior possible).
  - Merge behavior may truncate beyond 64 members.
  - Header collisions/duplication can alter effective baggage content.
- **Study notes**:
  - Multi-header support is explicit via `ValuesGetter` (not just `Get`).
  - Invalid baggage does not poison context; function returns parent when empty/invalid.

---

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/propagation/doc.go`
- **Purpose**: Package-level docs for OpenTelemetry context propagation scope.
- **Important symbols/config**: Declares package intent: W3C Trace Context + W3C Baggage.
- **Dependencies**: Specification links only; no runtime code.
- **Integration role**: Canonical package description for tooling/docs.
- **Risks**: None in runtime terms.
- **Study notes**: Confirms this package is the propagation boundary, not trace recording/export.

---

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/propagation/propagation.go`
- **Purpose**: Defines core propagation interfaces and standard carrier adapters.
- **Important symbols/config**:
  - `TextMapCarrier`: `Get/Set/Keys`.
  - `ValuesGetter`: optional multi-value lookup (`Values(key)`).
  - `MapCarrier`: in-memory map adapter.
  - `HeaderCarrier`: `http.Header` adapter implementing both `TextMapCarrier` and `ValuesGetter`.
  - `TextMapPropagator`: `Inject/Extract/Fields`.
  - `NewCompositeTextMapPropagator`: ordered composition + field de-duplication.
- **Dependencies**: `context`, `net/http`.
- **Integration role**:
  - Abstraction layer used by concrete propagators (`TraceContext`, `Baggage`).
  - Composite propagator is the main integration pattern for cross-cutting context concerns.
- **Risks**:
  - `Fields()` order from map de-dup is non-deterministic.
  - Composite execution is order-sensitive for `Inject/Extract`; caller-provided order matters.
- **Study notes**:
  - `HeaderCarrier.Values` enables better handling of repeated headers than single `Get`.
  - Backward-compatibility warnings in comments indicate these interfaces are API-stable contracts.

---

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/propagation/trace_context.go`
- **Purpose**: Implements W3C Trace Context propagation via `traceparent` and `tracestate`.
- **Important symbols/config**:
  - `TraceContext` type implements `TextMapPropagator`.
  - Constants: `supportedVersion=0`, `maxVersion=254`, headers `traceparent`/`tracestate`, delimiter `-`.
  - `Inject`:
    - Extracts `SpanContext` from context.
    - Writes `tracestate` if present.
    - Writes `traceparent` with version, trace ID, span ID, filtered flags.
    - Preserves only `FlagsSampled` and `FlagsRandom`.
  - `Extract`/`extract`:
    - Strict parse of version/IDs/flags from `traceparent`.
    - Rejects uppercase hex explicitly (`upperHex`).
    - For version 0, rejects extra fields/reserved flag bits.
    - Parses `tracestate` best-effort (failure must not invalidate `traceparent`).
    - Marks extracted span context as remote.
  - Helper: `extractPart` does segment parsing + length + lowercase-hex validation.
- **Dependencies**: `go.opentelemetry.io/otel/trace`, plus stdlib `encoding/hex`, `strings`, `fmt`, `context`.
- **Integration role**: Primary trace continuity mechanism across process boundaries; foundational for distributed tracing correctness.
- **Risks**:
  - Strict lowercase-hex validation can drop non-compliant upstream headers.
  - Any malformed `traceparent` results in empty span context (trace break for that hop).
  - Unknown/extra flags are masked out, potentially discarding vendor-specific bits.
- **Study notes**:
  - Implementation follows W3C behavior: `traceparent` validity is decisive; `tracestate` parse errors are non-fatal.
  - Parsing mutates the header string progressively; easier to reason about segment-by-segment validation.

