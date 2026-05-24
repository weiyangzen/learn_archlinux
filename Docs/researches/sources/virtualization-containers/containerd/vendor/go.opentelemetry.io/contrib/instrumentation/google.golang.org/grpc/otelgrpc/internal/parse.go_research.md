# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/internal/parse.go

Source group: `group-029044-21d785dac40d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/internal/parse.go`

### Purpose
Provides internal helpers to parse gRPC `FullMethod` strings and produce:
- A span name
- OpenTelemetry span attributes  
for `otelgrpc`, with both current and legacy semantic-convention behavior.

### Important Symbols / Configuration
- `ParseFullMethod(fullMethod string) (string, []attribute.KeyValue)`
  - Expects leading `/` format (`/package.service/method`).
  - If valid: strips leading `/`, returns full remainder as span name and one attribute: `semconv.RPCMethod(name)` (v1.40.0 semconv package).
  - If invalid (no leading `/`): returns input unchanged and no attributes.
- `ParseFullMethodOld(fullMethod string) (string, []attribute.KeyValue)`
  - Legacy behavior for backward compatibility.
  - If valid and split contains service+method: emits old keys:
    - `rpc.system=grpc`
    - `rpc.service=<service>`
    - `rpc.method=<method>`
  - If valid but no `/` separator after strip: emits only `rpc.system=grpc`.
  - Uses `oldsemconv` v1.37.0 explicitly (`//nolint:depguard` note says required for backward-compat stability opt-in).

### Dependencies
- Stdlib: `strings`
- OTel core attr type: `go.opentelemetry.io/otel/attribute`
- OTel semantic conventions:
  - `go.opentelemetry.io/otel/semconv/v1.40.0` (current path)
  - `go.opentelemetry.io/otel/semconv/v1.37.0` (legacy path)

### Integration Role
This is a low-level parsing/attribute adapter used by gRPC instrumentation code paths to keep emitted telemetry compatible across semantic-convention generations. It encapsulates format checks and key selection so callers don’t duplicate parsing logic.

### Risks / Edge Cases
- Minimal validation: only checks leading `/`; malformed method strings can still become span names.
- `ParseFullMethod` stores entire `package.service/method` into `rpc.method` (new semconv call), while old parser splits service/method; downstream dashboards may differ if mixed modes are compared.
- `ParseFullMethodOld` uses `strings.Split` and only first two segments (`parts[0]`, `parts[1]`), so extra `/` segments are ignored for attributes.
- Version skew risk is intentional: dual semconv versions must remain stable for compatibility.

### Study Notes
- Compare with grpc-go method parsing reference linked in comments to confirm format assumptions.
- For migration analysis, track where each parser is selected to understand when legacy attribute cardinality/keys appear.
- This file is vendor code; local edits may be overwritten on dependency update.

