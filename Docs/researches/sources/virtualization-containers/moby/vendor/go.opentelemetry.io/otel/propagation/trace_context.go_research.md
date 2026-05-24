# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/propagation/trace_context.go

Source group: `group-034183-dfcdbe109cb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/propagation/README.md`

- **Purpose**: Minimal package landing page for `go.opentelemetry.io/otel/propagation`.
- **Important symbols/config**: Only a `PkgGoDev` badge link; no behavioral content.
- **Dependencies**: External docs hosting (`pkg.go.dev`).
- **Integration role**: Discovery pointer for vendored package docs.
- **Risks**: No technical runtime risk; documentation is intentionally sparse.
- **Study notes**: Real implementation details are in `doc.go`, `propagation.go`, `trace_context.go`, and `baggage.go`.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/propagation/baggage.go`

- **Purpose**: Implements W3C Baggage propagation (`baggage` header) for inject/extract.
- **Important symbols/config**:
  - `type Baggage struct{}` implements `TextMapPropagator`.
  - `baggageHeader = "baggage"`.
  - `maxMembers = 64` (W3C limit enforcement during multi-value extraction).
  - `Inject`, `Extract`, `Fields`, plus `extractSingleBaggage` and `extractMultiBaggage`.
- **Dependencies**:
  - `go.opentelemetry.io/otel/baggage` for parsing/serialization/context storage.
  - `go.opentelemetry.io/otel/internal/errorhandler` for non-fatal parse/build errors.
  - `ValuesGetter` path enables multi-header support (e.g., HTTP repeated header fields).
- **Integration role**: Adds user-defined cross-service metadata into context; typically composed with trace context propagator.
- **Risks**:
  - Parse errors are logged/handled but not surfaced; bad input can silently degrade propagation.
  - Multi-header merge truncates at `maxMembers`; extra members are dropped.
  - Duplicate/conflicting members across repeated headers depend on `baggage.New(...)` behavior.
- **Study notes**:
  - Extract returns original parent context when parsed baggage is empty/invalid.
  - Injection skips writing header when baggage string is empty.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/propagation/doc.go`

- **Purpose**: Package-level documentation defining scope: OpenTelemetry context propagation, specifically W3C Trace Context and W3C Baggage.
- **Important symbols/config**: No code symbols beyond package doc block.
- **Dependencies**: References W3C specs via links.
- **Integration role**: Clarifies intended protocol standards for this package.
- **Risks**: None directly; serves as normative description only.
- **Study notes**: Confirms this package is the core boundary for extract/inject of cross-process context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/propagation/propagation.go`

- **Purpose**: Defines propagation abstractions and default carriers; provides composite propagator.
- **Important symbols/config**:
  - Interfaces: `TextMapCarrier`, `ValuesGetter`, `TextMapPropagator`.
  - Carriers: `MapCarrier` (in-memory map), `HeaderCarrier` (`http.Header` adapter with multi-value support).
  - Composition: `compositeTextMapPropagator`, `NewCompositeTextMapPropagator(...)`.
  - API compatibility warnings (“DO NOT CHANGE”) on interface methods.
- **Dependencies**:
  - `context` for propagation boundary.
  - `net/http` for header carrier adapter.
- **Integration role**:
  - Standard contract layer used by concrete propagators (trace context, baggage).
  - Composition enables ordered multi-concern propagation in one pass.
- **Risks**:
  - `Fields()` de-duplicates via map, so returned order is non-deterministic.
  - Composite execution order matters for side effects/overwrites during inject/extract.
  - Carriers are not synchronized; concurrent use requires external safety.
- **Study notes**:
  - `HeaderCarrier` supports both single (`Get`) and multi (`Values`) extraction paths.
  - Composition injects/extracts strictly in provided order.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/propagation/trace_context.go`

- **Purpose**: Implements W3C Trace Context propagation (`traceparent`, `tracestate`).
- **Important symbols/config**:
  - Constants: `supportedVersion=0`, `maxVersion=254`, `traceparentHeader`, `tracestateHeader`, `delimiter="-"`.
  - `type TraceContext struct{}` implements `TextMapPropagator`.
  - `Inject`: writes tracestate (if present) and traceparent.
  - `Extract`: parses traceparent/tracestate into remote `SpanContext`.
  - Helpers: `extractPart`, `upperHex`.
  - Flags restricted to `trace.FlagsSampled | trace.FlagsRandom`.
- **Dependencies**:
  - `go.opentelemetry.io/otel/trace` for span context types and tracestate parsing.
  - `encoding/hex`, `strings`, `fmt` for protocol serialization/parsing.
- **Integration role**: Primary distributed-tracing continuity mechanism across process boundaries.
- **Risks**:
  - Strict lowercase-hex requirement (`upperHex` rejects uppercase) may drop otherwise decodable input.
  - For version `0`, extra fields/reserved bits invalidate the header entirely.
  - Tracestate parse failure is ignored by design (spec compliance), potentially masking state corruption.
- **Study notes**:
  - Extraction returns original context if parsed span context is invalid.
  - Inject preallocates builder capacity and hex-encodes parts manually for tight formatting control.
  - Sets `Remote=true` on extracted span context to preserve upstream/downstream semantics.

