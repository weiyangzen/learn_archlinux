# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc/internal/transform/metricdata.go

Source group: `group-034149-9e4d3721ae05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `attribute.go`

**Purpose**
- Converts OpenTelemetry SDK attributes (`attribute.Iterator`, `[]attribute.KeyValue`, `attribute.Value`) into OTLP Common protobuf structures (`*cpb.KeyValue`, `*cpb.AnyValue`).

**Important symbols / configuration**
- `AttrIter(iter attribute.Iterator) []*cpb.KeyValue`: iterator-based conversion with preallocation via `iter.Len()`.
- `KeyValues(attrs []attribute.KeyValue) []*cpb.KeyValue`: slice-based conversion.
- `KeyValue(kv attribute.KeyValue) *cpb.KeyValue`: key + delegated value conversion.
- `Value(v attribute.Value) *cpb.AnyValue`: type-switch mapping for scalar and slice types.
- `boolSliceValues`, `int64SliceValues`, `float64SliceValues`, `stringSliceValues`: build OTLP `ArrayValue` elements.

**Dependencies**
- `go.opentelemetry.io/otel/attribute` for input types and type tags.
- `go.opentelemetry.io/proto/otlp/common/v1` (`cpb`) for OTLP wire-model.

**Integration role**
- Foundational utility layer used by metric transform code for resource attributes, scope attributes, datapoint attributes, and exemplar filtered attributes.

**Risks**
- Unknown/unsupported attribute types are encoded as `"INVALID"` string (lossy fallback).
- `attribute.EMPTY` yields an `AnyValue` with unset `Value` field; downstream consumers must tolerate unset.
- Generated file (`DO NOT MODIFY`): fixes must happen in source template.

**Study notes**
- Nil-on-empty behavior is consistent across helpers, reducing serialized payload size.
- Preallocation patterns reduce allocations in hot export paths.

---

## `error.go`

**Purpose**
- Defines structured error types for metric transformation, including per-metric context and grouped multi-error reporting.

**Important symbols / configuration**
- Sentinels: `errUnknownAggregation`, `errUnknownTemporality`.
- `errMetric`: wraps an error with metric identity (`name`, `description`, `unit`) for actionable diagnostics.
- `multiErr`:
  - `append(err error)`: one-level flattening for nested `*multiErr`.
  - `errOrNil()`: returns `nil` when no errors accumulated.
  - `Error()`: formatted multi-line report with datatype scope.
  - `Unwrap()` / `Is()`: supports chained matching semantics.

**Dependencies**
- Stdlib `errors`, `fmt`, `strings`.
- `mpb.Metric` for contextualizing invalid metric errors.

**Integration role**
- Used by transformation pipeline to return partial success plus aggregated failure details instead of failing the whole export unit immediately.

**Risks**
- `multiErr.Is` checks only the first error via custom unwrap pattern; matching still works through chain but ordering matters.
- Flattening is intentionally shallow; deeply wrapped `multiErr` nodes are not recursively flattened.

**Study notes**
- Design favors observability and resilience: keep valid transformed data while surfacing all encountered invalid inputs.

---

## `metricdata.go`

**Purpose**
- Core conversion pipeline from SDK metricdata model (`sdk/metric/metricdata`) to OTLP Metrics protobuf model (`otlp/metrics/v1`).

**Important symbols / configuration**
- Top-level flow:
  - `ResourceMetrics` → `ScopeMetrics` → `Metrics` → `metric(...)`.
- Data-type mapping:
  - `Gauge`, `Sum`, `Histogram`, `ExponentialHistogram`, `Summary`.
- Point/value helpers:
  - `DataPoints`, `HistogramDataPoints`, `ExponentialHistogramDataPoints`, `SummaryDataPoints`, `QuantileValues`, `Exemplars`.
- Semantic conversion:
  - `Temporality(...)` maps SDK temporality to OTLP enum; unknown returns `...UNSPECIFIED` + error.
  - `timeUnixNano(...)` clamps negatives to `0` before `uint64` cast.

**Dependencies**
- `go.opentelemetry.io/otel/sdk/metric/metricdata` input model.
- OTLP protobuf packages:
  - `common/v1` (`cpb`) for instrumentation scope.
  - `metrics/v1` (`mpb`) for metric payload.
  - `resource/v1` (`rpb`) for resource wrapper.
- Internal helpers from sibling files: `AttrIter`, `KeyValues`, `multiErr`, error sentinels.

**Integration role**
- This is the central serializer for OTLP metric gRPC exporter internals; every exported metric passes through these transforms before wire encoding.

**Risks**
- Unknown aggregation types are dropped (`Metrics` skips invalid metric after wrapping error).
- Unknown temporality causes errors for Sum/Histogram/ExponentialHistogram and can produce partial output.
- `timeUnixNano` comment notes undefined behavior outside int64 ns range (very old/far-future times).
- Numeric value extraction uses runtime type assertion on generic value (`any(...).(type)`); limited to `int64|float64` as intended, but correctness depends on constrained type parameters.
- Generated file: direct edits are overwritten.

**Study notes**
- Error strategy is intentionally “partial transform + aggregated errors,” useful for robust exporters.
- Attribute/exemplar conversion is consistently reused, keeping metric and exemplar metadata encoding aligned.
- `min/max` optional values in histogram types are only emitted when present, preserving sparse semantics.

