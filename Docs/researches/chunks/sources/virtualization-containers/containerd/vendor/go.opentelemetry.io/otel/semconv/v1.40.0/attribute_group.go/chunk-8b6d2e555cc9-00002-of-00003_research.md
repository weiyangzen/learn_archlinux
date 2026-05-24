## Chunk Notes: `attribute_group.go` (chunk-8b6d2e555cc9-00002-of-00003)

### Purpose
This chunk is a generated OpenTelemetry semantic-conventions catalog for Go. It defines:
- `attribute.Key` constants (canonical attribute names),
- typed helper constructors returning `attribute.KeyValue`,
- enum-like predefined `KeyValue` vars for constrained values.

It covers multiple namespaces in this slice: `gen_ai`, `geo`, `go`, `graphql`, `heroku`, `host`, `http`, `hw`, `ios`, `jsonrpc`, `k8s`, `log`, `mainframe`, `mcp`, `messaging`, `network`, `nfs`, `oci`, `onc_rpc`, `openai`, `openshift`, `opentracing`, `oracle`, `oracle_cloud`, `os`, `otel`, `pprof` (then begins `process`).

### Important Symbols / Configuration Patterns
- Core pattern:
  - `XxxKey = attribute.Key("...")`
  - `func Xxx(val T) attribute.KeyValue { return XxxKey.<TypeMethod>(val) }`
  - enum vars like `XxxFoo = XxxKey.String("foo")`
- Dynamic key builders (string-concatenated keys) for map-like attrs:
  - `HTTPRequestHeader`, `HTTPResponseHeader`
  - many `k8s.*Annotation`, `k8s.*Label`, `k8s.service.selector`
- Semconv stability markers are in comments only (`Stable`, `Beta`, `Development`); no runtime enforcement.
- Notable semantic details in comments:
  - HTTP unknown methods must map to `_OTHER`; override list via `OTEL_INSTRUMENTATION_HTTP_KNOWN_METHODS`.
  - Several GenAI attrs require structured JSON/event form and warn about sensitive/PII content.
  - Many K8s fields map directly to Kubernetes API object fields/status enums.

### Dependencies
- Direct code dependency is `go.opentelemetry.io/otel/attribute`.
- Uses typed constructors: `String`, `Int`, `Float64`, `Bool`, `StringSlice`, `IntSlice`.
- No business logic or external runtime calls; this is a definition layer.

### Integration Role
- Acts as the typed facade instrumentation code imports to set standardized telemetry attributes.
- Ensures consistent key naming across traces/metrics/logs in vendored OTel usage (here under containerd’s vendor tree).
- Enum vars reduce typo risk for common controlled-value attributes (HTTP method, network transport, K8s phase, etc.).

### Risks
- Many attributes are marked `Development`/`Beta`: schema churn risk on semconv upgrades.
- GenAI/tool/retrieval/message-content attributes can leak sensitive data if emitted without filtering/redaction.
- Dynamic key APIs can explode cardinality (headers, labels, annotations, selectors) if unbounded keys/values are recorded.
- Comment-level requirements (e.g., “MUST be structured”, low-cardinality guidance) are not enforced by these helpers.

### Study Notes
- This file is mostly generated boilerplate; focus review on:
  - key names and namespace coverage,
  - typed helper correctness,
  - enum value literals,
  - dynamic key constructors that can create high-cardinality dimensions.
- Chunk starts mid-GenAI block and ends mid-`process` namespace, so full-file conclusions need surrounding chunks for completeness.
