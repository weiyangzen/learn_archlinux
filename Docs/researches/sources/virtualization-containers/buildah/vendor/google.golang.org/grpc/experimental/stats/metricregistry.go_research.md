# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/experimental/stats/metricregistry.go

Source group: `group-028167-fe21f3fcb72b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/experimental/stats/metricregistry.go`

- **Purpose**
  - Defines the global experimental gRPC metric registry: metric descriptors, metric types, typed metric handles, and registration APIs.
  - Provides default-metric tracking (`DefaultMetrics`) and descriptor lookup (`DescriptorForMetric`).
  - Exposes a test hook via `internal.SnapshotMetricRegistryForTesting`.

- **Important symbols / configuration**
  - `MetricDescriptor`: core schema (`Name`, `Description`, `Unit`, `Labels`, `OptionalLabels`, `Default`, `Type`, `Bounds`).
  - `MetricType` enum: `IntCount`, `FloatCount`, `IntHisto`, `FloatHisto`, `IntGauge`, `IntUpDownCount`, `IntAsyncGauge`.
  - Typed handles (`Int64CountHandle`, `Float64HistoHandle`, etc.) each provide:
    - `Descriptor()` to recover descriptor metadata.
    - `Record(...)` helpers delegating to `MetricsRecorder` / `AsyncMetricsRecorder`.
  - Global state:
    - `registeredMetrics map[string]bool` for uniqueness checks.
    - `metricsRegistry map[string]*MetricDescriptor` for descriptor storage.
    - `DefaultMetrics` (`stats.MetricSet`) for default-enabled metrics.
  - Registration functions (`RegisterInt64Count`, `RegisterInt64Histo`, etc.) set `Type`, store descriptor, return typed handle.
  - `registerMetric` hard-fails (`logger.Fatalf`) on duplicate metric names.

- **Dependencies**
  - `google.golang.org/grpc/stats` for `MetricSet`.
  - `google.golang.org/grpc/internal` for testing hook wiring.
  - `google.golang.org/grpc/grpclog` for fatal duplicate-report logging.
  - Go `maps` package for map copy in snapshot helper.

- **Integration role**
  - Central registry layer used by instrumentation producers and metrics recorders.
  - Enforces global metric-name uniqueness across the process, aligning with gRPC metric naming guidance.
  - Supplies metadata that downstream recorders/exporters need for type-safe recording and label interpretation.

- **Risks / caveats**
  - Explicitly **not thread-safe**; intended only during init-time registration.
  - Duplicate metric names terminate process via fatal logging.
  - Global mutable state can couple tests unless snapshot/restore is correct.
  - `snapshotMetricsRegistryForTesting` appears suspicious: after creating new maps, it copies each map into itself (`maps.Copy(registeredMetrics, registeredMetrics)` and same for `metricsRegistry`), which is effectively a no-op and likely not the intended “copy old state” behavior.

- **Study notes**
  - Treat typed handle aliases as compile-time safety around descriptor-backed metrics.
  - `Default` flag controls inclusion in `DefaultMetrics` only at registration time.
  - `Bounds` are histogram-specific and optional; recorder/exporter may apply fallback defaults if empty.

---

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/experimental/stats/metrics.go`

- **Purpose**
  - Defines recorder/reporter interfaces for the experimental gRPC metrics API and context-based custom label propagation.
  - Provides backward-compatibility aliases (`Metrics`, `Metric`, `NewMetrics`) to stable `grpc/stats` types.

- **Important symbols / configuration**
  - Context label helpers:
    - `NewContextWithCustomLabel(ctx, label)` stores label in context.
    - `CustomLabelFromContext(ctx)` retrieves label or empty string.
    - Uses unexported key type `customLabelKey` to avoid key collisions.
  - `MetricsRecorder` interface:
    - Synchronous record methods for all registered metric kinds.
    - `RegisterAsyncReporter(...) func()` for lifecycle-managed async reporting registration.
    - Embedding requirement via `internal.EnforceMetricsRecorderEmbedding`.
  - Async APIs:
    - `AsyncMetricReporter` (`Report(AsyncMetricsRecorder) error`), plus `AsyncMetricReporterFunc` adapter.
    - `AsyncMetricsRecorder` currently exposes `RecordInt64AsyncGauge`.
  - `UnimplementedMetricsRecorder`:
    - No-op implementations for forward compatibility.
    - `RegisterAsyncReporter` returns a non-nil no-op cleanup function.

- **Dependencies**
  - `context` for label propagation.
  - `google.golang.org/grpc/internal` for forward-compatible embedding enforcement.
  - `google.golang.org/grpc/stats` for stable metric-set aliasing.

- **Integration role**
  - Contract between metric instrumentation call sites and concrete recorder implementations.
  - Bridges registry-defined handles (from `metricregistry.go`) to recording backends.
  - Enables async metric collection pipelines with explicit register/unregister semantics.

- **Risks / caveats**
  - `context.WithValue` usage is intentionally narrow but still carries usual context-value misuse risk if overused.
  - Async reporter uniqueness requirement (“must make unique recordings across reporters”) is a correctness contract not enforced by type system.
  - No-op default recorder can hide missing instrumentation wiring in tests/integration unless explicitly validated.

- **Study notes**
  - Embedding `UnimplementedMetricsRecorder` is key for API evolution without breaking implementers.
  - Legacy aliases are transitional and marked for future removal; new code should prefer stable `stats.MetricSet` directly.
  - Cleanup function from `RegisterAsyncReporter` is designed to be safe to call even in no-op implementations.

