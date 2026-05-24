# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/stats/metrics_recorder_list.go

Source group: `group-029241-fdea7b5c8b6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/stats/labels.go`

- **Purpose**: Defines a small context-carried label container (`Labels`) for telemetry/metrics enrichment inside gRPC internal stats flow.
- **Important symbols/configuration**:
  - `type Labels { TelemetryLabels map[string]string }`: free-form key/value labels.
  - `type labelsKey struct{}`: unexported context key type to avoid collisions.
  - `GetLabels(ctx) *Labels`: typed read from context; returns `nil` if missing/wrong type.
  - `SetLabels(ctx, labels) context.Context`: stores pointer via `context.WithValue`.
- **Dependencies**: only Go `context`.
- **Integration role**: shared plumbing for other internal stats/metrics code that needs request-scoped telemetry labels without changing method signatures.
- **Risks**:
  - Stores a pointer to a mutable map; concurrent mutation of `TelemetryLabels` can race.
  - `WithValue` layering can accumulate multiple values if repeatedly set in deep call chains.
- **Study notes**:
  - Look for call sites of `SetLabels`/`GetLabels` to see label lifecycle and whether maps are copied or mutated in place.

---

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/stats/metrics_recorder_list.go`

- **Purpose**: Multiplexes metric recording to all `experimental/stats.MetricsRecorder` implementations discovered from `[]stats.Handler`, with label-count validation and async reporter fan-out.
- **Important symbols/configuration**:
  - `MetricsRecorderList` with `metricsRecorders []estats.MetricsRecorder`.
  - `NewMetricsRecorderList(shs []stats.Handler)`: filters handlers by `estats.MetricsRecorder` type assertion.
  - `verifyLabels(desc, labels...)`: enforces exact count `len(desc.Labels)+len(desc.OptionalLabels)`; panics on mismatch.
  - `Record*` methods: validate, then forward to each recorder.
  - `RegisterAsyncReporter(...)`: registers wrapped reporter on each recorder, builds unified unregister function, passed through `internal.AsyncReporterCleanupDelegate(...)`.
  - `asyncRecorderWrapper`: only allows async gauge emission for descriptors explicitly registered; silently drops others.
- **Dependencies**:
  - `google.golang.org/grpc/experimental/stats` (metric handles/descriptors/interfaces).
  - `google.golang.org/grpc/stats` (handler source list).
  - `google.golang.org/grpc/internal` (embedding enforcement + async cleanup delegate hook).
  - `fmt` for panic formatting.
- **Integration role**: bridge between legacy gRPC `stats.Handler` pipeline and newer experimental metrics API, enabling multiple backends to receive identical metric events.
- **Risks**:
  - **Comment/behavior mismatch**: type comment says it “eats” bad label calls, but implementation panics; this can crash process on instrumentation bugs.
  - Label validation uses exact combined label count, so optional-label omission is not tolerated at call site unless caller pads accordingly.
  - `descriptorsMap` keyed by pointer identity; logically identical descriptors with different pointers would be rejected in async wrapper.
  - Unified cleanup executes all unregister funcs sequentially; no panic protection if one unregister panics.
- **Study notes**:
  - Verify expected semantics of `OptionalLabels` in upstream `experimental/stats` docs/tests.
  - Inspect where `internal.AsyncReporterCleanupDelegate` is overridden in tests/leak checks.

---

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/stats/stats.go`

- **Purpose**: Provides a combinator to compose multiple `stats.Handler` values into one handler that gRPC can install.
- **Important symbols/configuration**:
  - `NewCombinedHandler(handlers ...stats.Handler) stats.Handler`:
    - `0` handlers -> `nil`
    - `1` handler -> returns original directly
    - `>=2` -> wraps in `combinedHandler`
  - `combinedHandler` methods (`TagRPC`, `HandleRPC`, `TagConn`, `HandleConn`) iterate handlers in order.
  - `TagRPC`/`TagConn` chain context: each handler receives context returned by previous handler.
- **Dependencies**:
  - Go `context`
  - `google.golang.org/grpc/stats`
- **Integration role**: internal utility to preserve compatibility with single-handler gRPC APIs while supporting multiple observers/instrumentation modules.
- **Risks**:
  - Handler ordering is behaviorally significant due to context chaining.
  - No isolation: panic in one handler aborts later handlers.
  - No filtering/deduplication of `nil` handlers shown here; passing nil entries would likely panic on method call.
- **Study notes**:
  - Check call sites for deterministic handler order and nil guarding.
  - Confirm whether any handlers rely on side effects from prior handlers’ `Tag*` context mutations.

