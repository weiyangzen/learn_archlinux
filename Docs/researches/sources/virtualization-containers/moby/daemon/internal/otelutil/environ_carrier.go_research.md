# Research: sources/virtualization-containers/moby/daemon/internal/otelutil/environ_carrier.go

Source group: `group-032479-98f6920fa055`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/internal/otelutil/baggage.go`
- **Purpose**: Helper constructors for OTel baggage and baggage members, with fail-fast behavior for invalid static metadata.
- **Important symbols/config**
  - `TriggerKey = "trigger"`: conventional baggage key to annotate what initiated a path.
  - `MustNewBaggage(members ...baggage.Member)`: wraps `baggage.New`.
  - `MustNewMemberRaw(key, value string)`: wraps `baggage.NewMemberRaw`.
  - Both log with `Fatal` on error.
- **Dependencies**
  - `go.opentelemetry.io/otel/baggage`
  - `github.com/containerd/log`
  - `context.Background()` for logger context
- **Integration role**
  - Centralizes creation of baggage metadata used by tracing in daemon internals.
  - Encourages constant/static baggage values (explicit “do not use dynamic values” warning).
- **Risks**
  - “Must” behavior is process-fatal, not recoverable; a bad key/value can terminate daemon flow.
  - Comment says “panics,” implementation uses fatal logging (likely exits); semantic mismatch is worth noting.
  - If misused with user input/dynamic strings, reliability risk is high.
- **Study notes**
  - Find callsites of `TriggerKey` and `MustNew*` to map which code paths are tagged in telemetry.
  - Verify whether fatal-on-init is intentional policy versus legacy convenience.

## `sources/virtualization-containers/moby/daemon/internal/otelutil/environ_carrier.go`
- **Purpose**: Minimal text-map carrier bridging OTel trace context to/from environment variables.
- **Important symbols/config**
  - Internal keys: `traceparent`, `tracestate`.
  - Env vars: `TRACEPARENT`, `TRACESTATE`.
  - `EnvironCarrier{TraceParent, TraceState}` with `Get/Set/Keys`.
  - `Environ()`: emits `[]string` in `KEY=value` form for process env injection.
  - `PropagateFromEnvironment()`: reads current process env into carrier.
- **Dependencies**
  - `os.Getenv`
  - OTel key naming conventions (W3C trace context via comments/spec links)
- **Integration role**
  - Supports trace propagation across process boundaries where env vars are the transport.
  - Likely used when daemon spawns subprocesses and wants distributed trace continuity.
- **Risks**
  - Only supports two fields; no baggage propagation here.
  - Ignores unknown keys silently (by design), which can hide misconfiguration.
  - Env-based propagation can be dropped/overwritten by intermediate launch layers.
- **Study notes**
  - Check where `Environ()` output is appended to child process env.
  - Confirm extraction/injection uses matching key casing (`traceparent` vs `TRACEPARENT`) at boundaries.

## `sources/virtualization-containers/moby/daemon/internal/otelutil/provider.go`
- **Purpose**: Build tracer provider with BuildKit exporter auto-detection, optional no-op fallback, and baggage-to-span copying.
- **Important symbols/config**
  - `NewTracerProvider(ctx, allowNoop)` returns `(trace.TracerProvider, shutdownFn)`.
  - `detect.NewSpanExporter(ctx)`: exporter discovery.
  - `detect.IsNoneSpanExporter(exp)`: explicit “none configured” check.
  - Provider config:
    - `sdktrace.WithResource(resource.Default())`
    - `sdktrace.WithSyncer(detect.Recorder)` (extra synchronous recorder path)
    - `sdktrace.WithBatcher(exp)` (main exporter batching)
    - `sdktrace.WithSpanProcessor(baggagecopy.NewSpanProcessor(func(...) bool { return true }))` (copies all baggage members to spans)
- **Dependencies**
  - BuildKit tracing detect package
  - OTel SDK trace/resource and contrib `baggagecopy`
  - OTel noop provider
  - containerd logging
- **Integration role**
  - Main trace bootstrap point for daemon internals; decides real tracing vs noop.
  - Standardizes shutdown handling by returning a shutdown function.
- **Risks**
  - If exporter init fails and `allowNoop == false`, function continues; behavior then depends on `exp` value (potential nil/invalid exporter path).
  - Copying **all** baggage members to spans may increase cardinality and leak sensitive baggage into span attributes.
  - Uses default resource only; service identity quality may depend on external env/config.
- **Study notes**
  - Inspect callers to see when `allowNoop` is false and what guarantees exist.
  - Review `detect.Recorder` role (debug/side-channel/export duplication) and overhead expectations.
  - Audit baggage content sources for PII/sensitive data risk.

## `sources/virtualization-containers/moby/daemon/internal/otelutil/status.go`
- **Purpose**: Small helper to map Go `error` to OTel span error recording/status.
- **Important symbols/config**
  - `RecordStatus(span, err)`:
    - no-op on `nil` error
    - on error: `span.RecordError(err)` + `span.SetStatus(codes.Error, err.Error())`
- **Dependencies**
  - `go.opentelemetry.io/otel/trace`
  - `go.opentelemetry.io/otel/codes`
- **Integration role**
  - Promotes consistent span error handling across daemon tracing code.
- **Risks**
  - Uses raw `err.Error()` as status description; may expose internal/sensitive error text.
  - Nil span handling is not guarded (assumes valid span object from caller).
- **Study notes**
  - Check whether higher-level error sanitization exists before calling this helper.
  - Compare with OTel semantic conventions used elsewhere for error attributes/status consistency.

