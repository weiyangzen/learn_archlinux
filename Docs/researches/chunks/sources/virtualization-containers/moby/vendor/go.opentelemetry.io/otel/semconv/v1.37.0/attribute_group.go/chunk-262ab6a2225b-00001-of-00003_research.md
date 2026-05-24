## CHUNK Notes — `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/semconv/v1.37.0/attribute_group.go` (bytes 0–262144)

### Purpose
- Generated OpenTelemetry semantic-conventions bindings for Go (`v1.37.0`).
- Defines strongly-typed attribute keys and helper constructors for many domains (android, app, artifact, aws, azure, browser, cassandra, cicd, client, cloud, cloudevents, cloudfoundry, code, container, cpu, db, deployment, destination, device, dns, elasticsearch, enduser, error, exception, faas, feature_flag, file, gcp, start of gen_ai).
- Provides a canonical way for instrumentation to emit `attribute.KeyValue` with spec-aligned names/types.

### Important Symbols / Configuration Patterns
- Core dependency usage pattern:
  - `const XKey = attribute.Key("...")`
  - `func X(val T) attribute.KeyValue { return XKey.<Type>(val) }`
  - Enum values as prebuilt `var` key-values (e.g., `CloudProviderAWS`, `CPUModeUser`).
- Dynamic-key helpers (higher cardinality surface):
  - `ContainerLabel(key, val)`
  - `DBOperationParameter(key, val)`
  - `DBQueryParameter(key, val)`
- Stability metadata is embedded in comments:
  - Mixed `Stable`, `Development`, and `Release_Candidate` attributes in same file.
- This chunk ends mid-`gen_ai` section (`GenAIAgentID` function is truncated), so later declarations are not visible here.

### Dependencies
- Direct import: `go.opentelemetry.io/otel/attribute`.
- No local logic dependencies; this is a thin, generated semantic layer over OTel attribute primitives.

### Integration Role
- Vendored by Moby to standardize telemetry attribute emission across instrumentation points.
- Acts as a shared vocabulary contract between producers (instrumented code) and backends/queries.
- Reduces typo/type errors versus raw string attribute keys.

### Risks / Caveats
- Generated file: manual edits will be overwritten on regeneration/vendor updates.
- High-cardinality or sensitive data risk if misused:
  - PII-related fields (`enduser.*`, `device.id`), raw query/message fields (`db.query.text`, `gen_ai.*messages`, `error.message`, `container.command_line`).
- Dynamic key builders can explode cardinality if unbounded key space is used.
- Many attributes are `Development` stability and may change between semconv versions.
- Mixed guidance in comments (resource vs span semantics, privacy warnings) requires instrumentation discipline.

### Study Notes
- Treat this file as API surface, not business logic.
- Learn by namespace + type mapping (string/int/bool/float/string[]/enum).
- For instrumentation reviews, prioritize:
  - correct key choice,
  - correct value type,
  - cardinality/privacy controls,
  - stable vs development attribute usage.
- Compare with adjacent chunks to complete full symbol inventory (this is only chunk `1/3`).
