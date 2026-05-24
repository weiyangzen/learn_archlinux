# Research: sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/httpconv/metric.go

Source group: `group-035551-106f775c5960`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/httpconv/metric.go`

### Purpose
Generated OpenTelemetry semantic-convention wrappers (HTTP namespace, v1.40.0) for metric instruments. It provides strongly-typed helpers to create and record HTTP client/server metrics with required semantic attributes attached consistently.

### Important symbols / configuration
- Attribute enums:
  - `ErrorTypeAttr` (`_OTHER`)
  - `ConnectionStateAttr` (`active`, `idle`)
  - `RequestMethodAttr` (standard verbs + `QUERY`, `_OTHER`)
  - `UserAgentSyntheticTypeAttr` (`bot`, `test`)
- Instrument wrappers (each embeds OTel metric type, plus `Name/Unit/Description/Inst`):
  - Client: `ClientActiveRequests`, `ClientConnectionDuration`, `ClientOpenConnections`, `ClientRequestBodySize`, `ClientRequestDuration`, `ClientResponseBodySize`
  - Server: `ServerActiveRequests`, `ServerRequestBodySize`, `ServerRequestDuration`, `ServerResponseBodySize`
- Constructors `New*`:
  - Apply default description/unit options.
  - If `metric.Meter` is `nil`, return `noop` instrument (no panic, no-op behavior).
- Recording helpers:
  - `Add`/`Record` enforce required attrs in parameter list.
  - `AddSet`/`RecordSet` accept `attribute.Set` directly.
- Perf detail:
  - `addOptPool` / `recOptPool` (`sync.Pool`) reuse option slices to reduce allocations.
  - `attrs[:len(attrs):len(attrs)]` avoids mutating caller attribute backing arrays when appending required attrs.

### Dependencies
- Stdlib: `context`, `sync`
- OTel: `go.opentelemetry.io/otel/attribute`, `.../metric`, `.../metric/noop`

### Integration role
Acts as a compatibility/stability layer between Podman vendored code and OTel metric APIs:
- Centralizes canonical metric names/units/required attributes.
- Reduces instrumentation mistakes (missing required attrs, wrong key strings).
- Keeps emitted telemetry aligned with OTel semconv version pinned in vendor tree.

### Risks / caveats
- Generated/vendor file: manual edits will be lost on regen/vendor updates.
- Schema churn risk: semconv upgrades can rename/deprecate metrics/attrs, affecting dashboards/alerts.
- Cardinality risk remains caller-controlled for optional attrs (`url.template`, `http.route`, synthetic types, etc.); bad values can explode series count.
- `nil` meter silently no-ops; useful for safety, but can mask misconfiguration if telemetry unexpectedly absent.

### Study notes
- This file is mostly repetitive pattern code; learn one wrapper pattern and apply across all instruments.
- For debugging emitted dimensions, inspect each `Add`/`Record` signature first: those parameters represent required semconv attrs for that metric.
- Client metrics use `server.address/server.port`; server metrics often require `http.request.method` + `url.scheme` and optionally `server.*`, `route`, `status`, protocol attrs.

