# Research: sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/httpconv/metric.go

Source group: `group-027884-58327b902b2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/httpconv/metric.go`

### Purpose
Generated OpenTelemetry semantic-convention helper for HTTP metrics (`semconv` v1.40.0).  
It wraps raw OTel metric instruments with typed constructors, required attribute wiring, and convenience attribute builders for both HTTP client and server metric series.

### Important symbols / configuration
- Global pools:
  - `addOptPool` (`[]metric.AddOption`) and `recOptPool` (`[]metric.RecordOption`) to reduce per-call allocations.
- Enum-like typed attributes:
  - `ErrorTypeAttr` (`ErrorTypeOther`)
  - `ConnectionStateAttr` (`active`, `idle`)
  - `RequestMethodAttr` (standard methods + `_OTHER` + `QUERY`)
  - `UserAgentSyntheticTypeAttr` (`bot`, `test`)
- Instrument wrapper structs (each embeds one OTel instrument):
  - Client: `ClientActiveRequests`, `ClientConnectionDuration`, `ClientOpenConnections`, `ClientRequestBodySize`, `ClientRequestDuration`, `ClientResponseBodySize`
  - Server: `ServerActiveRequests`, `ServerRequestBodySize`, `ServerRequestDuration`, `ServerResponseBodySize`
- Per-instrument constructor defaults:
  - `new...Opts` set semantic-convention `Description` and `Unit` (e.g., `s`, `By`, `{request}`, `{connection}`).
- Common API pattern:
  - `NewX(...)`, `Inst()`, `Name()`, `Unit()`, `Description()`
  - `Add`/`Record` variants with required semantic attrs
  - `AddSet`/`RecordSet` for prebuilt `attribute.Set`
  - `Attr...(...)` helpers for optional attrs

### Dependencies
- Standard lib: `context`, `sync`
- OTel:
  - `go.opentelemetry.io/otel/attribute`
  - `go.opentelemetry.io/otel/metric`
  - `go.opentelemetry.io/otel/metric/noop`
- No direct project-local dependencies; this is vendored library code.

### Integration role
Provides a stable typed layer so callers in Buildah/vendor consumers can emit semconv-correct HTTP metrics without manually remembering instrument names/units/required attrs.  
If `metric.Meter` is `nil`, constructors return `noop` instruments, allowing instrumentation codepaths to stay active without nil checks.

### Risks / caveats
- Generated vendored code: manual edits are fragile and will be overwritten on dependency updates.
- Attribute cardinality risk remains at call sites (`url.template`, `server.address`, `http.route`, etc. can explode if misused).
- Option handling appends defaults to caller-provided options; depending on OTel option conflict semantics, duplicate settings may rely on “last one wins.”
- Pools reduce allocations but add subtle complexity; incorrect future edits could introduce option-slice reuse bugs.
- `Add`/`Record` methods copy `attrs` via full-slice expression before appending required attrs, intentionally avoiding accidental mutation of caller backing arrays.

### Study notes
- This file is almost entirely repetitive generated scaffolding; focus review on pattern correctness once, then spot-check each instrument family.
- For behavior tracing, the key execution path is:
  `NewX` -> `Add/Record` -> `metric.WithAttributes(...)` -> underlying embedded instrument.
- For migration/version diffing, compare:
  - instrument names
  - required attrs in method signatures
  - enum sets (`RequestMethodAttr`, etc.)
  - unit/description strings.

