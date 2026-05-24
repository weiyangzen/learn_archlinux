## CHUNK Notes — `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/attribute_group.go` (bytes 0-262144)

### Purpose
Generated OpenTelemetry semantic-convention bindings for Go (`semconv` v1.40.0).  
This chunk defines strongly-typed attribute keys, enum values, and helper constructors (`func X(val) attribute.KeyValue`) for many domains so instrumentation code can emit standardized telemetry attributes.

### Important symbols / configuration
- Core pattern:
  - `const <Name>Key = attribute.Key("...")`
  - `func <Name>(val <type>) attribute.KeyValue`
  - `var <EnumValue> = <Name>Key.String("...")`
- Key namespaces covered in this chunk include:
  - `android`, `app`, `artifact`, `aws`, `azure`, `browser`, `cassandra`, `cicd`, `client`, `cloud`, `cloudevents`, `cloudfoundry`, `code`, `container`, `cpu`, `db`, `deployment`, `destination`, `device`, `disk`, `dns`, `elasticsearch`, `enduser`, `error`, `exception`, `faas`, `feature_flag`, `file`, `gcp`, and start of `gen_ai`.
- Notable dynamic-key helpers (higher misuse risk):
  - `ContainerLabel(key, val)` → `"container.label."+key`
  - `DBOperationParameter(key, val)` → `"db.operation.parameter."+key`
  - `DBQueryParameter(key, val)` → `"db.query.parameter."+key`
- Stability metadata is embedded in comments (mix of `Stable`, `Beta`, `Development`, `Release_Candidate`), useful for deciding adoption maturity.

### Dependencies
- Direct code dependency: `go.opentelemetry.io/otel/attribute`.
- Semantic meaning dependency is externalized in comments/linked specs (AWS, Azure, GCP, SLSA, CloudEvents, etc.), but runtime logic here does not call external systems.

### Integration role
- Vendor-pinned compatibility layer for telemetry producers in Podman’s dependency tree.
- Used by instrumentation to avoid stringly-typed keys and to align emitted spans/metrics/log attributes with OTel semantic conventions.
- Primarily compile-time ergonomics and consistency; behavior is deterministic and allocation-light wrappers.

### Risks
- High-cardinality/privacy pitfalls if callers pass raw IDs, query values, file paths, user identifiers, or labels without sanitization (`enduser.*`, `device.id`, `db.query.parameter.*`, `container.label.*`).
- Dynamic key helpers can explode cardinality and break backend indexing if keys are unbounded/user-controlled.
- Many attributes are `Development`/`RC`; future semconv upgrades may rename or deprecate keys/enums.
- This is generated vendor code: manual edits will be overwritten and can diverge from upstream.

### Study notes
- Treat this file as API surface, not business logic.
- For migration/review, focus on:
  - which helpers are actually used in local instrumentation,
  - whether values are sanitized/redacted,
  - whether stable vs development attributes are chosen deliberately.
- Chunk ends mid-`gen_ai` namespace, so full symbol inventory requires chunks 2/3 and 3/3.
