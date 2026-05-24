## CHUNK Notes — `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/attribute_group.go` (partial)

### Purpose
This chunk is an auto-generated semantic-conventions surface for OpenTelemetry Go: it defines canonical attribute keys plus helper constructors returning `attribute.KeyValue` for many domains (`process`, `rpc`, `service`, `tls`, `url`, `vcs`, etc.). It is API glue, not business logic.

### Important symbols / configuration
- Pattern used throughout:
  - `const <Name>Key = attribute.Key("...")`
  - `func <Name>(val T) attribute.KeyValue { return <Name>Key.<Type>(val) }`
  - enum-like vars (e.g., `ProcessStateRunning`, `RPCSystemNameGRPC`, `ServiceCriticalityHigh`).
- Dynamic-key helpers (high impact):
  - `ProcessEnvironmentVariable(key, val)` -> `process.environment_variable.<key>`
  - `RPCRequestMetadata(key, ...val)` / `RPCResponseMetadata(...)` -> `rpc.*.metadata.<key>`
- Stability metadata is embedded in comments per attribute (`Stable`, `Release_Candidate`, `Development`), which is important for upgrade risk.
- Security/privacy-relevant fields are present but only documented, not enforced (e.g., `process.command_args`, `url.full`, `url.query`, `tls.*certificate*`, `user.*`).

### Dependencies
- Direct dependency: `go.opentelemetry.io/otel/attribute`.
- Semantic dependency: OTel semconv versioning (`v1.40.0`) and backend expectations for attribute names/values.

### Integration role
- Used by instrumented code to emit standardized attributes across traces/metrics/logs/resources.
- In a vendored Podman tree, this provides compatibility with OTel collectors/backends by keeping attribute names consistent with spec docs.
- Enums guide normalized values (e.g., `tls.protocol.name`, `vcs.provider.name`) to reduce ad-hoc strings.

### Risks
- Semconv drift: many keys are `Development`; upgrading semconv may rename/remove fields.
- Data leakage risk: helpers allow direct emission of secrets/PII; comments recommend sanitization but code does not enforce it.
- Cardinality/cost risk:
  - Unbounded keys (`process.environment_variable.<key>`, `rpc.*.metadata.<key>`).
  - High-cardinality values (`url.full`, `rpc.method_original`, cert subject/issuer, IDs).
- Consistency risk: callers can bypass enum vars and send arbitrary strings, causing schema fragmentation.

### Study notes
- Treat this as generated reference API; avoid manual edits.
- When instrumenting, prefer low-cardinality, sanitized attributes and enum constants where available.
- For review/maintenance, focus on semconv version changes and privacy policy alignment rather than function internals.
