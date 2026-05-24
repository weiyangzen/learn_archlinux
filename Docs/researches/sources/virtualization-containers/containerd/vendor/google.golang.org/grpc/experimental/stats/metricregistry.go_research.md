# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/experimental/stats/metricregistry.go

Source group: `group-029211-7748070e7ec3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/experimental/stats/metricregistry.go`

**Purpose**
- Implements gRPC experimental global metric registry: metric descriptors, typed metric handles, default-enabled metric set, and registration APIs.
- Provides typed `Record(...)` helpers so call sites emit metrics without stringly-typed instrument lookups.

**Important symbols / configuration**
- `MetricDescriptor`: canonical metadata (`Name`, `Description`, `Unit`, `Labels`, `OptionalLabels`, `Default`, `Type`, `Bounds`).
- `MetricType` enum: supports int/float counters, histograms, gauges, up-down counter, async gauge.
- Global state:
  - `DefaultMetrics` (`stats.MetricSet`) for default-enabled metrics.
  - `registeredMetrics map[string]bool` for duplicate detection.
  - `metricsRegistry map[string]*MetricDescriptor` for descriptor lookup.
- Registration APIs:
  - `RegisterInt64Count`, `RegisterFloat64Count`, `RegisterInt64Histo`, `RegisterFloat64Histo`, `RegisterInt64Gauge`, `RegisterInt64UpDownCount`, `RegisterInt64AsyncGauge`.
  - `registerMetric()` enforces unique names and populates `DefaultMetrics`.
- Lookup/testing:
  - `DescriptorForMetric(name)` returns descriptor pointer or `nil`.
  - `init()` wires `internal.SnapshotMetricRegistryForTesting` to local snapshot helper.

**Dependencies**
- `google.golang.org/grpc/stats` for `MetricSet`.
- `google.golang.org/grpc/grpclog` for fatal duplicate-registration logging.
- `google.golang.org/grpc/internal` for test hook exposure.
- Go `maps` package for map copy operations.

**Integration role**
- Acts as producer-side control plane for all experimental metric instruments in vendored gRPC.
- Typed handles bridge registration-time metadata to runtime recorders (`MetricsRecorder` / `AsyncMetricsRecorder` in `metrics.go`).

**Risks**
- Explicitly non-thread-safe; must register only during init-time.
- Duplicate names call `logger.Fatalf` (process-terminating behavior).
- Global mutable registry can make tests/order-dependent init sensitive.
- `snapshotMetricsRegistryForTesting()` appears flawed: it resets maps then copies each map into itself (`maps.Copy(registeredMetrics, registeredMetrics)` and same for `metricsRegistry`), so it does not clone previous contents into fresh maps. This likely defeats intended snapshot semantics.

**Study notes**
- Note pointer aliasing pattern: each register function stores `&descriptor` and returns cast typed handle to same object.
- Verify how `Bounds` is consumed downstream (histogram exporters/handlers) since fallback behavior is delegated to recorder/handler side.

---

### FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/experimental/stats/metrics.go`

**Purpose**
- Defines experimental metrics recording interfaces and context label propagation helpers.
- Provides compatibility aliases for legacy `Metrics` API now mapped to stable `stats.MetricSet`.

**Important symbols / configuration**
- Context label helpers:
  - `NewContextWithCustomLabel(ctx, label)` stores a custom label.
  - `CustomLabelFromContext(ctx)` retrieves it (empty string if absent).
- `MetricsRecorder` interface:
  - Sync record methods for all metric handle types.
  - `RegisterAsyncReporter(reporter, descriptors...) func()` for async collection lifecycle.
  - Embedding guard: `internal.EnforceMetricsRecorderEmbedding` for forward-compatible interface evolution.
- Async path:
  - `AsyncMetricReporter` (`Report(AsyncMetricsRecorder) error`), plus adapter `AsyncMetricReporterFunc`.
  - `AsyncMetricsRecorder` currently supports `RecordInt64AsyncGauge`.
- Backward-compat:
  - `type Metrics = stats.MetricSet`, `type Metric = string`, `NewMetrics(...)`.
- `UnimplementedMetricsRecorder`:
  - No-op default implementation for all methods.
  - `RegisterAsyncReporter` returns non-nil no-op cleanup to avoid caller panic.

**Dependencies**
- `context` for label propagation.
- `google.golang.org/grpc/stats` for stable `MetricSet`.
- `google.golang.org/grpc/internal` for embedding-enforcement type.

**Integration role**
- Consumer-side contract for metric backends/exporters in gRPC experimental stats stack.
- Pairs with `metricregistry.go` handles; instrumentation code records via typed handles while implementations decide backend behavior.

**Risks**
- `context.WithValue` key/value is untyped for label semantics; misuse can pass empty/invalid labels without compile-time checks.
- Variadic `labels ...string` has no local validation here (arity/key ordering correctness depends on recorder implementation).
- Async reporters must guarantee uniqueness across reporters by contract; violations can produce duplicate time series.
- API marked experimental/legacy in places, implying future removals (`Metrics`, `NewMetrics` aliases).

**Study notes**
- Embedding `UnimplementedMetricsRecorder` is required for forward compatibility; custom recorder implementations should start from this.
- Cleanup function contract for async reporter is explicitly idempotent and concurrent-safe; important for lifecycle management in long-running servers.

