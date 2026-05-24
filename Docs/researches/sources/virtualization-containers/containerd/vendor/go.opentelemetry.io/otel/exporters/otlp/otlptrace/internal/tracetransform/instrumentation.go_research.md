# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/internal/tracetransform/instrumentation.go

Source group: `group-029055-d3d90146f561`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `attribute.go`
- **Purpose:** Converts OpenTelemetry SDK attributes (`attribute.KeyValue`, `attribute.Value`, iterators, resource attrs) into OTLP protobuf `commonpb.KeyValue`/`AnyValue` structures.
- **Important symbols/configuration:** `KeyValues`, `Iterator`, `ResourceAttributes`, `KeyValue`, `Value`; typed slice helpers (`boolSliceValues`, `int64SliceValues`, `float64SliceValues`, `stringSliceValues`).
- **Behavior details:** Returns `nil` for empty input collections; maps scalar and slice attribute types to OTLP `AnyValue` oneof variants; `attribute.EMPTY` leaves `AnyValue.Value` unset; unknown type falls back to string `"INVALID"`.
- **Dependencies:** `go.opentelemetry.io/otel/attribute`, `go.opentelemetry.io/otel/sdk/resource`, OTLP proto `common/v1`.
- **Integration role:** Core conversion utility reused by span/resource/instrumentation transforms; all higher-level exporters depend on these canonical attribute mappings.
- **Risks:** Silent `"INVALID"` fallback may hide upstream type mismatches; unset value for `EMPTY` may have backend-specific interpretation; conversion allocates new protobuf objects for every value (cost under high-cardinality telemetry).
- **Study notes:** Verify OTLP/back-end handling of unset `AnyValue` and `"INVALID"` sentinel; check whether newer attribute types (if introduced upstream) require updates here.

### `instrumentation.go`
- **Purpose:** Converts SDK instrumentation scope metadata into OTLP `InstrumentationScope`.
- **Important symbols/configuration:** `InstrumentationScope(il instrumentation.Scope)`.
- **Behavior details:** Returns `nil` for zero-value scope; maps `Name`, `Version`, and scope attributes via `Iterator`; does not set schema URL here (handled by caller in `ScopeSpans.SchemaUrl`).
- **Dependencies:** `go.opentelemetry.io/otel/sdk/instrumentation`, OTLP proto `common/v1`, local `Iterator`.
- **Integration role:** Used by span grouping code when building `ScopeSpans` blocks; ensures scope identity/metadata is serialized once per scope group.
- **Risks:** Zero-value scope drops scope payload entirely (intentional, but can reduce observability metadata); schema URL split across layers can cause confusion if changed inconsistently.
- **Study notes:** Track how zero-value scopes are produced upstream and whether any pipeline expects non-nil empty scopes.

### `resource.go`
- **Purpose:** Wraps SDK `resource.Resource` into OTLP `resourcepb.Resource`.
- **Important symbols/configuration:** `Resource(r *resource.Resource)`.
- **Behavior details:** `nil` input returns `nil`; otherwise only sets `Attributes` from `ResourceAttributes`.
- **Dependencies:** `go.opentelemetry.io/otel/sdk/resource`, OTLP proto `resource/v1`, local `ResourceAttributes`.
- **Integration role:** Called from span export transformation to populate `ResourceSpans.Resource`.
- **Risks:** Minimal wrapper; relies entirely on attribute transform correctness; any resource schema/version semantics are handled outside this function.
- **Study notes:** Confirm schema URL propagation path (in `span.go`, `ResourceSpans.SchemaUrl` comes from `sd.Resource().SchemaURL()`).

### `span.go`
- **Purpose:** Main transformation path from SDK `ReadOnlySpan` data to OTLP trace payload (`ResourceSpans`/`ScopeSpans`/`Span`).
- **Important symbols/configuration:** `Spans`, `span`, `clampUint32`, `status`, `links`, `buildSpanFlagsWith`, `spanEvents`, `spanKind`.
- **Behavior details:**  
  - Groups spans first by resource equivalence (`attribute.Distinct`) and then instrumentation scope.  
  - Builds `ResourceSpans` and `ScopeSpans` incrementally, reusing map entries.  
  - Converts IDs, status, timings, attributes/events/links, dropped counts, parent span ID, and flags.  
  - Uses `max(0, unixNano)` before `uint64` cast; dropped counters are clamped to `uint32`.
- **Dependencies:** SDK trace (`tracesdk`), trace API (`trace`), status codes (`codes`), instrumentation scope type, OTLP trace proto `trace/v1`, local attribute/resource/instrumentation transformers.
- **Integration role:** Central exporter serializer stage before OTLP transport; this is where semantic fidelity and grouping shape of exported traces are decided.
- **Risks:**  
  - Map iteration order for final `[]*ResourceSpans` is non-deterministic (possible output ordering variance).  
  - Grouping key includes full `instrumentation.Scope`; equality semantics depend on struct comparability/content stability.  
  - Unknown span kind/status default to unspecified/unset, which may mask instrumentation issues.  
  - Allocation-heavy path (many appended protobuf structs) under high throughput.
- **Study notes:**  
  - Review `buildSpanFlagsWith` against OTLP span flags spec changes.  
  - Validate downstream tolerance for unordered `ResourceSpans`.  
  - Confirm Go version/toolchain provides `max` builtin used in timestamp normalization.

