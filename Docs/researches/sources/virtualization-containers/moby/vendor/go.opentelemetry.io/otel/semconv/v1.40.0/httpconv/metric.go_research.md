# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/httpconv/metric.go

Source group: `group-034205-196eb3386a39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/httpconv/metric.go`

**Purpose**
- Generated OpenTelemetry semantic-convention bindings for HTTP metrics (`semconv` v1.40.0).
- Provides typed wrappers around OTel metric instruments so callers emit correctly named HTTP client/server metrics with expected units, descriptions, and attribute keys.

**Important symbols / configuration**
- Attribute enums:
  - `ErrorTypeAttr` (`_OTHER` fallback)
  - `ConnectionStateAttr` (`active`, `idle`)
  - `RequestMethodAttr` (standard verbs + `QUERY` + `_OTHER`)
  - `UserAgentSyntheticTypeAttr` (`bot`, `test`)
- Instrument constructors with defaults:
  - Client: `http.client.active_requests`, `connection.duration`, `open_connections`, `request.body.size`, `request.duration`, `response.body.size`
  - Server: `http.server.active_requests`, `request.body.size`, `request.duration`, `response.body.size`
- Default metadata is embedded via `new*Opts` (`metric.WithDescription`, `metric.WithUnit`).
- `nil` meter handling: constructors return `noop.*` instruments rather than failing.

**Dependencies**
- Stdlib: `context`, `sync`
- OTel: `go.opentelemetry.io/otel/attribute`, `metric`, `metric/noop`
- Internal optimization: `sync.Pool` (`addOptPool`, `recOptPool`) to reuse `[]metric.AddOption` / `[]metric.RecordOption` allocations.

**Integration role**
- This is a vendored adapter layer between application/runtime HTTP instrumentation and OTel SDK.
- Callers use typed `Add`/`Record` methods with required semantic attributes (e.g., method, server address/port, scheme), plus optional `Attr*` helpers for consistent optional tags.
- `AddSet`/`RecordSet` allow using prebuilt `attribute.Set` for low-overhead paths.

**Risks / caveats**
- Generated file: local edits are brittle and likely overwritten on regen/vendor updates.
- Cardinality risk if callers feed high-cardinality values into `url.template`, `http.route`, `server.address`, etc.
- `nil` meter silently no-ops; can hide observability misconfiguration.
- Option merging appends defaults even when custom options are passed; behavior depends on OTel option conflict resolution order.
- Metrics require correct units (`s`, `By`, `{request}`, `{connection}`); wrong caller values degrade data quality.

**Study notes**
- Repeating pattern per instrument: constructor → metadata accessors (`Name/Unit/Description`) → `Add/Record` and `*Set` variants → optional `Attr*` helpers.
- Required semantic attributes are method parameters; optional semantics are explicit helper methods, which makes intended attribute model easy to trace.

