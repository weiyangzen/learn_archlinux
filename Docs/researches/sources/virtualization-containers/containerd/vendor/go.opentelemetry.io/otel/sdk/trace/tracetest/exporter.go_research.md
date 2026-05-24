# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/tracetest/exporter.go

Source group: `group-029086-5e500a86c859`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/tracetest/README.md`
- **Purpose:** Minimal package landing doc for `tracetest`; primarily points to Go package docs.
- **Important symbols/config:** No API details or configuration here.
- **Dependencies:** External docs badge (`pkg.go.dev`).
- **Integration role:** Acts as vendored metadata/documentation only.
- **Risks:** README is too sparse for local understanding; maintainers must read source/API docs directly.
- **Study notes:** Treat this file as a pointer, not design documentation.

### `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/tracetest/exporter.go`
- **Purpose:** Test exporters for OpenTelemetry SDK traces: one no-op exporter and one in-memory collector.
- **Important symbols/config:**
  - `NoopExporter` implements `trace.SpanExporter` and drops spans.
  - `InMemoryExporter` implements `trace.SpanExporter`, stores `SpanStubs` in `ss`.
  - `ExportSpans`, `Shutdown`, `Reset`, `GetSpans`.
  - Interface assertions ensure compile-time compatibility with `trace.SpanExporter`.
- **Dependencies:** `context`, `sync`, `go.opentelemetry.io/otel/sdk/trace`, local `SpanStubsFromReadOnlySpans`.
- **Integration role:** Useful in tests to verify emitted spans without real backends; `Shutdown` behavior clears state for in-memory variant.
- **Risks:**
  - Unbounded in-memory growth if `Reset`/`Shutdown` are not used in long-running tests.
  - `GetSpans` copies the top-level slice, but `SpanStub` fields may still reference shared underlying data.
- **Study notes:** Good fixture for deterministic tests; pair with assertions on `SpanStub` contents.

### `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/tracetest/recorder.go`
- **Purpose:** Span processor that records both started and ended spans for test inspection.
- **Important symbols/config:**
  - `SpanRecorder` with separate buffers: `started []ReadWriteSpan`, `ended []ReadOnlySpan`.
  - Methods: `OnStart`, `OnEnd`, `Started`, `Ended`, `Reset`, `Shutdown`, `ForceFlush`.
  - Uses `sync.RWMutex` for concurrent-safe reads/writes.
  - Implements `sdktrace.SpanProcessor` (asserted at compile time).
- **Dependencies:** `context`, `sync`, `go.opentelemetry.io/otel/sdk/trace`.
- **Integration role:** Attaches to tracer provider as a processor when tests need lifecycle-level visibility (start vs end events), not only exported batches.
- **Risks:**
  - Stores live `ReadWriteSpan` references for started spans; behavior depends on span lifecycle timing.
  - Memory can grow over many spans unless `Reset` is invoked.
  - `Shutdown`/`ForceFlush` are no-ops, which is fine for tests but unsuitable as production assumptions.
- **Study notes:** Use `Ended()` for stable post-completion assertions; `Started()` is useful for ordering/liveness checks.

### `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/tracetest/span.go`
- **Purpose:** Defines `SpanStub` test representation and conversions between SDK `ReadOnlySpan` and stub snapshots.
- **Important symbols/config:**
  - `SpanStub` includes core trace data: context, timing, attributes/events/links, status, drop counts, resource, instrumentation scope.
  - `SpanStubsFromReadOnlySpans`, `SpanStubFromReadOnlySpan`, `SpanStubs.Snapshots()`, `SpanStub.Snapshot()`.
  - Backward-compatibility field/method: deprecated `InstrumentationLibrary` mapped to `InstrumentationScope`.
  - `spanSnapshot` implements `tracesdk.ReadOnlySpan` by value-returning accessors.
- **Dependencies:** `time`, OTel `attribute`, `instrumentation`, `resource`, `sdk/trace`, `trace`.
- **Integration role:** Normalizes span data for deterministic test assertions and enables round-tripping back to `ReadOnlySpan`-like objects.
- **Risks:**
  - Conversions do not deep-copy nested slices/objects; potential aliasing/mutation leakage in tests.
  - `Snapshot()` falls back from empty `InstrumentationScope` to deprecated `InstrumentationLibrary`; mixed usage can mask migration issues.
  - `SpanStubsFromReadOnlySpans` returns `nil` for empty input (not empty slice), which may affect strict equality checks.
- **Study notes:** This file is the core data model for `tracetest`; understand its copy semantics before writing strict or concurrency-heavy tests.

