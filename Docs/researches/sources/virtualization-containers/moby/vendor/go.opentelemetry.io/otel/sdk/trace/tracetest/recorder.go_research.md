# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/tracetest/recorder.go

Source group: `group-034201-c9bd076b3bf8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/tracetest/README.md`
- **Purpose**: Minimal package marker for `tracetest`; links Go package docs.
- **Important symbols/config**: No code or configuration; only package title and `pkg.go.dev` badge.
- **Dependencies**: External documentation endpoint (`pkg.go.dev`).
- **Integration role**: Acts as a discoverability entrypoint in vendored OpenTelemetry test helpers.
- **Risks**: Very low; sparse content means maintainers must read source files for behavior details.
- **Study notes**: Treat this README as navigational only, not behavioral documentation.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/tracetest/exporter.go`
- **Purpose**: Provides test exporters implementing `trace.SpanExporter`: a no-op exporter and an in-memory exporter.
- **Important symbols/config**:
- `NewNoopExporter`, `NoopExporter.ExportSpans`, `NoopExporter.Shutdown`: drop spans, always return `nil`.
- `NewInMemoryExporter`, `InMemoryExporter.ExportSpans`, `GetSpans`, `Reset`, `Shutdown`: capture/read/reset span snapshots.
- Interface assertions ensure compile-time conformance to `trace.SpanExporter`.
- **Dependencies**:
- `context`, `sync`.
- `go.opentelemetry.io/otel/sdk/trace` for exporter interface and `ReadOnlySpan`.
- Local conversion helper `SpanStubsFromReadOnlySpans` from `span.go`.
- **Integration role**: Used in tests to verify emitted spans without external backends; supports deterministic assertions via copied snapshots.
- **Risks**:
- In-memory storage can grow unbounded in long-running/high-volume tests unless `Reset` is used.
- `Shutdown` clears stored spans, so post-shutdown assertions may unexpectedly see empty data.
- **Study notes**: `GetSpans` returns a copy of the slice (good for test isolation), and mutex locking makes concurrent export/assert patterns safe.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/tracetest/recorder.go`
- **Purpose**: Implements a span processor (`sdktrace.SpanProcessor`) that records started and ended spans for test inspection.
- **Important symbols/config**:
- `SpanRecorder` with separate buffers and locks for `started` and `ended`.
- `OnStart` records `ReadWriteSpan`; `OnEnd` records `ReadOnlySpan`.
- `Started()` and `Ended()` return copied slices.
- `Reset()` clears both buffers while holding both write locks.
- `Shutdown` and `ForceFlush` are intentional no-ops.
- **Dependencies**:
- `context`, `sync`.
- `go.opentelemetry.io/otel/sdk/trace` as `sdktrace`.
- **Integration role**: Hooks into tracer provider pipelines to validate lifecycle events (start/end capture) without exporting.
- **Risks**:
- Recorded slices retain span references; heavy test suites may accumulate memory if not reset.
- `Reset` lock ordering is fixed (`startedMu` then `endedMu`); safe here but worth preserving if code evolves.
- **Study notes**: Distinguishes mutable start-time span handles from immutable end-time snapshots, useful for lifecycle-specific assertions.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/tracetest/span.go`
- **Purpose**: Defines `SpanStub` and adapters to convert between OpenTelemetry `ReadOnlySpan` and test-friendly snapshot structs.
- **Important symbols/config**:
- `SpanStubs` collection type plus helpers `SpanStubsFromReadOnlySpans` and `Snapshots`.
- `SpanStub` captures key span data: identity, timing, attrs/events/links, drop counters, status, resource, instrumentation scope/library.
- `SpanStubFromReadOnlySpan` performs field-by-field extraction.
- `Snapshot()` creates `spanSnapshot` implementing `tracesdk.ReadOnlySpan`.
- Backward compatibility path: deprecated `InstrumentationLibrary` retained; fallback logic chooses library when scope is empty.
- `spanSnapshot` embeds `tracesdk.ReadOnlySpan` to satisfy private interface behavior and exposes all accessor methods.
- **Dependencies**:
- `time`.
- OTel packages: `attribute`, `sdk/instrumentation`, `sdk/resource`, `sdk/trace`, `trace`.
- **Integration role**: Core normalization layer used by in-memory test exporters/recorders to make spans assertable and serializable-like in tests.
- **Risks**:
- Snapshot stores slices and resource pointers directly; if underlying data is mutated elsewhere, assertions may observe changes (shallow-copy semantics).
- Dual instrumentation fields can cause ambiguity if both are set inconsistently.
- **Study notes**: This file is the canonical place to understand what span surface area tests can assert in this vendored helper; verify copy-depth assumptions before relying on immutability in complex tests.

