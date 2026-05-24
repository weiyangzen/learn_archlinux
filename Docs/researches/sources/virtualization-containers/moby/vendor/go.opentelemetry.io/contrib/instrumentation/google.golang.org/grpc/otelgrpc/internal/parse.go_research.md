# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/internal/parse.go

Source group: `group-034126-0c8e7bc55683`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/internal/parse.go`

### Purpose
Parses gRPC `FullMethod` strings for OpenTelemetry gRPC instrumentation, producing:
- a span name
- semantic-convention attributes

It supports both current and legacy semantic conventions to preserve backward-compatibility behavior.

### Important symbols / configuration
- `ParseFullMethod(fullMethod string) (string, []attribute.KeyValue)`
  - Expects `"/package.service/method"`-style input.
  - If missing leading `/`, treats as invalid format and returns original string with no attributes.
  - Otherwise strips leading `/`, uses resulting `name` as span name, and emits `semconv.RPCMethod(name)` (new semconv package `v1.40.0`).

- `ParseFullMethodOld(fullMethod string) (string, []attribute.KeyValue)`
  - Legacy behavior tied to old semconv package `v1.37.0`.
  - Invalid (no leading `/`) => original string, no attributes.
  - Valid name split by `/`:
    - `<2` parts: emits only `rpc.system=grpc`.
    - `>=2` parts: emits `rpc.system`, `rpc.service`, `rpc.method` using first two parts.

- Version pinning:
  - Imports both `semconv/v1.40.0` and `semconv/v1.37.0` (`oldsemconv`) with comment that old version is required for backward-compatibility stability opt-in.

### Dependencies
- Standard lib: `strings` (`HasPrefix`, `Split`).
- OpenTelemetry APIs:
  - `go.opentelemetry.io/otel/attribute`
  - `go.opentelemetry.io/otel/semconv/v1.40.0`
  - `go.opentelemetry.io/otel/semconv/v1.37.0` (legacy path)

### Integration role
Internal helper in `otelgrpc` instrumentation pipeline: translates inbound gRPC method metadata into span naming + attributes. Dual parser functions allow callers to select modern or old semantic conventions depending on compatibility mode.

### Risks / edge cases
- Only validates leading `/`; does not fully validate method structure.
- `ParseFullMethodOld` ignores path segments beyond first two (`service`, `method`), so unusual method strings may be partially represented.
- Semantic key differences between old/new parsers can change downstream metric/query expectations if mixed.
- Vendored dependency version drift could cause inconsistencies if other code expects one semconv schema only.

### Study notes
- Compare produced attributes with current OTel RPC semantic convention docs to understand migration impact.
- Verify call sites to see when `ParseFullMethod` vs `ParseFullMethodOld` is chosen.
- For compatibility audits, focus on schema-level differences:
  - new path uses `RPCMethod(name)` with full `service/method` string
  - old path emits discrete `rpc.service` and `rpc.method` keys.

