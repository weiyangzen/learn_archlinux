# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/internal/ocmetric/metric.go

Source group: `group-034141-e62be16f04ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/internal/ocmetric/metric.go`

### Purpose
Bridges **OpenCensus metric model** (`go.opencensus.io/metric/metricdata`) into **OpenTelemetry SDK metric data** (`go.opentelemetry.io/otel/sdk/metric/metricdata`).  
Core entrypoint is `ConvertMetrics`, which converts a batch while aggregating per-metric conversion errors.

### Important symbols / behavior
- `ConvertMetrics(ocmetrics []*ocmetricdata.Metric) ([]metricdata.Metrics, error)`
  - Skips `nil` metrics.
  - Converts each metric via `convertAggregation`.
  - Returns partial success plus joined error (`errors.Join`) if any metric fails.
- `convertAggregation`
  - Dispatches OC descriptor types to:
    - `convertGauge[int64|float64]`
    - `convertSum[int64|float64]` (always cumulative + monotonic)
    - `convertHistogram`
    - `convertSummary`
- `convertNumberDataPoints`
  - Generic numeric path for gauge/sum.
  - Converts labels via `convertAttrs`, type-asserts point value to `N`, preserves `StartTime`/`Time`.
- `convertHistogram`
  - Expects `*ocmetricdata.Distribution`.
  - Maps bucket counts/exemplars via `convertBuckets`.
  - Copies bounds/sum/count; sets cumulative temporality.
- `convertExemplar`
  - Special-cases `AttachmentKeySpanContext` into trace/span IDs.
  - Other attachments become filtered attributes via `convertKV`.
  - Sorts filtered attributes deterministically.
- `convertSummary`
  - Expects `*ocmetricdata.Summary`.
  - Converts percentiles map to sorted OTEL quantiles via `convertQuantiles` (divides by 100).
- `convertAttrs`
  - Requires equal label key/value lengths.
  - Includes only `LabelValue.Present == true`.
- Error sentinels (`errAggregationType`, `errMismatchedValueTypes`, etc.) make failures classifiable.

### Dependencies
- Stdlib: `errors`, `fmt`, `math`, `reflect`, `strconv`, plus Go 1.21+ `cmp`/`slices`.
- OpenCensus: metric types and trace span context.
- OpenTelemetry: attribute APIs and SDK metric data structures.
- Uses generic type parameters extensively for numeric/slice helpers.

### Integration role
This is a **translation layer in vendored Moby code** for compatibility/migration paths where OC instrumentation/export payloads must be represented as OTEL SDK metrics. It normalizes types, temporality, attributes, and exemplar metadata for downstream OTEL processing/export.

### Risks / edge cases
- Partial conversion semantics: callers must handle “data returned + non-nil error”.
- Type mismatch handling depends on runtime type assertions (`p.Value.(N)`, distribution/summary pointer assertions).
- Integer coercion policy is lossy by design for unsigned types:
  - Large `uint`/`uint64` become strings to avoid overflow.
  - Unsigned slices always stringified.
- Counts are validated against negatives; invalid points are dropped with aggregated errors.
- `convertQuantiles` iterates map percentiles (unordered) but sorts output, so final order is stable.
- `complexToString` uses `FormatComplex(..., 64)` for both `complex64`/`complex128`; precision may be reduced for `complex128` textual representation.

### Study notes
- Good reference for robust adapter design:
  - explicit error taxonomy,
  - continue-on-error batch behavior,
  - deterministic sorting before output,
  - overflow-aware numeric conversion.
- If extending metric type support, update `convertAggregation` and ensure parity in error handling and temporality semantics.

