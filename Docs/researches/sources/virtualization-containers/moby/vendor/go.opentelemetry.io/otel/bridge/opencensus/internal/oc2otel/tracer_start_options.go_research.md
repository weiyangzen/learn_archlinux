# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/internal/oc2otel/tracer_start_options.go

Source group: `group-034140-f4b5a863b9d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/internal/oc2otel/attributes.go`

**Purpose**
- Converts OpenCensus span attributes into OpenTelemetry `attribute.KeyValue` form.
- Provides conversion from both `[]octrace.Attribute` and `map[string]any`.

**Important symbols / behavior**
- `Attributes(attr []octrace.Attribute) []attribute.KeyValue`
  - Preallocates exact-length output and converts each element by key/value.
- `AttributesFromMap(attr map[string]any) []attribute.KeyValue`
  - Preallocates capacity, appends converted entries (map iteration order is non-deterministic).
- `AttributeValue(ocval any) attribute.Value`
  - Supports only `bool`, `int64`, `float64`, `string`.
  - Fallback for unsupported types is `attribute.StringValue("unknown")`.

**Dependencies**
- `go.opencensus.io/trace` for OC attribute type.
- `go.opentelemetry.io/otel/attribute` for OTel key/value types.

**Integration role**
- Core data-shape bridge used by the OpenCensus→OpenTelemetry adapter path when spans/events/metadata carry attributes.

**Risks / caveats**
- Type loss: unsupported attribute types collapse to `"unknown"` rather than preserving value.
- Potential semantic loss for numerics not exactly `int64`/`float64` (e.g., `int`, `uint`, slices, structs).
- Non-deterministic ordering from `map[string]any` may affect tests or downstream comparisons.

**Study notes**
- If extending compatibility, this file is the primary place to add broader type handling.
- Audit call sites to confirm whether `"unknown"` fallback is acceptable or should become an error/log signal.

---

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/internal/oc2otel/span_context.go`

**Purpose**
- Converts OpenCensus `SpanContext` into OpenTelemetry `trace.SpanContext`.

**Important symbols / behavior**
- `SpanContext(sc octrace.SpanContext) trace.SpanContext`
  - Maps sampled bit to `trace.FlagsSampled`.
  - Converts IDs directly via type conversion:
    - `trace.TraceID(sc.TraceID)`
    - `trace.SpanID(sc.SpanID)`
  - Copies OC tracestate entries, reverses them, then inserts into OTel `TraceState`.

**Dependencies**
- `go.opencensus.io/trace`
- `go.opentelemetry.io/otel/trace`
- stdlib `slices` (clone/reverse)

**Integration role**
- Preserves distributed-tracing identity and tracestate across bridge boundaries; essential for parent/child continuity and propagation coherence.

**Risks / caveats**
- `TraceState.Insert` errors are ignored (`tsOtel, _ = ...`), so invalid entries are silently dropped/altered.
- Reversal logic implies ordering reconciliation between OC and OTel expectations; correctness depends on both specs/implementations.
- No explicit remote-context flag handling is visible in this snippet.

**Study notes**
- Verify why reverse-before-insert is required (likely order semantics in `Insert`), especially if upgrading OTel/OC versions.
- Consider whether silent tracestate insert failures should be observable for debugging.

---

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/internal/oc2otel/tracer_start_options.go`

**Purpose**
- Translates OpenCensus span start options into OpenTelemetry span start options.

**Important symbols / behavior**
- `StartOptions(optFuncs []octrace.StartOption) ([]trace.SpanStartOption, error)`
  - Applies all OC `StartOption` funcs into one `octrace.StartOptions` accumulator.
  - Maps OC `SpanKind` to OTel `trace.WithSpanKind(...)` for `Client`, `Server`, `Unspecified`.
  - Returns error for non-nil OC sampler: `unsupported sampler: %v`.

**Dependencies**
- `go.opencensus.io/trace`
- `go.opentelemetry.io/otel/trace`
- stdlib `fmt`

**Integration role**
- Bridge entry point for span creation semantics; controls what OC start-time intent survives in OTel tracer calls.

**Risks / caveats**
- Sampler incompatibility is explicit; callers must handle returned error or lose expected sampling behavior.
- Only span kind and sampler are addressed here; other OC options may be ignored if present in OC API.
- Error includes sampler string formatting, but no structured error typing for programmatic handling.

**Study notes**
- Check upstream caller behavior: whether it logs, drops, or retries when sampler is unsupported.
- If feature parity is needed, this file is where additional OC start options should be mapped.

