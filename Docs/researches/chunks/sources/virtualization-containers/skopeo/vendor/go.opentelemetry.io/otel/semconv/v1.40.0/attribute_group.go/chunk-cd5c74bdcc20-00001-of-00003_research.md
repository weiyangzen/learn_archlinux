## `attribute_group.go` (chunk `cd5c74bdcc20-00001-of-00003`)

- **Purpose**
  - Generated OpenTelemetry semantic conventions bindings for Go (`semconv/v1.40.0`).
  - Defines telemetry attribute keys plus typed helper constructors (`func X(val T) attribute.KeyValue`) for many domains.

- **Important symbols / configuration**
  - File header indicates **generated code** and **DO NOT EDIT**.
  - Package: `go.opentelemetry.io/otel/semconv/v1.40.0`.
  - Key pattern:
    - `const <Name>Key = attribute.Key("...")`
    - `func <Name>(val ...) attribute.KeyValue` wrapping `.String/.Int/.Bool/.Float64/.StringSlice`.
  - Enum pattern:
    - Prebuilt `attribute.KeyValue` vars (e.g., `CICDPipelineResultSuccess`, `CPUModeUser`), not Go enum types.
  - Dynamic-key helpers present (high-impact):
    - `ContainerLabel(key, val)` -> `container.label.<key>`
    - `DBOperationParameter(key, val)` -> `db.operation.parameter.<key>`
    - `DBQueryParameter(key, val)` -> `db.query.parameter.<key>`

- **Dependencies**
  - Only direct import in this chunk: `go.opentelemetry.io/otel/attribute`.
  - No runtime logic beyond value wrapping; no I/O, no network, no side effects.

- **Integration role**
  - Serves as a vendored compatibility layer so instrumented code can emit canonical OTel attribute names/types without hardcoding strings.
  - Broad domain coverage in this chunk: `android`, `app`, `artifact`, `aws`, `azure`, `browser`, `cassandra`, `cicd`, `client`, `cloud`, `cloudevents`, `cloudfoundry`, `code`, `container`, `cpu`, `db`, `deployment`, `destination`, `device`, `disk`, `dns`, `elasticsearch`, `enduser`, `error`, `exception`, `faas`, `feature_flag`, `file`, `gcp`, and start of `gen_ai`.

- **Risks / caveats**
  - Many attrs are marked **Development/Beta/Release_Candidate**: naming or semantics may change across semconv upgrades.
  - PII/sensitive fields are included (`device.id`, `enduser.id`, `exception.message`, potentially `db.query.text`), requiring strict data-governance controls.
  - Dynamic-key helpers can cause high cardinality and schema drift if keys are unbounded/user-derived.
  - Some fields expect pre-serialized JSON strings (not structured types), shifting validation burden to caller.
  - Chunk is partial; ends mid-`gen_ai` section (`GenAIEvaluationScoreLabelKey` comment), so full symbol set is incomplete here.

- **Study notes**
  - Treat this file as spec-surface mapping, not business logic.
  - For audits, focus on:
    - Which attrs are stable vs development.
    - Where sensitive values may be emitted.
    - Where dynamic key construction may break aggregation.
  - Next chunks should be checked for remaining namespaces and any additional dynamic/`any`-typed helpers (not yet visible in this partial view).
