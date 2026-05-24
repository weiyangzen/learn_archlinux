# Research: sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/attribute_group.go

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/attribute_group.go`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/attribute_group.go/chunk-6704e8c0b1f7-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/attribute_group.go/chunk-6704e8c0b1f7-00002-of-00003_research.md` |
| 3 | 524288-667470 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/attribute_group.go/chunk-6704e8c0b1f7-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6704e8c0b1f7-00001-of-00003`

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

### Chunk 2: `chunk-6704e8c0b1f7-00002-of-00003`

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/attribute_group.go` (chunk `00002/00003`)

- **Purpose**
  - Generated OpenTelemetry semantic-convention bindings: defines `attribute.Key` constants, typed `attribute.KeyValue` constructor helpers, and enum value variables.
  - This chunk spans many domains: `gen_ai`, `geo`, `go`, `graphql`, `heroku`, `host`, `http`, `hw`, `ios`, `jsonrpc`, `k8s`, `log`, `mainframe`, `mcp`, `messaging`, `network`, `nfs`, `oci`, `onc_rpc`, `openai`, `openshift`, `opentracing`, `oracle`, `oracle_cloud`, `os`, `otel`, `pprof`, and beginning of `process`.

- **Important symbols/configuration**
  - Pattern repeats per attribute:
    - `FooKey = attribute.Key("...")`
    - `func Foo(val T) attribute.KeyValue`
    - enum vars like `FooBar = FooKey.String("bar")`
  - Dynamic-key helpers are notable for cardinality-sensitive tags, e.g. `HTTPRequestHeader(key, ...)`, `K8S*Annotation(key, val)`, `K8S*Label(key, val)`, `K8SServiceSelector(key, val)`.
  - `http.request.method` docs embed explicit override knobs:
    - env var `OTEL_INSTRUMENTATION_HTTP_KNOWN_METHODS`
    - declarative `known_methods` in HTTP client/server instrumentation config.
  - GenAI attributes include structured payload conventions (`input/output messages`, tool args/results, retrieval docs) and repeated sensitivity warnings (PII/content exposure risk).

- **Dependencies**
  - Directly depends on `go.opentelemetry.io/otel/attribute` types and constructors (`String`, `Int`, `Bool`, `Float64`, slice variants).
  - No business logic or I/O; this is API surface for instrumentation call sites.

- **Integration role**
  - Central typed vocabulary used by instrumentation code to emit semconv-compliant telemetry without raw string literals.
  - In this repo it is vendored under Podman dependencies, so it stabilizes behavior to semconv `v1.40.0` until vendor updates.

- **Risks**
  - Many entries are marked **Development/Beta**: semantic names/expected values may change upstream.
  - Sensitive-content leakage risk if callers record full GenAI prompts/messages/tool payloads/log originals.
  - High-cardinality explosion risk via dynamic labels/annotations/headers and unconstrained string values.
  - Helpers do minimal validation/sanitization; correctness (e.g., normalized HTTP methods, ISO codes, timestamp formats) is caller responsibility.

- **Study notes**
  - Treat this file as generated reference, not a place for manual edits.
  - For instrumentation audits, focus on:
    - whether callers choose low-cardinality attrs where recommended,
    - whether sensitive attrs are redacted/filtered,
    - whether enums vs free-form strings are used consistently,
    - whether stable vs development semconv fields are intentionally adopted.

### Chunk 3: `chunk-6704e8c0b1f7-00003-of-00003`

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
