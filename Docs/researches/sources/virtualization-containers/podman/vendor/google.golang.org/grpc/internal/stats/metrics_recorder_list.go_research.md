# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/stats/metrics_recorder_list.go

Source group: `group-035973-488ea025ad1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/stats/labels.go`

**Purpose**
- Defines a tiny context-carried label container for internal gRPC metrics/telemetry enrichment.

**Important symbols / configuration**
- `type Labels struct { TelemetryLabels map[string]string }`: key-value labels payload.
- `type labelsKey struct{}`: unexported context key type to avoid collisions.
- `GetLabels(ctx) *Labels`: fetches `*Labels` from context, returns `nil` if absent/wrong type.
- `SetLabels(ctx, labels) context.Context`: stores labels via `context.WithValue`.

**Dependencies**
- Standard library `context` only.

**Integration role**
- Provides a shared mechanism for upstream tagging (`SetLabels`) and downstream metric/stats code (`GetLabels`) without direct coupling between components.

**Risks**
- `TelemetryLabels` map is mutable; shared references across call paths can cause accidental cross-component mutation.
- No merge/append semantics despite comment hint (“could also append”); later `SetLabels` overwrites prior value.

**Study notes**
- This file is intentionally minimal and relies on call-chain discipline.
- Good place to look when tracing label propagation bugs in stats/metrics pipelines.

---

## `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/stats/metrics_recorder_list.go`

**Purpose**
- Implements a fan-out metrics recorder that forwards metric recordings to all `stats.Handler`s that also implement experimental `MetricsRecorder`.
- Adds runtime validation for label cardinality and async reporter lifecycle aggregation.

**Important symbols / configuration**
- `MetricsRecorderList`:
  - Embeds `internal.EnforceMetricsRecorderEmbedding` (compile-time/internal API contract).
  - Holds `metricsRecorders []estats.MetricsRecorder`.
- `NewMetricsRecorderList(shs []stats.Handler)`: filters handlers by `estats.MetricsRecorder`.
- `verifyLabels(desc, labels...)`: panics if provided label count != required (`Labels + OptionalLabels`).
- Sync forwarding methods:
  - `RecordInt64Count`, `RecordInt64UpDownCount`, `RecordFloat64Count`,
  - `RecordInt64Histo`, `RecordFloat64Histo`, `RecordInt64Gauge`.
- Async path:
  - `RegisterAsyncReporter(reporter, metrics...) func()`: registers on all recorders, wraps callback, returns aggregated cleanup.
  - `defaultCleanUp`: executes all unregister functions.
  - `asyncRecorderWrapper`: allows only registered descriptors and validates labels in `RecordInt64AsyncGauge`.

**Dependencies**
- `google.golang.org/grpc/experimental/stats` (`estats`) for handles/descriptors/interfaces.
- `google.golang.org/grpc/stats` for handler source list.
- `google.golang.org/grpc/internal` for embedding contract and cleanup delegate hook.
- Standard `fmt` for panic message.

**Integration role**
- Bridge layer between generic gRPC stats handlers and experimental metrics API.
- Centralizes validation and multi-recorder fan-out so callers record once and propagate everywhere.
- Async cleanup delegate enables production behavior + test-time leak tracking hooks.

**Risks**
- Behavioral mismatch: comment says invalid-label records are “eaten”, but implementation `panic`s via `verifyLabels`; this is crash-prone if callers miscount labels.
- Partial async support in wrapper: only `RecordInt64AsyncGauge` is shown; if additional async metric types exist elsewhere, they are not validated/forwarded here.
- Descriptor identity keyed by pointer (`map[*MetricDescriptor]bool`): assumes stable pointer identity across registration/use.

**Study notes**
- High-value file for diagnosing metric emission failures and panics due to label mismatch.
- Check callsites for strict label ordering/count correctness before recorder invocation.
- Test hook via `internal.AsyncReporterCleanupDelegate` is key for lifecycle/leak tests.

---

## `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/stats/stats.go`

**Purpose**
- Provides composition of multiple `stats.Handler` instances into one unified handler.

**Important symbols / configuration**
- `type combinedHandler struct { handlers []stats.Handler }`.
- `NewCombinedHandler(handlers ...stats.Handler) stats.Handler`:
  - `0` handlers -> `nil`
  - `1` handler -> returns original directly
  - `>=2` -> wraps in `combinedHandler`.
- Methods (`TagRPC`, `HandleRPC`, `TagConn`, `HandleConn`) iterate handlers in order.
- `TagRPC`/`TagConn` chain context transformations (`ctx = h.Tag...`).

**Dependencies**
- Standard `context`.
- `google.golang.org/grpc/stats` interfaces/types.

**Integration role**
- Internal utility to safely combine instrumentation/middleware-like stats handlers while preserving handler ordering and context propagation.

**Risks**
- Ordering-sensitive behavior: later handlers observe context mutations from earlier handlers.
- No isolation/recovery: panic in one handler interrupts remaining handlers.
- Returns `nil` for empty input, so callers must tolerate nil handler semantics.

**Study notes**
- When debugging missing tags/attrs, inspect handler order and context mutation side effects.
- This is a straightforward composite pattern with deliberate zero/one optimization paths.

