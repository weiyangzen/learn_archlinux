# Research: sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/httpconv/metric.go

Source group: `group-037455-a6bc857d69a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/httpconv/metric.go`

### Purpose
Generated OpenTelemetry semantic-convention helper code for HTTP metrics (`semconv` v1.40.0).  
It wraps OTel metric instruments with strongly-typed constructors, required attributes, and optional attribute helpers so callers emit spec-aligned HTTP client/server telemetry.

### Important symbols / configuration
- Attribute enum-like types:
  - `ErrorTypeAttr` (`_OTHER` fallback)
  - `ConnectionStateAttr` (`active`, `idle`)
  - `RequestMethodAttr` (standard methods + `QUERY` + `_OTHER`)
  - `UserAgentSyntheticTypeAttr` (`bot`, `test`)
- Instrument wrappers (each exposes `Inst()`, `Name()`, `Unit()`, `Description()`):
  - Client:  
    `ClientActiveRequests`, `ClientConnectionDuration`, `ClientOpenConnections`, `ClientRequestBodySize`, `ClientRequestDuration`, `ClientResponseBodySize`
  - Server:  
    `ServerActiveRequests`, `ServerRequestBodySize`, `ServerRequestDuration`, `ServerResponseBodySize`
- Constructor pattern:
  - `New*` functions accept `metric.Meter` + options
  - If meter is `nil`, returns noop instrument (`go.opentelemetry.io/otel/metric/noop`) instead of failing
  - Default semantic description/unit options are appended
- Recording APIs:
  - `Add` / `Record` methods enforce required semantic attrs in arguments
  - `AddSet` / `RecordSet` allow direct `attribute.Set`
  - Optional attr helper methods (`AttrRoute`, `AttrResponseStatusCode`, etc.) provide canonical keys
- Perf-related internal config:
  - `sync.Pool` (`addOptPool`, `recOptPool`) reuses option slices to reduce allocations on hot paths

### Dependencies
- Stdlib: `context`, `sync`
- OTel packages:
  - `go.opentelemetry.io/otel/attribute`
  - `go.opentelemetry.io/otel/metric`
  - `go.opentelemetry.io/otel/metric/noop`

### Integration role
This file is vendored glue between HTTP instrumentation code and the OTel metric API.  
Callers use these typed wrappers to produce consistent metric names/units/attributes matching the semantic convention, improving cross-library/backend interoperability.

### Risks / caveats
- Generated vendored file: local edits are brittle and likely overwritten by regeneration/vendor updates.
- Attr cardinality risk is pushed to callers (e.g., `url.template`, `http.route`, `server.address` values must remain controlled).
- No runtime validation of semantic correctness beyond typed constants; callers can still pass arbitrary strings for many attrs.
- Pooling assumes normal usage; logic is correct here, but misuse outside this file (e.g., storing pooled options) would be unsafe.

### Study notes
- Good reference for OTel semconv wrapper design: “required attrs as function params + optional attrs as helper builders.”
- `Meter == nil -> noop` behavior is important for defensive instrumentation wiring.
- Repeated method templates suggest this file is spec-generated and should be traced back to semconv generator/config when auditing behavior changes.

