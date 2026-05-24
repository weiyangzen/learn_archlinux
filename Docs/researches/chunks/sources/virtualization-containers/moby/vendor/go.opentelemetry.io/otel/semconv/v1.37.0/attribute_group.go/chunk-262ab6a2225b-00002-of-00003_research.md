## CHUNK Notes — `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/semconv/v1.37.0/attribute_group.go` (bytes 262144–524288)

### Purpose
This chunk is part of OpenTelemetry semantic-conventions bindings for Go: it defines typed attribute keys, helper constructors (`func X(val ...) attribute.KeyValue`), and enum-like constants for many telemetry domains.  
It is mostly generated, schema-carrier code rather than business logic.

### Important symbols / configuration
- Pattern repeated throughout:
  - `const <Name>Key = attribute.Key("<semantic.key>")`
  - `func <Name>(val T) attribute.KeyValue` wrappers (`String`, `Int`, `Bool`, `Float64`, `StringSlice`)
  - `var <EnumValue> = <Key>.String(...)` / `.Int(...)` for allowed values.
- Namespaces covered in this chunk include:
  - `gen_ai`, `openai`, `geo`, `go`, `graphql`, `heroku`, `host`, `http`, `hw`, `ios`, `k8s`, `linux`, `log`, `mainframe`, `messaging`, `network`, `oci`, `opentracing`, `os`, `otel`, `peer`, `process`, `profile`, `rpc`, `security_rule`, `server`, `service`, `session`, `signalr`, `source`, `system`, `telemetry`.
- Dynamic-attribute helpers are present (high-cardinality-prone if misused), e.g.:
  - `HTTPRequestHeader(key, ...val)`, `HTTPResponseHeader(...)`
  - `K8S*Annotation(key,val)`, `K8S*Label(key,val)`
  - `ProcessEnvironmentVariable(key,val)`
  - `RPC*Metadata(key,...val)`
- Stability annotations in comments are mixed (`Stable` vs `Development`), which matters for compatibility expectations.

### Dependencies
- Hard dependency on `go.opentelemetry.io/otel/attribute` types and constructors.
- No runtime dependencies beyond attribute construction; no I/O, no network, no state.

### Integration role
- Used by instrumentation code to emit semconv-compliant attributes without stringly-typed literals.
- In Moby’s vendored tree, this is foundational schema glue for telemetry emitted by container/runtime-related instrumentation and any imported OTel integrations.

### Risks
- No runtime validation: invalid/misspelled dynamic suffixes or semantically wrong values still compile and emit.
- High-cardinality / sensitive data risk:
  - headers, labels/annotations, env vars, command-line/process fields can leak secrets and explode metric/trace cardinality.
- Spec drift risk:
  - many fields marked `Development`; upgrades of semconv version can rename/deprecate values.
- Partial-chunk caveat:
  - starts mid-token and ends mid-enum (`telemetry.sdk.language`), so some related declarations are outside this view.

### Study notes
- Treat this file as generated API surface; avoid manual edits.
- When instrumenting, prefer low-cardinality enums/constants from this file over free-form strings.
- Review dynamic-key helpers carefully in production paths (sanitize/allowlist).
