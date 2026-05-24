## Chunk Notes — `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.37.0/attribute_group.go` (chunk 1/3)

### Purpose
- Generated OpenTelemetry semantic-convention bindings for Go (`semconv` package, version `v1.37.0`).
- Exposes strongly-typed attribute keys and helper constructors for many domains (Android/app, artifact, AWS/Azure/GCP, CICD, cloud, container, DB, FaaS, feature flags, file, GenAI, etc.).
- Reduces instrumentation errors by centralizing canonical attribute names and enum values.

### Important symbols / configuration patterns
- Key constants follow `XxxKey = attribute.Key("...")`.
- Value helpers follow `func Xxx(val T) attribute.KeyValue` with type-safe mapping (`String`, `Int`, `Float64`, `Bool`, `StringSlice`).
- Enum values are prebuilt `attribute.KeyValue` vars (example: `CloudProviderAWS`, `CPUModeUser`, `CICDPipelineResultFailure`).
- Dynamic key builders exist for map-like attrs:
  - `ContainerLabel(key, val)` → `container.label.<key>`
  - `DBOperationParameter(key, val)` → `db.operation.parameter.<key>`
  - `DBQueryParameter(key, val)` → `db.query.parameter.<key>`
- Stability metadata is embedded in comments (`Stable`, `Development`, `Release_Candidate`) and matters for adoption risk.

### Dependencies
- Direct dependency: `go.opentelemetry.io/otel/attribute`.
- This file is generated from OTel semantic convention specs; practical dependency is spec version alignment (`v1.37.0`).

### Integration role
- Serves as a vendored API surface used by instrumentation code to attach semantically correct attributes to spans/events/metrics.
- In this repository context (containerd vendor tree), it is infrastructure/support code rather than business logic.
- Ensures consistency across telemetry producers for cross-backend querying and dashboards.

### Risks / caveats
- **Generated file**: manual edits will be overwritten on dependency regen/update.
- **Version drift**: downstream code may break or diverge semantically when semconv versions change.
- **Cardinality risk**: free-form attributes (`error.message`, dynamic `*.parameter.*`, query text, file paths) can explode label space.
- **Sensitive data risk**: comments explicitly flag PII/sensitive fields (`device.id`, `enduser.*`, GenAI input/output/system instructions, DB query text).
- **Spec maturity risk**: many attrs are still `Development`; names/semantics may still evolve.
- **Partial chunk**: this segment ends mid-`gen_ai` section; full namespace coverage requires chunks 2/3 and 3/3.

### Study notes
- Treat this file as a schema/catalog, not logic-heavy code.
- For instrumentation reviews, focus on:
  - choosing low-cardinality attrs for metrics,
  - avoiding sensitive payload capture by default,
  - preferring stable semconv fields where possible.
- When debugging telemetry mismatches, check both:
  - semconv version (`v1.37.0`),
  - whether code used helper functions vs. hardcoded keys.
