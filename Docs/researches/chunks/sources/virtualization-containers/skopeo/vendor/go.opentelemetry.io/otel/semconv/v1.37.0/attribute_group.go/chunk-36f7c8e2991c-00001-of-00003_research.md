## `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/semconv/v1.37.0/attribute_group.go` (chunk `00001/00003`)

### Purpose
Generated OpenTelemetry semantic-conventions bindings for Go (`semconv` v1.37.0).  
This chunk defines strongly-typed attribute keys and helper constructors (`attribute.KeyValue`) for many domains so instrumentations can emit standardized telemetry attributes.

### Important symbols / configuration patterns
- Per semantic namespace, the file follows a strict pattern:
  - `const <Name>Key = attribute.Key("...")`
  - helper `func <Name>(val T) attribute.KeyValue` with typed conversion (`String`, `Int`, `Float64`, `Bool`, `StringSlice`)
  - enum-like `var` values for constrained keys.
- Namespaces covered in this chunk include (partial):  
  `android`, `app`, `artifact`, `aws`, `azure`, `browser`, `cassandra`, `cicd`, `client`, `cloud`, `cloudevents`, `cloudfoundry`, `code`, `container`, `cpu`, `db`, `deployment`, `destination`, `device`, `disk`, `dns`, `elasticsearch`, `enduser`, `error`, `exception`, `faas`, `feature_flag`, `file`, `gcp`, and start of `gen_ai`.
- Dynamic key builders (not fixed-key constants) appear for high-dimensional attributes:
  - `ContainerLabel(key, val)`
  - `DBOperationParameter(key, val)`
  - `DBQueryParameter(key, val)`

### Dependencies
- Single import: `go.opentelemetry.io/otel/attribute`.
- No local business logic; pure adapter layer from semconv spec to typed Go API.

### Integration role
- Core vocabulary surface for any vendored OpenTelemetry instrumentation inside this repo (skopeo vendor tree).
- Enables consistent attribute naming across spans/metrics/events and avoids typo-prone raw string literals.
- The comments encode semantic metadata (type, requirement level, stability, examples), acting as inline usage guidance.

### Risks / caveats
- This is generated and vendored: manual edits are fragile and should be avoided.
- Many attributes are marked `Development`/`Release_Candidate`; upstream spec churn can cause compatibility drift.
- Dynamic/sensitive fields can create operational risk:
  - high-cardinality explosion (`*.label.<key>`, query parameters, IDs)
  - PII/security leakage (`device.id`, `enduser.*`, `gen_ai.* messages`, `db.query.text`, command lines, file paths, cloud IDs).
- Chunk is partial (`1/3`) and ends mid-`gen_ai` section; full symbol inventory requires remaining chunks.

### Study notes
- Read this file as a generated API map, not algorithmic code.
- Focus review on:
  - which namespaces your instrumentation actually uses,
  - which attrs are stable vs development,
  - where to enforce redaction/cardinality controls before emitting attributes.
