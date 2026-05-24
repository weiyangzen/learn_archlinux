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
