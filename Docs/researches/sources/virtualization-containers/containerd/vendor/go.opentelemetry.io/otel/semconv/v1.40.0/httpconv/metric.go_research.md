# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/httpconv/metric.go

Source group: `group-029091-63d665d09249`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/httpconv/metric.go`

### Purpose
Generated OpenTelemetry semantic-convention helper layer for HTTP metrics (`semconv` v1.40.0).  
It wraps `otel/metric` instruments in typed structs and enforces standard metric names, units, descriptions, and required attributes for HTTP client/server telemetry.

### Important Symbols / Configuration
- Attribute enum-like types:
  - `ErrorTypeAttr` (`_OTHER`)
  - `ConnectionStateAttr` (`active`, `idle`)
  - `RequestMethodAttr` (CONNECT/DELETE/GET/.../QUERY/`_OTHER`)
  - `UserAgentSyntheticTypeAttr` (`bot`, `test`)
- Instrument wrappers (each embeds an OTel instrument and adds typed helpers):
  - Client: `ClientActiveRequests`, `ClientConnectionDuration`, `ClientOpenConnections`, `ClientRequestBodySize`, `ClientRequestDuration`, `ClientResponseBodySize`
  - Server: `ServerActiveRequests`, `ServerRequestBodySize`, `ServerRequestDuration`, `ServerResponseBodySize`
- Constructors (`New...`) behavior:
  - If `metric.Meter` is `nil`, returns corresponding `noop` instrument.
  - Appends canonical defaults (`WithDescription`, `WithUnit`) to caller options.
- Performance-related internals:
  - `sync.Pool` for `[]metric.AddOption` and `[]metric.RecordOption` (`addOptPool`, `recOptPool`) to reduce allocations.
  - `attrs[:len(attrs):len(attrs)]` pattern before append prevents mutating caller slice capacity.

### Dependencies
- Stdlib: `context`, `sync`
- OTel:
  - `go.opentelemetry.io/otel/attribute`
  - `go.opentelemetry.io/otel/metric`
  - `go.opentelemetry.io/otel/metric/noop`

### Integration Role
Acts as the instrumentation-facing API in vendored containerd code for emitting HTTP metrics with semconv-compliant keys:
- Names hardcoded to semconv metric IDs (e.g., `http.server.request.duration`).
- Typed `Attr*` helpers reduce stringly-typed attribute construction.
- `Add`/`Record` methods include required dimensions (e.g., method, scheme, server address/port) and accept optional extra attrs.

### Risks / Caveats
- Vendored generated file: manual edits are fragile and will be overwritten on regen/vendor updates.
- Cardinality risk remains with optional attrs (`route`, `url.template`, custom attrs); misuse can explode metric series count.
- Nil-meter fallback to `noop` avoids panics but can silently drop telemetry if meter wiring is broken.
- Option-ordering nuance: constructor appends default options after user options; downstream SDK behavior determines precedence if options conflict.

### Study Notes
- Pattern repeats across all instruments; understanding one `New + Record/Add + Attr*` trio explains the whole file.
- `RecordSet`/`AddSet` paths are for prebuilt `attribute.Set`, useful in hot paths.
- This file is semconv contract glue, not business logic; behavior changes typically come from semconv version bumps or upstream OTel API changes.

