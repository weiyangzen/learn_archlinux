## CHUNK Notes: `attribute_group.go` (v1.40.0, final segment)

### Purpose
This chunk is a generated semantic-conventions catalog for OpenTelemetry in Go. It defines strongly-typed attribute keys and constructor helpers for many domains (process, rpc, service, tls, url, user, vcs, etc.), plus enum-like predefined `KeyValue` constants.

### Important symbols / configuration
- Pattern repeated per namespace:
  - `const <Name>Key = attribute.Key("...")`
  - `func <Name>(val ...) attribute.KeyValue` wrappers (`String`, `Int`, `Bool`, `StringSlice`).
  - enum blocks as `var` values, e.g. `ProcessStateRunning`, `RPCSystemNameGRPC`, `TLSProtocolNameTLS`.
- Dynamic-key helpers (not fixed key constants):
  - `ProcessEnvironmentVariable(key, val)` -> `process.environment_variable.<key>`
  - `RPCRequestMetadata(key, ...val)` / `RPCResponseMetadata(...)`
- Stability annotations in comments matter operationally:
  - Many entries are `Development`; some are `Stable`; some `Release_Candidate` (notably RPC).
- Explicit sanitization guidance appears in comments for sensitive fields:
  - process command/args/line
  - URL/query redaction behavior
  - certificate and identity-related telemetry fields.

### Dependencies
- Direct code dependency in this chunk: `go.opentelemetry.io/otel/attribute`.
- No business logic or I/O; purely API surface declarations mapping semantic-convention strings to typed `attribute.KeyValue`.

### Integration role
- Acts as the canonical vocabulary bridge between instrumentation code and OTel semantic spec.
- Ensures consistent key spelling and value typing across telemetry producers.
- Supports resource, span/log/event metrics enrichment with shared attribute names and normalized enum values.

### Risks
- High-cardinality explosion:
  - dynamic metadata keys (`rpc.*.metadata.<key>`)
  - IDs and free-form values (`service.instance.id`, URLs, VCS refs, user fields).
- Privacy/security leakage if raw values are captured:
  - command lines/args, environment vars, user identifiers, full/original URLs, cert contents/hashes.
- Spec drift risk:
  - many `Development` fields can change across semconv versions, breaking dashboards/queries if version-pinned assumptions are rigid.

### Study notes
- Treat this file as generated source; manual edits are typically overwritten by semconv upgrades.
- For instrumentations, prefer stable keys where possible and gate sensitive attributes behind explicit opt-in + sanitization.
- When querying telemetry, account for semconv version differences (`v1.40.0`) and stability labels before hard-coding contracts.
