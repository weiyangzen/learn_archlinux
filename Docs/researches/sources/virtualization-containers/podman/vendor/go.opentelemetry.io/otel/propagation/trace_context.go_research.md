# Research: sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/propagation/trace_context.go

Source group: `group-035548-0133e89fb137`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/propagation/README.md`

- **Purpose**: Minimal package landing page; points to Go package docs for `go.opentelemetry.io/otel/propagation`.
- **Important symbols/config**: None (badge/link only).
- **Dependencies**: External docs host (`pkg.go.dev`).
- **Integration role**: Documentation entrypoint for vendored package.
- **Risks**: No functional risk; doc drift possible if vendored code and upstream docs diverge.
- **Study notes**: Treat as metadata, not implementation guidance.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/propagation/baggage.go`

- **Purpose**: Implements W3C Baggage propagation via `TextMapPropagator`.
- **Important symbols/config**:
  - `Baggage` struct implements `Inject`, `Extract`, `Fields`.
  - `baggageHeader = "baggage"`.
  - `maxMembers = 64` matches W3C member limit.
  - `extractSingleBaggage` vs `extractMultiBaggage` (uses `ValuesGetter` when available).
- **Dependencies**:
  - `go.opentelemetry.io/otel/baggage` for parse/build/context attach.
  - `go.opentelemetry.io/otel/internal/errorhandler` for non-fatal parse/build errors.
  - `context`.
- **Integration role**: Used in incoming/outgoing request pipelines to carry user-defined cross-service metadata; can be composed with trace propagator.
- **Risks**:
  - Parse errors are swallowed after error-handler call; bad input may silently result in partial/empty baggage.
  - Multi-value merge truncates at 64 members; ordering affects which members survive.
  - Potential key collisions/override behavior depends on `baggage.New(...)` semantics when duplicate keys appear.
- **Study notes**:
  - Extraction is resilient-by-design (returns parent on empty/invalid).
  - Multi-header support is important for HTTP stacks that preserve repeated headers.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/propagation/doc.go`

- **Purpose**: Package-level documentation for OpenTelemetry propagators in this module.
- **Important symbols/config**: Declares support intent for W3C Trace Context and W3C Baggage.
- **Dependencies**: Spec references only.
- **Integration role**: Defines expected scope/contract for package consumers.
- **Risks**: Comment-level only; implementation may evolve beyond what this short doc states.
- **Study notes**: Use as high-level orientation; verify behavior in `trace_context.go` and `baggage.go`.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/propagation/propagation.go`

- **Purpose**: Defines core propagation interfaces, carrier adapters, and composite propagator.
- **Important symbols/config**:
  - `TextMapCarrier` (`Get`, `Set`, `Keys`).
  - `ValuesGetter` for multi-value extraction.
  - `MapCarrier` (in-memory map adapter).
  - `HeaderCarrier` (adapts `http.Header`, including `Values` support).
  - `TextMapPropagator` (`Inject`, `Extract`, `Fields`).
  - `NewCompositeTextMapPropagator` with ordered inject/extract and de-duplicated fields.
- **Dependencies**: `context`, `net/http`.
- **Integration role**:
  - Foundation API used by specific propagators (`TraceContext`, `Baggage`).
  - `HeaderCarrier` is the main bridge to HTTP middleware/server/client stacks.
  - Composite enables combining trace + baggage propagation in one unit.
- **Risks**:
  - `Fields()` dedup uses map iteration, so field order is non-deterministic.
  - `MapCarrier` is not thread-safe by itself.
  - Comments warn interface changes are major-version-breaking; downstream compatibility is strict.
- **Study notes**:
  - Extract order in composite can matter if propagators mutate/consume overlapping context data.
  - `ValuesGetter` opt-in is key for correct repeated-header behavior.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/propagation/trace_context.go`

- **Purpose**: Implements W3C Trace Context (`traceparent`/`tracestate`) propagation.
- **Important symbols/config**:
  - Headers: `traceparentHeader = "traceparent"`, `tracestateHeader = "tracestate"`.
  - Version bounds: `supportedVersion = 0`, `maxVersion = 254`.
  - `Inject`: writes `tracestate` (if present) and normalized `traceparent`.
  - Flag masking preserves only `FlagsSampled` and `FlagsRandom`.
  - `Extract`: strict `traceparent` parser via `extractPart`; sets remote span context.
  - `upperHex` rejects uppercase hex to enforce lowercase requirement.
- **Dependencies**:
  - `go.opentelemetry.io/otel/trace` for IDs, span context, tracestate parsing.
  - `encoding/hex`, `strings`, `fmt`, `context`.
- **Integration role**:
  - Primary distributed tracing continuity mechanism across process boundaries.
  - Produces `trace.ContextWithRemoteSpanContext(...)` for downstream span parentage.
- **Risks**:
  - Strict parser rejects malformed or uppercase `traceparent`; interoperability issues possible with non-compliant upstreams.
  - Invalid `tracestate` is ignored by design (spec-compliant), which may hide vendor-state issues.
  - For version `0`, extra fields/reserved bits invalidate context; can drop trace continuity if upstream is non-compliant.
- **Study notes**:
  - Parsing mutates a working header string stepwise (`extractPart` + `strings.Cut`), making format assumptions explicit.
  - `Inject` uses pre-sized buffers/builders to reduce allocations in hot paths.

