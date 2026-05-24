# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp/internal/transform/metricdata.go

Source group: `group-034155-cb688f8791e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `attribute.go`
**Purpose**
- Converts OTel SDK attribute types (`attribute.Iterator`, `[]attribute.KeyValue`, `attribute.Value`) into OTLP protobuf common values (`cpb.KeyValue`, `cpb.AnyValue`).

**Important symbols / behavior**
- `AttrIter(iter)` and `KeyValues(attrs)` pre-size output slices and return `nil` for empty input (not empty slice).
- `KeyValue(kv)` maps key string + transformed value.
- `Value(v)` handles scalar and slice types: bool/int64/float64/string and their slice variants, plus `attribute.EMPTY`.
- Unknown value types fall back to `AnyValue_StringValue{StringValue: "INVALID"}`.
- Helpers `boolSliceValues`, `int64SliceValues`, `float64SliceValues`, `stringSliceValues` build `ArrayValue.Values`.

**Dependencies**
- `go.opentelemetry.io/otel/attribute`
- `go.opentelemetry.io/proto/otlp/common/v1` (`cpb`)

**Integration role**
- Core attribute adapter used by metric transformation paths (resource attrs, scope attrs, datapoint attrs, exemplar filtered attrs).

**Risks**
- Silent degradation on unsupported attribute type (`"INVALID"` string) can mask upstream type issues.
- `nil` vs empty slice semantics may affect downstream marshaling expectations.

**Study notes**
- Generated from shared template; fixes should happen in template source, not vendored output.
- Verify how downstream collector/exporter treats `"INVALID"` values during debugging.

## `error.go`
**Purpose**
- Provides structured error types for metric transformation, including per-metric context and aggregation of multiple transform errors.

**Important symbols / behavior**
- Sentinels: `errUnknownAggregation`, `errUnknownTemporality`.
- `errMetric` wraps an error with metric identity (`name`, `description`, `unit`) for actionable diagnostics.
- `multiErr` accumulates errors per datatype (`ScopeMetrics`, `Metrics`, etc.).
- `multiErr.append` flattens one level of nested `*multiErr` intentionally (no deep `errors.As` flattening).
- `multiErr.Unwrap` exposes chain one error at a time; `Is` checks first error in chain.

**Dependencies**
- Standard library: `errors`, `fmt`, `strings`
- OTLP metric proto type: `mpb.Metric`

**Integration role**
- Shared error surface for transform pipeline to return partial success + detailed failures.

**Risks**
- `Is`/`Unwrap` chain behavior is order-dependent; consumers may miss non-leading errors unless iterating/printing full message.
- Flattening is only one layer by design; misuse expectations could cause confusion.

**Study notes**
- Error formatting is optimized for batch diagnostics, not strict machine parsing.
- Useful pattern: report invalid metrics while continuing export of valid ones.

## `metricdata.go`
**Purpose**
- Main conversion layer from OTel SDK metricdata (`sdk/metric/metricdata`) into OTLP metrics protobuf structures for HTTP metric exporter.

**Important symbols / behavior**
- Top-level flow:
  - `ResourceMetrics` -> `ScopeMetrics` -> `Metrics` -> per-aggregation transforms.
- `metric(m)` dispatches on concrete aggregation types:
  - `Gauge`, `Sum`, `Histogram`, `ExponentialHistogram`, `Summary`.
  - Unknown aggregation returns `errUnknownAggregation`.
- Temporality handling:
  - `Temporality(t)` maps Delta/Cumulative; unknown => `AGGREGATION_TEMPORALITY_UNSPECIFIED` + error.
- Numeric datapoints/exemplars:
  - Generic functions over `int64 | float64` with runtime type switch to set protobuf oneof (`AsInt`/`AsDouble`).
- Time conversion:
  - `timeUnixNano(t)` clamps negative unix nanos to `0` (`max(0, t.UnixNano())`), returns `uint64`.
- Histogram/exponential histogram:
  - Converts count/sum/buckets/bounds/min/max (min/max only when optional value present).
- Summary path:
  - `SummaryDataPoints` + `QuantileValues`.

**Dependencies**
- `go.opentelemetry.io/otel/sdk/metric/metricdata`
- OTLP protos: common (`cpb`), metrics (`mpb`), resource (`rpb`)
- Internal helpers from same package: `AttrIter`, `KeyValues`, `Exemplars`, `multiErr`, `errMetric`
- Standard `time`, `fmt`

**Integration role**
- Central serializer/adapter bridging SDK-collected metrics into OTLP payload structures used by `otlpmetrichttp` exporter.
- Supports partial export: invalid metrics dropped, valid metrics retained, aggregated errors returned.

**Risks**
- Partial-failure behavior can hide dropped metrics if caller ignores returned errors.
- Temporality or unknown aggregation mismatches surface at runtime, not compile-time.
- `timeUnixNano` clamping to `0` can collapse invalid/ancient timestamps into epoch-like values.
- Generated vendored code: local edits are fragile and overwritten on regeneration/vendor updates.

**Study notes**
- This file defines most exporter-side semantic mapping; reading alongside OTLP metric proto definitions helps verify field intent.
- Error model (`multiErr` + `errMetric`) is key to understanding why exports may succeed with warnings/errors.

