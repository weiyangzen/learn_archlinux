## CHUNK Notes — `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/semconv/v1.37.0/attribute_group.go` (bytes 262144–524288)

### Purpose
This chunk is part of the vendored OpenTelemetry semantic-conventions helper layer. It defines:
- `attribute.Key` constants (canonical attribute names),
- typed constructor helpers returning `attribute.KeyValue`,
- enum-like prebuilt `KeyValue` vars for allowed values.

It covers many namespaces: `gen_ai`, `geo`, `go`, `graphql`, `heroku`, `host`, `http`, `hw`, `ios`, `k8s`, `linux`, `log`, `mainframe`, `messaging`, `network`, `oci`, `openai`, `opentracing`, `os`, `otel`, `peer`, `process`, `profile`, `rpc`, `security_rule`, `server`, `service`, `session`, `signalr`, `source`, `system`, `telemetry`.

### Important symbols / configuration patterns
- Static keys: e.g. `HTTPRequestMethodKey`, `K8SClusterNameKey`, `MessagingSystemKey`.
- Typed helpers: e.g. `HTTPResponseStatusCode(int)`, `ServiceName(string)`, `HostIP(...string)`.
- Dynamic-key helpers (high-cardinality-prone):
  - HTTP headers: `HTTPRequestHeader(key, ...val)`, `HTTPResponseHeader(...)`
  - K8s labels/annotations: `K8SPodLabel`, `K8SDeploymentAnnotation`, etc.
  - Process env vars: `ProcessEnvironmentVariable(key, val)`
  - RPC metadata: `RPCGRPCRequestMetadata`, `RPCConnectRPCResponseMetadata`
- Enums encoded as vars, e.g. `HTTPRequestMethodGet`, `MessagingOperationTypeSend`, `NetworkTransportTCP`.
- Stability annotations in comments matter: many values are `Development`; some are `Stable` (notably parts of `http`, `network`, `service`, `telemetry`).
- Deprecation signal present: `system.cpu.logical_number` notes to use `cpu.logical_number`.

### Dependencies
- Direct dependency: `go.opentelemetry.io/otel/attribute`.
- No business logic dependencies; this is schema/value-definition glue for instrumentation code.
- This chunk is auto-generated-style API surface; consumer code depends on these names/types for compile-time safety.

### Integration role
In this repo, this vendored file provides a frozen semconv API (v1.37.0) for any imported instrumentation paths. It centralizes attribute naming and expected enum values so callers avoid raw-string keys and reduce drift from OTel specs.

### Risks / caveats
- **Spec churn risk:** many fields marked `Development`; upgrading semconv may rename/add/remove values.
- **Cardinality risk:** dynamic key builders (`*.header.*`, `*.label.*`, `process.environment_variable.*`) can explode metric/log cardinality if unsanitized.
- **PII/secrets risk:** helpers for command line, env vars, GraphQL documents, headers, IDs can leak sensitive data if captured indiscriminately.
- **Normalization responsibility:** comments require lowercase/normalized keys in several helpers, but functions do not enforce normalization.
- **Partial-chunk limitation:** this chunk ends mid-`telemetry.sdk.language` enum (`"webj..."`), so the section is incomplete in this view.

### Study notes
- Treat this file as generated reference, not hand-maintained logic.
- Prefer helper funcs/enums over manual `attribute.String("...")` in instrumentation code.
- When auditing telemetry quality, focus on where dynamic-key helpers are called and whether cardinality/sanitization controls exist.
- For migrations, compare semconv versioned package path (`v1.37.0`) first; cross-version diffs are usually API-surface changes, not algorithmic behavior.
