## CHUNK Notes — `attribute_group.go` (bytes `0-262144`, chunk `1/3`)

### Purpose
This chunk is generated OpenTelemetry semantic-convention glue code for Go: it defines strongly-typed attribute keys and helper constructors that produce `attribute.KeyValue` for many domains (mobile/app, cloud, DB, CI/CD, FaaS, file, etc.).

### Important Symbols / Configuration
- Core pattern:
  - `XxxKey = attribute.Key("...")`
  - `func Xxx(val T) attribute.KeyValue { return XxxKey.<TypeMethod>(val) }`
  - Enum values as package vars, e.g. `CloudProviderAWS`, `CICDPipelineResultFailure`.
- Dynamic-key helpers (higher cardinality risk):
  - `ContainerLabel(key, val)` -> `"container.label."+key`
  - `DBOperationParameter(key, val)` -> `"db.operation.parameter."+key`
  - `DBQueryParameter(key, val)` -> `"db.query.parameter."+key`
- Attribute metadata is embedded in comments (type, requirement level, stability, usage notes, references).
- Stability varies heavily (`Stable`, `Beta`, `Development`, `Release_Candidate`) and should guide adoption risk.

### Dependencies
- Only direct code dependency is:
  - `go.opentelemetry.io/otel/attribute`
- No runtime logic, IO, or external calls; this is a constants/factory layer.

### Integration Role
- Serves as the canonical typed API for emitting semantic-convention attributes in spans/events/resources.
- Used by instrumentation and SDK wrappers to avoid raw string keys and type mismatches.
- In this vendored containerd tree, it standardizes telemetry fields across many subsystems and cloud providers.

### Risks
- Vendored generated file: local edits are unsafe and will be overwritten.
- Very large API surface; easy to pick semconv fields with `Development` stability that may change across versions.
- PII/sensitive fields exist (`device.id`, `enduser.id`, exception/message/query-like fields); collection must be policy-controlled.
- High-cardinality pitfalls:
  - Free-form IDs/URLs/ARNs/query text/labels can explode metrics dimensions.
- Some attributes explicitly warn about sanitization/privacy; misuse can leak secrets (`db.query.text`, container command args, etc.).

### Study Notes
- Treat this as a lookup/index file, not business logic.
- Namespace blocks map directly to semantic-convention domains; helper naming is deterministic and grep-friendly.
- For migration/version diffing, focus on:
  - Added/removed keys
  - Stability changes
  - Enum value set changes
- This chunk ends mid-`gen_ai` section; remaining namespaces/helpers are in later chunks.
