# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/observ/instrumentation.go

Source group: `group-034162-0f83e38f7346`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/observ/doc.go`
### Purpose
Defines package-level intent: `observ` is **experimental observability instrumentation** for the OTLP gRPC trace exporter.

### Important Symbols / Config
- Package declaration/import path only; no runtime logic.

### Dependencies
- None in code; just documentation.

### Integration Role
- Serves as the package contract for internal exporter observability helpers.

### Risks
- “Experimental” status implies potential API/behavior churn across vendor updates.

### Study Notes
- Treat this package as internal instrumentation plumbing, not stable public API.

---

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/observ/instrumentation.go`
### Purpose
Implements exporter-side metrics instrumentation around span export operations:
- in-flight span count
- exported span count (success/failure split)
- export operation duration with status/error attributes

### Important Symbols / Config
- Constants:
  - `ScopeName`, `SchemaURL`, `Version` (ties metrics scope/schema/version to exporter + semconv).
- `Instrumentation`:
  - Metrics: `inflightSpans`, `exportedSpans`, `opDuration`
  - Cached base attrs/options for low-overhead recording.
- `NewInstrumentation(id, target)`:
  - Returns `nil, nil` when `x.Observability.Enabled()` is false.
  - Builds base attrs via `BaseAttrs(id, target)`.
  - Registers instruments via `otelconv.NewSDKExporter*`.
  - Aggregates initialization errors with `errors.Join`.
- `BaseAttrs(id, target)`:
  - Emits component attrs and optional `server.addr` / `server.port` from canonical target parse.
- Export lifecycle:
  - `ExportSpans(ctx, nSpans)` increments in-flight and returns `ExportOp`.
  - `ExportOp.End(err, code)` decrements in-flight, records exported success/failure counts, records duration with status/error attrs.
- Error accounting helpers:
  - `successful`, `rejected`
  - `internal.PartialSuccess` handling via `errors.As` and bounds clamp.
- Perf helpers:
  - `sync.Pool` for attribute/option slices and partial-success object reuse.

### Dependencies
- OpenTelemetry API/sdk internals:
  - `otel`, `metric`, `attribute`, `semconv`, `otelconv`, `global`
- Exporter internals:
  - `internal` (version, partial-success type)
  - `x` (observability feature gate)
- gRPC:
  - `codes.Code` for status labeling.

### Integration Role
- Wraps exporter `ExportSpans` execution path to produce self-observability metrics.
- Encodes semantic conventions so exporter telemetry is queryable and consistent.

### Risks
- Caller must handle `NewInstrumentation` returning `nil` when observability disabled; misuse could panic if methods called on nil pointer.
- Metric creation errors are non-fatal (object still returned), so partial instrumentation can occur silently except returned error.
- Correctness depends on always calling `ExportOp.End`; missing calls leak in-flight count and miss duration/failure metrics.
- Attribute correctness depends on canonical target parsing quality (see `target.go` behavior).

### Study Notes
- Design is optimized for hot path allocations (pooled slices + `WithAttributeSet`).
- Failure accounting intentionally records both successful and failed counts for distribution usefulness.

---

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/internal/observ/target.go`
### Purpose
Parses gRPC canonical target strings into normalized host and port attributes for telemetry enrichment.

### Important Symbols / Config
- Generated file (`gotmpl`), do-not-modify.
- `ParseCanonicalTarget(target)`:
  - Requires `<scheme>://...` format.
  - Special-cases `unix` and `unix-abstract`.
  - For other schemes strips authority/path prefix and parses endpoint.
- `parseUnix(endpoint)`:
  - Accepts empty-authority form with leading `/path`.
  - Rejects non-empty authority.
- `parseEndpoint(endpoint)`:
  - Fast-path full-IP parse (`parseIP`) for no-port case.
  - Else uses `net.SplitHostPort` and validates port range via `ParseUint(...,16)`.
- `parseIP(ip)`:
  - Handles bracketed IPv6 and normalizes via `netip.ParseAddr`.

### Dependencies
- Standard library only: `errors`, `fmt`, `net`, `net/netip`, `strconv`, `strings`.

### Integration Role
- Feeds `BaseAttrs` with `server.addr`/`server.port` extraction so exporter metrics include destination endpoint context.

### Risks
- Endpoint host validation is permissive when no port is present (non-empty string accepted as host).
- Unix target parsing is strict about authority; unexpected canonical formats may drop addr/port attrs and only keep component attrs.
- As generated code, local edits will be overwritten; fixes must happen in template/source generator.

### Study Notes
- Parsing avoids `url.Parse` for allocation/perf reasons.
- Return contract uses `port=-1` for “not specified” and empty host for “not specified,” which upstream code must interpret correctly.

