# Research: sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/propagation/trace_context.go

Source group: `group-037452-8ca571a8eeae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/propagation/README.md`
- **Purpose:** Minimal package entry page; primarily points to Go package docs.
- **Important symbols/config:** None.
- **Dependencies:** External badge link to `pkg.go.dev`.
- **Integration role:** Documentation surface only; no runtime behavior.
- **Risks:** None in code path.
- **Study notes:** Real behavior is in `baggage.go`, `trace_context.go`, and `propagation.go`.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/propagation/baggage.go`
- **Purpose:** Implements W3C Baggage propagation (`baggage` header) for context inject/extract.
- **Important symbols/config:**
  - `Baggage` type implements `TextMapPropagator`.
  - Constants: `baggageHeader = "baggage"`, `maxMembers = 64` (W3C limit guard).
  - Paths: `Inject`, `Extract`, `extractSingleBaggage`, `extractMultiBaggage`, `Fields`.
- **Dependencies:** `context`, `go.opentelemetry.io/otel/baggage`, internal `errorhandler`.
- **Integration role:** Moves user-defined baggage across process boundaries via carriers; supports single-value and multi-value header forms when carrier supports `ValuesGetter`.
- **Risks:**
  - Parse/create errors are reported via global error handler but do not fail extraction.
  - Multi-header extraction silently truncates at `maxMembers`.
  - Duplicate/overlapping members across multiple header values rely on `baggage.New(...)` semantics.
- **Study notes:** Check global error handler wiring and how duplicate baggage keys are resolved in vendored `baggage` package.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/propagation/doc.go`
- **Purpose:** Package-level docs defining scope: W3C Trace Context + W3C Baggage propagators.
- **Important symbols/config:** Package import path declaration.
- **Dependencies:** Documentation references W3C specs.
- **Integration role:** Canonical package intent for users and generated docs.
- **Risks:** None runtime.
- **Study notes:** Confirms this package is transport-focused (inject/extract), not sampling/export logic.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/propagation/propagation.go`
- **Purpose:** Defines core propagation abstractions and common carriers.
- **Important symbols/config:**
  - Interfaces: `TextMapCarrier`, `ValuesGetter`, `TextMapPropagator`.
  - Carriers: `MapCarrier` (in-memory map), `HeaderCarrier` (`http.Header` adapter).
  - Composition: `compositeTextMapPropagator`, `NewCompositeTextMapPropagator`.
- **Dependencies:** `context`, `net/http`.
- **Integration role:** Foundation layer used by concrete propagators (trace context, baggage) and by instrumentation middleware.
- **Risks:**
  - `Fields()` de-dup uses map iteration, so returned key order is non-deterministic.
  - `HeaderCarrier.Set` overwrites existing values (vs `Add`), which may matter for multi-value header scenarios.
  - `MapCarrier.Keys()` order is non-deterministic.
- **Study notes:** Extraction is intentionally sequential in composite propagator; ordering can affect overwrite behavior when multiple propagators target same context area.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/propagation/trace_context.go`
- **Purpose:** Implements W3C Trace Context propagation for `traceparent` and `tracestate`.
- **Important symbols/config:**
  - `TraceContext` type implements `TextMapPropagator`.
  - Constants: `supportedVersion=0`, `maxVersion=254`, header names, delimiter `-`.
  - Inject path preserves only `TraceFlags` bits: `FlagsSampled` and `FlagsRandom`.
  - Extract path parses fixed parts and validates version/flags/format.
  - Helpers: `upperHex`, `extractPart`.
- **Dependencies:** `context`, `encoding/hex`, `fmt`, `strings`, `go.opentelemetry.io/otel/trace`.
- **Integration role:** Preserves distributed trace continuity across service boundaries; sets remote span context in extracted context.
- **Risks:**
  - Strict lowercase hex requirement rejects uppercase hex input.
  - For version `00`, extra fields or reserved flags invalidate context (spec-compliant but strict).
  - `tracestate` parse errors are ignored by design; may hide malformed vendor state while still accepting `traceparent`.
- **Study notes:** `Extract` returns original context on invalid input (fail-open behavior for app flow, fail-closed for tracing data). Composite usage order with baggage can matter for downstream middleware expectations.

