# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/otelconv/metric.go

Source group: `group-029092-3ddacb6c1d5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/otelconv/metric.go`

**Purpose**
- Generated OpenTelemetry semantic-convention bindings for SDK self-observability metrics in the `otel` namespace.
- Provides typed wrappers around OTel metric instruments plus helper attribute builders, so callers emit standardized metric names/units/descriptions and attribute keys.

**Important symbols / configuration**
- Attribute enums:
  - `ErrorTypeAttr` (`_OTHER` fallback)
  - `ComponentTypeAttr` (SDK processor/exporter/reader component kinds)
  - `SpanParentOriginAttr` (`none|local|remote`)
  - `SpanSamplingResultAttr` (`DROP|RECORD_ONLY|RECORD_AND_SAMPLE`)
- Instrument wrapper types (pattern repeated):
  - Constructors `New*` (e.g., `NewSDKExporterSpanExported`, `NewSDKMetricReaderCollectionDuration`)
  - Metadata accessors: `Inst()`, `Name()`, `Unit()`, `Description()`
  - Writers: `Add/AddSet` for counters/updowncounters, `Record/RecordSet` for histograms
  - Attribute helpers `Attr*` for semconv keys
- Perf detail:
  - `addOptPool` / `recOptPool` (`sync.Pool`) reuse option slices to reduce allocations when attributes are present.
- Nil-meter behavior:
  - Every constructor returns a `noop` instrument if `metric.Meter` is `nil`.

**Dependencies**
- Standard: `context`, `sync`
- OTel: `go.opentelemetry.io/otel/attribute`, `.../metric`, `.../metric/noop`

**Integration role**
- Sits in vendored `containerd` dependency tree; intended for SDK/exporter/processor internals to report telemetry pipeline health:
  - export counts/inflight (`log`, `span`, `metric_data_point`)
  - export duration (`otel.sdk.exporter.operation.duration`)
  - reader collection duration
  - processor processed/queue size/capacity
  - span lifecycle (`started`, `live`)
- Enforces naming consistency and semconv alignment through generated constants/methods.

**Risks**
- Generated vendored code: local edits are fragile and overwritten by dependency updates.
- Semantic requirements in comments (e.g., when `error.type` must/must not be set) are not runtime-enforced; correctness depends on caller discipline.
- Potential cardinality blowups if callers feed high-cardinality values into `otel.component.name` or `server.address`.
- Constructors append default options even when custom options are passed; depending on OTel option resolution order, defaults may override caller intent for description/unit.
- Nil meter silently no-ops; can hide instrumentation wiring issues.

**Study notes**
- Treat this file as API surface, not business logic.
- For usage tracing, search call sites of `NewSDK*` constructors and verify:
  - correct success/failure classification via `error.type`
  - queue/drop semantics (`queue_full`, rejected counts) match comments
  - observable instruments (`...QueueSize/Capacity`) are paired with proper callbacks elsewhere.

