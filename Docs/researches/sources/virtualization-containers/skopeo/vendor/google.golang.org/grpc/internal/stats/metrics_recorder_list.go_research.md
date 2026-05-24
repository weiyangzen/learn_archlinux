# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/stats/metrics_recorder_list.go

Source group: `group-037729-f0fd84e3b56e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/stats/labels.go`

- **Purpose**: Minimal context-carried label container for internal gRPC metrics/telemetry plumbing.
- **Important symbols/configuration**:
  - `type Labels { TelemetryLabels map[string]string }`: mutable map of telemetry label key/value pairs.
  - `type labelsKey struct{}`: unexported context key type to avoid key collisions.
  - `GetLabels(ctx) *Labels`: typed lookup from `context.Context`, returns `nil` if absent/wrong type.
  - `SetLabels(ctx, labels) context.Context`: stores `*Labels` via `context.WithValue`.
- **Dependencies**: only Go `context` package.
- **Integration role**: shared utility for attaching label metadata in request/connection contexts so downstream stats handlers/recorders can read it.
- **Risks**:
  - `TelemetryLabels` map is mutable and shared by pointer; concurrent mutation can race unless callers copy/synchronize.
  - Overwrites existing value for same key; no merge/append behavior despite comment hint.
- **Study notes**:
  - Track call sites of `SetLabels`/`GetLabels` to confirm label lifecycle and mutation ownership.
  - Confirm whether callers defensively clone `map[string]string` before storing/reading.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/stats/metrics_recorder_list.go`

- **Purpose**: Fan-out adapter that forwards metric recordings to all `experimental/stats`-capable handlers, with label-count validation and async reporter registration support.
- **Important symbols/configuration**:
  - `MetricsRecorderList` embeds `internal.EnforceMetricsRecorderEmbedding` and holds `[]estats.MetricsRecorder`.
  - `NewMetricsRecorderList(shs []stats.Handler)`: filters handlers by `estats.MetricsRecorder` interface.
  - `verifyLabels(desc, labels...)`: panics when provided label count differs from required (`Labels + OptionalLabels` total).
  - Sync record methods: `RecordInt64Count`, `RecordInt64UpDownCount`, `RecordFloat64Count`, `RecordInt64Histo`, `RecordFloat64Histo`, `RecordInt64Gauge`.
  - `RegisterAsyncReporter(...) func()`: wraps reporter callbacks, restricts emitted async metrics to registered descriptors, aggregates unregister callbacks, then passes cleanup through `internal.AsyncReporterCleanupDelegate`.
  - `asyncRecorderWrapper.RecordInt64AsyncGauge(...)`: descriptor allowlist + label validation + delegate call.
- **Dependencies**:
  - `google.golang.org/grpc/experimental/stats` (`estats`) for metric handles/descriptors/interfaces.
  - `google.golang.org/grpc/stats` for base handler type.
  - `google.golang.org/grpc/internal` for testable cleanup delegate + embedding enforcement.
  - `fmt` for panic message formatting.
- **Integration role**:
  - Bridges legacy `stats.Handler` registration with newer experimental metrics APIs.
  - Centralizes multi-recorder fan-out and validation before backend-specific exporters run.
- **Risks**:
  - Validation behavior is **panic**, not “eat/ignore”; comment at top appears stale and can mislead expectations.
  - Optional labels are treated as required by pure count check (`len(labels)+len(optional)`), so callers must always pass full label list shape expected by descriptor design.
  - Async metric filtering keys on descriptor pointer identity (`map[*MetricDescriptor]bool`); semantically identical but distinct descriptor instances will be dropped.
  - Sequential fan-out means one slow/blocking recorder can delay all others.
- **Study notes**:
  - Verify descriptor contract in `experimental/stats` to confirm optional-label semantics and ordering.
  - Audit where these record methods are called to assess panic blast radius in production paths.
  - Check tests around `AsyncReporterCleanupDelegate` to understand leak-check instrumentation behavior.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/stats/stats.go`

- **Purpose**: Compose multiple `stats.Handler` instances into one handler with deterministic call ordering.
- **Important symbols/configuration**:
  - `combinedHandler{handlers []stats.Handler}`.
  - `NewCombinedHandler(handlers ...stats.Handler) stats.Handler`:
    - `0` handlers -> `nil`
    - `1` handler -> returns original directly
    - `>=2` -> returns `*combinedHandler`
  - Methods `TagRPC`, `HandleRPC`, `TagConn`, `HandleConn` forward to each handler in list order.
  - `TagRPC`/`TagConn` chain context by reassigning `ctx = h.Tag...(...)`.
- **Dependencies**:
  - Go `context`.
  - `google.golang.org/grpc/stats` interfaces/types.
- **Integration role**:
  - Lets gRPC internals/users register multiple stats concerns (tracing, metrics, logging, etc.) while exposing one handler entrypoint.
- **Risks**:
  - Handler order matters; earlier context mutations affect later handlers.
  - No panic isolation: one handler panic aborts downstream handlers.
  - No nil-element filtering in `handlers` slice; a nil handler would panic on method call.
- **Study notes**:
  - Validate call sites ensure non-nil handlers and deliberate ordering.
  - Consider whether failure isolation/wrapping is intentionally omitted for performance or simplicity.

