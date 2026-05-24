# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/stats/metrics_recorder_list.go

Source group: `group-034458-471fe3116b67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/stats/labels.go`

- **Purpose**: Defines a lightweight context-carried label container (`Labels`) for internal telemetry/metrics tagging in gRPC internals.
- **Important symbols/configuration**:
  - `type Labels { TelemetryLabels map[string]string }`: key-value labels payload.
  - `type labelsKey struct{}`: unexported context key type to avoid collisions.
  - `GetLabels(ctx) *Labels`: typed lookup from context; returns `nil` if absent or wrong type.
  - `SetLabels(ctx, labels) context.Context`: stores pointer in context via `context.WithValue`.
- **Dependencies**: Only Go `context` package.
- **Integration role**: Shared utility for passing metric labels across call paths without expanding function signatures; expected to be read by downstream stats/metrics code.
- **Risks**:
  - Mutable map/pointer in context can be modified after insertion, causing cross-layer side effects.
  - `SetLabels` replaces prior value; no merge/append behavior despite comment hint.
- **Study notes**:
  - Track all callers of `SetLabels` to understand label ownership/lifecycle.
  - Check whether any code mutates `TelemetryLabels` after context propagation (potential data race if shared across goroutines).

---

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/stats/metrics_recorder_list.go`

- **Purpose**: Fan-out adapter that forwards metric recordings to all `experimental/stats.MetricsRecorder` implementations found among `stats.Handler`s, with label count validation and async reporter registration support.
- **Important symbols/configuration**:
  - `MetricsRecorderList`: holds `[]estats.MetricsRecorder`; embeds `internal.EnforceMetricsRecorderEmbedding`.
  - `NewMetricsRecorderList(shs []stats.Handler)`: filters handlers by `estats.MetricsRecorder`.
  - `verifyLabels(desc, labels...)`: panics when label count != `len(desc.Labels)+len(desc.OptionalLabels)`.
  - Synchronous record methods: `RecordInt64Count`, `RecordInt64UpDownCount`, `RecordFloat64Count`, `RecordInt64Histo`, `RecordFloat64Histo`, `RecordInt64Gauge`.
  - Async path:
    - `RegisterAsyncReporter(...) func()`: registers wrapped reporter on all recorders, returns combined unregister cleanup.
    - `asyncRecorderWrapper`: allows only descriptors declared at registration and validates labels before delegating `RecordInt64AsyncGauge`.
    - `internal.AsyncReporterCleanupDelegate(...)`: hook for test leak tracking/lifecycle instrumentation.
- **Dependencies**:
  - `google.golang.org/grpc/experimental/stats` (metric handles/descriptors/interfaces).
  - `google.golang.org/grpc/stats` (handler input type).
  - `google.golang.org/grpc/internal` (cleanup delegate + embedding enforcement).
  - `fmt` for panic message formatting.
- **Integration role**: Bridge layer between standard gRPC stats handlers and new experimental metrics interfaces; centralizes multi-recorder forwarding and guardrails.
- **Risks**:
  - **Behavioral mismatch**: file comment says invalid-label calls are “eaten,” but implementation **panics** (`verifyLabels`), which can crash process if misused.
  - Label validation requires exact count including optional labels; callers must always pass full positional label list.
  - Async descriptor allowlist silently drops unregistered descriptors, which may hide instrumentation bugs.
  - Multiple underlying recorders mean per-call fan-out cost; may matter on hot paths.
- **Study notes**:
  - Confirm contract of `optional labels` ordering/requirements in descriptor API.
  - Review who constructs label slices to ensure panic safety.
  - Check tests around `AsyncReporterCleanupDelegate` for lifecycle/leak expectations.

---

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/stats/stats.go`

- **Purpose**: Provides `NewCombinedHandler` to compose multiple `stats.Handler` instances into a single handler that sequentially delegates RPC/connection tagging and handling.
- **Important symbols/configuration**:
  - `combinedHandler { handlers []stats.Handler }`.
  - `NewCombinedHandler(handlers ...stats.Handler) stats.Handler`:
    - `0` handlers -> `nil`
    - `1` handler -> passthrough
    - `>1` handlers -> wrapper
  - Delegation methods: `TagRPC`, `HandleRPC`, `TagConn`, `HandleConn`.
  - `TagRPC`/`TagConn` thread context through each handler in order (`ctx = h.Tag...`).
- **Dependencies**: Go `context`, `google.golang.org/grpc/stats`.
- **Integration role**: Internal composition primitive enabling multiple stats middlewares to coexist where only one handler slot is available.
- **Risks**:
  - Ordering is significant: earlier handlers can mutate context seen by later ones.
  - No panic isolation; one handler panic aborts remaining handlers.
  - No nil-handler filtering; passing a nil element would panic on method call.
- **Study notes**:
  - Verify call sites maintain deterministic handler ordering.
  - Check whether handler implementations assume exclusive ownership of context keys or stats events.

