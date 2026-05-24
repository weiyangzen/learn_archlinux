# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/observ/instrumentation.go

Source group: `group-029060-b69367d0dbf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/observ/doc.go`

**Purpose**
- Package marker and scope statement: `observ` is an experimental observability layer for the OTLP gRPC trace exporter.

**Important symbols/configuration**
- No runtime symbols; only package-level documentation and import path declaration.

**Dependencies**
- None in this file.

**Integration role**
- Signals intent and stability level (“experimental”) for the internal instrumentation package used by `otlptracegrpc`.

**Risks**
- Experimental status implies behavior/metric schema may change across versions.

**Study notes**
- Treat as package contract context; actual behavior lives in `instrumentation.go` and `target.go`.

---

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/observ/instrumentation.go`

**Purpose**
- Implements exporter-side metrics instrumentation for OTLP/gRPC trace export operations: inflight spans, exported spans, and operation duration.

**Important symbols/configuration**
- Constants:
  - `ScopeName`, `SchemaURL`, `Version` define meter identity/schema/versioning.
- Core type:
  - `Instrumentation` holds instruments and prebuilt attribute/options.
- Constructors/helpers:
  - `NewInstrumentation(id, target)` builds instruments and base attributes; returns `nil,nil` when observability feature flag is disabled (`x.Observability.Enabled()`).
  - `BaseAttrs(id, target)` derives semconv attributes, including component metadata and optional `server.addr`/`server.port`.
  - `ComponentName(id)` formats unique component name using semconv OTLP gRPC exporter type.
- Operation lifecycle:
  - `ExportSpans(ctx, nSpans)` increments inflight and returns `ExportOp`.
  - `ExportOp.End(err, code)` decrements inflight, records success/failure counts and duration with status/error attributes.
- Error accounting:
  - `successful`, `rejected` handle full failure vs `internal.PartialSuccess` (`RejectedItems` bounded to `[0,n]`).
- Performance patterns:
  - Multiple `sync.Pool`s for attribute/option slices and `PartialSuccess` object reuse to reduce allocations.

**Dependencies**
- OTel APIs: `otel`, `metric`, `attribute`, semconv `v1.40.0`, `otelconv` metric constructors.
- gRPC: `codes.Code` for status labeling.
- Internal exporter deps: `internal.Version`, `internal.PartialSuccess`, feature flag `internal/x`.
- OTel internal logging: `global.Debug` for target parse failures.

**Integration role**
- Wraps exporter `ExportSpans` flow with standardized SDK exporter metrics.
- Encodes endpoint and component identity into attributes so telemetry can be partitioned by exporter instance and target.
- Uses semantic convention-backed instruments (`otelconv.NewSDKExporter*`) to align emitted metrics with OTel schema.

**Risks**
- Partial-success handling depends on correct `internal.PartialSuccess` wrapping in error chains.
- `global.Debug` path on target parse failure may hide endpoint attribution if logging is suppressed.
- Experimental gate (`x.Observability.Enabled`) can silently disable all instrumentation.
- Pool reuse is safe only if slices/options are not retained beyond call scope (current code appears disciplined).

**Study notes**
- `recordOption` fast-path (`err=nil && code=OK`) avoids attribute rebuild.
- `attribute.NewSet` sorts in place; code carefully avoids mutating shared base attrs by copying where needed.
- Defensive bounds on `RejectedItems` prevent invalid external values from corrupting metrics.

---

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/observ/target.go`

**Purpose**
- Parses gRPC canonical targets into `(host, port)` for metric attributes, including special handling for unix sockets and resolver-style targets.

**Important symbols/configuration**
- `ParseCanonicalTarget(target)`:
  - Requires `<scheme>://...` shape.
  - Branches unix schemes (`unix`, `unix-abstract`) to `parseUnix`.
  - For other schemes, strips authority prefix and parses endpoint.
- `parseUnix(endpoint)`:
  - Accepts empty-authority path form (`/...`).
  - Rejects non-empty authority.
- `parseEndpoint(endpoint)`:
  - Supports host/IP/IPv6 (+optional zone, +optional port).
  - Uses `net.SplitHostPort` when colon exists.
  - Parses port as uint16 range.
- `parseIP(ip)`:
  - Normalizes IP via `netip.ParseAddr`, including bracketed IPv6 handling.

**Dependencies**
- Standard library only: `errors`, `fmt`, `net`, `net/netip`, `strconv`, `strings`.
- Generated from template (`internal/shared/otlp/observ/target.go.tmpl`), so source-of-truth is template.

**Integration role**
- Feeds `BaseAttrs` in `instrumentation.go`; determines whether `server.addr`/`server.port` are emitted or omitted.

**Risks**
- If canonical target formats evolve in gRPC, parser assumptions may drift.
- Unix target strictness may reject unusual-but-tolerated forms.
- Endpoint without port but containing colon is routed to host:port parsing; malformed IPv6 syntax becomes parse error (expected but can drop endpoint attrs upstream).

**Study notes**
- Error returns are intentionally tolerated by caller (`BaseAttrs` falls back to component-only attrs).
- Generated file warning means fixes should be applied in template, not directly here.

