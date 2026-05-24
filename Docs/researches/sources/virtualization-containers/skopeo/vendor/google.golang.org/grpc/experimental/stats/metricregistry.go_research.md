# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/experimental/stats/metricregistry.go

Source group: `group-037701-74acbdf891b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/experimental/stats/metricregistry.go`

**Purpose**
- Defines gRPC experimental global metric registry primitives: metric descriptors, typed metric handles, registration APIs, default metric set, and descriptor lookup.
- Bridges testing internals by wiring `internal.SnapshotMetricRegistryForTesting` to local snapshot/reset logic.

**Important symbols / configuration**
- `MetricDescriptor`: canonical metadata (`Name`, `Description`, `Unit`, `Labels`, `OptionalLabels`, `Default`, `Type`, `Bounds`).
- `MetricType` enum: `IntCount`, `FloatCount`, `IntHisto`, `FloatHisto`, `IntGauge`, `IntUpDownCount`, `IntAsyncGauge`.
- Typed handles (`Int64CountHandle`, `Float64HistoHandle`, etc.): thin wrappers over `MetricDescriptor` with typed `Record(...)` helpers.
- Globals:
  - `DefaultMetrics` (`stats.MetricSet`) for default-enabled metrics.
  - `registeredMetrics map[string]bool` for duplicate detection.
  - `metricsRegistry map[string]*MetricDescriptor` for descriptor lookup.
- Registration functions (`RegisterInt64Count`, `RegisterInt64AsyncGauge`, etc.) set `Type`, enforce uniqueness, and return typed handles.

**Dependencies**
- `google.golang.org/grpc/stats` for `MetricSet`.
- `google.golang.org/grpc/internal` for test hook exposure.
- `google.golang.org/grpc/grpclog` for fatal duplicate-registration logging.
- Go `maps` package in test snapshot helper.

**Integration role**
- Central registration point used during package/component init across gRPC instrumentation.
- Produces typed handles consumed by `MetricsRecorder` / `AsyncMetricsRecorder` implementations (defined in `metrics.go`).
- Acts as metadata authority (`DescriptorForMetric`) for exporters and handlers.

**Risks / caveats**
- Explicitly not thread-safe; intended init-time-only registration.
- Duplicate names terminate via `logger.Fatalf`, causing hard process failure.
- Global mutable state can complicate tests and cross-package initialization ordering.
- `snapshotMetricsRegistryForTesting()` currently contains self-copy calls:
  - `maps.Copy(registeredMetrics, registeredMetrics)`
  - `maps.Copy(metricsRegistry, metricsRegistry)`
  These are no-ops and potentially confusing; behavior still “reset to empty then restore old maps on cleanup.”

**Study notes**
- Handle types are pointer-cast aliases to avoid allocation-heavy wrapper objects while preserving compile-time typing.
- `Default` flag drives membership in `DefaultMetrics`, effectively feature-default policy at registry time.
- Histogram `Bounds` are optional; downstream recorders may substitute default bucket boundaries.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/experimental/stats/metrics.go`

**Purpose**
- Defines recording/reporting interfaces for experimental metrics API and compatibility shims to stable `grpc/stats` metric-set types.

**Important symbols / configuration**
- `MetricsRecorder` interface:
  - Sync record methods for all registered metric types.
  - `RegisterAsyncReporter(...) func()` lifecycle API for async metrics.
  - Embedding guard: `internal.EnforceMetricsRecorderEmbedding`.
- `AsyncMetricReporter` + `AsyncMetricReporterFunc`: pluggable async collection contract.
- `AsyncMetricsRecorder`: currently exposes `RecordInt64AsyncGauge(...)`.
- Legacy aliases:
  - `type Metrics = stats.MetricSet`
  - `type Metric = string`
  - `NewMetrics(...)` wrapper over `stats.NewMetricSet(...)`.
- `UnimplementedMetricsRecorder`: forward-compatible no-op base implementation; includes idempotent non-nil cleanup func for async registration.

**Dependencies**
- `google.golang.org/grpc/internal` for embedding-enforcement compatibility pattern.
- `google.golang.org/grpc/stats` for stable metric-set aliases.

**Integration role**
- Consumer-facing contract implemented by stats handlers/exporters.
- Works with typed handles from `metricregistry.go` to ensure type-safe recording calls.
- Async reporter registration supports pull-style metric collection with explicit deregistration semantics.

**Risks / caveats**
- Interface evolution risk is managed via enforced embedding; custom implementations that skip embedding may break on API expansion.
- No-op defaults can hide missing instrumentation if implementers forget to override methods.
- Async reporters must avoid duplicate reporting across reporters for identical metric+label sets; incorrect coordination can cause overcounting.

**Study notes**
- This file is mainly API shape and compatibility scaffolding, not storage/aggregation logic.
- Legacy `Metrics`/`NewMetrics` aliases indicate transitional API surface and expected future cleanup.

