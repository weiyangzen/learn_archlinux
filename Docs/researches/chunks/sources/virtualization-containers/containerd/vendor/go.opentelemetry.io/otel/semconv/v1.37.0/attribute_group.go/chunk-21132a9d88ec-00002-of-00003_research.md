## CHUNK `chunk-21132a9d88ec-00002-of-00003`
**Source:** `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.37.0/attribute_group.go` (partial view, bytes 262144–524288)

### Purpose
This chunk is generated OpenTelemetry semantic-convention glue code: it defines strongly-typed attribute keys, helper constructors (`func X(val ...) attribute.KeyValue`), and enum-like predefined `KeyValue` constants for many domains.

### Important symbols / configuration surfaced in this chunk
- Pattern: `const <Name>Key = attribute.Key("...")` + helper function returning typed values (`String`, `Int`, `Float64`, `Bool`, `StringSlice`).
- Pattern: enum values as prebuilt `KeyValue` vars, e.g. `HTTPRequestMethodGet`, `MessagingSystemKafka`, `OTelStatusCodeError`.
- Dynamic-key helpers that append user-provided subkeys:
  - HTTP/RPC metadata/header attributes (`http.request.header.<key>`, `rpc.grpc.request.metadata.<key>`, etc.).
  - K8s labels/annotations (`k8s.*.label.<key>`, `k8s.*.annotation.<key>`).
  - Process env vars (`process.environment_variable.<key>`).
- Namespaces covered in this chunk include: `gen_ai`, `geo`, `go`, `graphql`, `heroku`, `host`, `http`, `hw`, `ios`, `k8s`, `linux`, `log`, `mainframe`, `messaging`, `network`, `oci`, `openai`, `opentracing`, `os`, `otel`, `peer`, `process`, `profile`, `rpc`, `security_rule`, `server`, `service`, `session`, `signalr`, `source`, `system`, `telemetry`.
- Stability annotations are embedded in comments (`Stable` vs `Development`) and indicate schema maturity.

### Dependencies
- Direct code dependency is the OTel attribute package (`go.opentelemetry.io/otel/attribute`).
- Semantic/spec linkage is comment-based (RFCs, Kubernetes docs, OTel spec pages), but not runtime-enforced.
- As vendored code under `containerd/vendor`, behavior/version is pinned to this repo snapshot (`semconv/v1.37.0`).

### Integration role
- Central vocabulary layer for instrumentation: callers use these helpers/constants to avoid raw string keys and type mismatches.
- Acts as compatibility boundary between instrumentation points and exporters/backends expecting OTel semconv keys.
- Supports both low-cardinality constants and dynamic attribute families needed for headers/metadata/labels.

### Risks / gotchas
- High-cardinality explosion risk from dynamic keys and free-form values (headers, labels, annotations, command lines, env vars).
- Sensitive-data leakage risk is explicit in several comments (process args, command line, env vars, GraphQL docs, headers).
- Many attributes are marked `Development`; names/semantics may change across semconv versions.
- Potential inconsistency risk if teams mix predefined enums with ad-hoc string values for same keys.
- This is a partial chunk; do not assume coverage/completeness of all related keys/functions from this file.

### Study notes
- Treat this file as generated API surface, not business logic.
- For safe instrumentation, prioritize:
  - predefined enums when available,
  - low-cardinality fields,
  - sanitization/redaction for user input and secrets.
- Track semconv version drift carefully when upgrading vendored OTel packages, especially for `Development` attributes.
