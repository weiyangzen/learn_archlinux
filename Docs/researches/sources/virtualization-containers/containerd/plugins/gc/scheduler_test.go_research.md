# Research: sources/virtualization-containers/containerd/plugins/gc/scheduler_test.go

Source group: `group-028570-b5702f7c3e78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/plugins/gc/metrics.go`
- **Purpose**: Defines and registers GC scheduler metrics for containerd’s metrics subsystem.
- **Important symbols/config**:
  - `collectionCounter metrics.LabeledCounter`: counts GC runs by `status` label (`success`/`fail` used in scheduler).
  - `gcTimeHist metrics.Timer`: records collection duration.
  - `init()`: creates namespace `containerd/gc`, registers `collections` counter and `gc` timer.
- **Dependencies**:
  - `github.com/docker/go-metrics` for namespace, counter/timer construction, and registration.
- **Integration role**:
  - Consumed by `scheduler.go` (`collectionCounter.WithValues(...).Inc()`, `gcTimeHist.Update(...)`) to expose runtime GC behavior.
- **Risks/notes**:
  - Metrics are package-global and initialized via `init`; behavior depends on process-wide metrics registry semantics.
  - Label cardinality appears controlled (`status` only), minimizing metrics explosion risk.

### `sources/virtualization-containers/containerd/plugins/gc/scheduler.go`
- **Purpose**: Implements containerd GC scheduling plugin logic, including trigger handling, adaptive cadence, and wait-for-next-GC API.
- **Important symbols/config**:
  - `config`:
    - `PauseThreshold` (clamped to `[0.0, 0.5]`) controls target GC pause ratio.
    - `DeletionThreshold` triggers scheduling after N deletions.
    - `MutationThreshold` enforces running GC on next scheduled cycle after N mutations.
    - `ScheduleDelay` delay before trigger-based run.
    - `StartupDelay` initial post-start collection delay.
  - Plugin registration (`init`): registers `GCPlugin` ID `scheduler`, requires `MetadataPlugin`, exports effective config values.
  - `collector` interface:
    - `RegisterMutationCallback(func(bool))`
    - `GarbageCollect(context.Context) (gc.Stats, error)`
  - `gcScheduler`:
    - Event ingestion via `eventC chan mutationEvent`.
    - Blocking waiters via `waiters []chan gc.Stats` + `waiterL`.
    - Main loop `run(ctx)` handles scheduling, skip logic, retries, metrics, adaptive interval calculation.
  - `ScheduleAndWait` / `wait`: external trigger path and completion wait.
- **Dependencies**:
  - Internal: `tomlext`, `pkg/gc`, plugin registry/types (`plugins`, `plugin`, `registry`), `log`.
  - Stdlib: `context`, `sync`, `time`, `errors`, `fmt`.
- **Integration role**:
  - Bridges metadata mutation events to GC execution policy.
  - Acts as a containerd plugin service with runtime tunables and exported metadata.
  - Provides explicit trigger+wait method for callers needing synchronous “run soon and return stats”.
- **Risks/notes**:
  - Callback/event sends are done in goroutines (`go func(){ s.eventC <- e }()`), avoiding direct blocking but potentially creating many goroutines under extreme mutation rates.
  - `wait()` appends waiter channels; cancellation returns early but waiter cleanup happens only on next GC/failure path.
  - Retry behavior after GC failure uses `nextCollection.Sub(*lastCollection)+1s` when prior collection exists; correctness depends on those timestamps being non-nil/meaningful.
  - Adaptive interval uses cumulative average GC time; long historical runs can damp responsiveness to sudden workload change.
  - `minimumGCTime` floor (5ms) intentionally avoids immediate reschedule loops.

### `sources/virtualization-containers/containerd/plugins/gc/scheduler_test.go`
- **Purpose**: Unit-tests core scheduler behaviors: pause-threshold pacing, deletion-threshold trigger, manual trigger path, and startup delay.
- **Important symbols/config**:
  - `testCollector` mock implements `collector`:
    - Tracks GC count with mutex.
    - Stores callbacks and exposes `trigger(delete bool)` to simulate mutations/deletions.
    - Returns deterministic `gcStats{elapsed: tc.d}`.
  - Tests:
    - `TestPauseThreshold`: high mutation pressure; expects limited GC run frequency.
    - `TestDeletionThreshold`: no GC until configured deletion count reached.
    - `TestTrigger`: `ScheduleAndWait` should trigger exactly one run and return expected elapsed.
    - `TestStartupDelay`: first run should not occur before configured startup delay.
- **Dependencies**:
  - `testing`, `time`, `sync`, `context`.
  - `tomlext`, `pkg/gc`.
  - `testify/assert` for one equality check.
- **Integration role**:
  - Validates scheduling policy contract independent of real metadata backend.
  - Confirms exposed synchronous trigger semantics for consumers.
- **Risks/notes**:
  - Time-based tests use short deadlines/sleeps; can be sensitive to CI timing jitter.
  - `TestTrigger` timeout (`10ms`) equals mock GC duration (`10ms`), potentially tight in slow environments.
  - `testCollector.callbacks` is appended/read without explicit locking; acceptable here due to test setup order, but worth noting for extension.

