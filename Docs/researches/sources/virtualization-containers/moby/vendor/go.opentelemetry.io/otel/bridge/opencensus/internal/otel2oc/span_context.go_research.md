# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/internal/otel2oc/span_context.go

Source group: `group-034142-3e943d0add1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/internal/otel2oc/span_context.go`

**Purpose**
- Implements `SpanContext(sc trace.SpanContext) octrace.SpanContext`, converting OpenTelemetry span context into OpenCensus format for interoperability in the OTel↔OC bridge.

**Important symbols / configuration**
- `SpanContext(sc trace.SpanContext) octrace.SpanContext`
  - Maps IDs directly:
    - `trace.TraceID` -> `octrace.TraceID`
    - `trace.SpanID` -> `octrace.SpanID`
  - Sampling bit handling:
    - If `sc.IsSampled()` is true, sets `octrace.TraceOptions` to `0x1`.
    - Comment notes OpenCensus lacks direct setter API for sampled flag.
  - Tracestate conversion:
    - Iterates OTel tracestate with `Walk`.
    - Builds `[]tracestate.Entry` and calls `tracestate.New(nil, entries...)`.
    - Returned error is intentionally ignored (`tsOc, _ := ...`).

**Dependencies**
- OpenCensus:
  - `go.opencensus.io/trace`
  - `go.opencensus.io/trace/tracestate`
- OpenTelemetry:
  - `go.opentelemetry.io/otel/trace`

**Integration role**
- Internal adapter in vendored bridge package (`internal/otel2oc`), likely used wherever OTel-originated context must be emitted/consumed through OpenCensus APIs in Moby’s vendored telemetry stack.

**Risks / edge cases**
- Ignores error from `tracestate.New(...)`; malformed/invalid entries could silently degrade tracestate fidelity.
- Hardcoded `0x1` sampled flag relies on OpenCensus trace options bit semantics; if upstream semantics changed, this would be fragile.
- No explicit handling for remote/local flags or additional trace flags beyond sampled (if present in source context).

**Study notes**
- Useful file to understand cross-ecosystem context mapping boundaries (IDs, flags, tracestate).
- Pair with reverse converter (`oc2otel`) and caller sites to verify round-trip behavior and whether ignored tracestate errors are acceptable in practice.

