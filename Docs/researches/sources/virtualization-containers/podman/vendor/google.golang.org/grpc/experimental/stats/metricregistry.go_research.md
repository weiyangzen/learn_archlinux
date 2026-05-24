# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/experimental/stats/metricregistry.go

Source group: `group-035945-09f4da767eac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `metricregistry.go` (`.../grpc/experimental/stats/metricregistry.go`)

**Purpose**
Defines the global experimental gRPC metric registry: metric descriptors, typed metric handles, registration APIs, default metric set population, and testing snapshot/reset hook wiring.

**Important symbols / configuration**
- `MetricDescriptor`: canonical metadata for a metric (`Name`, `Description`, `Unit`, required/optional labels, `Default`, `Type`, `Bounds`).
- `MetricType` enum:
  - `MetricTypeIntCount`, `MetricTypeFloatCount`, `MetricTypeIntHisto`, `MetricTypeFloatHisto`, `MetricTypeIntGauge`, `MetricTypeIntUpDownCount`, `MetricTypeIntAsyncGauge`.
- Typed handles wrapping descriptor pointers:
  - `Int64CountHandle`, `Float64CountHandle`, `Int64HistoHandle`, `Float64HistoHandle`, `Int64GaugeHandle`, `Int64UpDownCountHandle`, `Int64AsyncGaugeHandle`.
  - Each exposes `Descriptor()` and type-specific `Record(...)`.
- Global registries:
  - `registeredMetrics map[string]bool` for duplicate-name guard.
  - `metricsRegistry map[string]*MetricDescriptor` for lookup.
  - `DefaultMetrics *stats.MetricSet` updated when descriptor `Default=true`.
- Registration functions:
  - `RegisterInt64Count`, `RegisterFloat64Count`, `RegisterInt64Histo`, `RegisterFloat64Histo`, `RegisterInt64Gauge`, `RegisterInt64UpDownCount`, `RegisterInt64AsyncGauge`.
- Testing hook:
  - `init()` sets `internal.SnapshotMetricRegistryForTesting = snapshotMetricsRegistryForTesting`.

**Dependencies**
- `google.golang.org/grpc/stats` for `MetricSet`.
- `google.golang.org/grpc/internal` for test hook export.
- `google.golang.org/grpc/grpclog` for fatal duplicate logging.
- Go `maps` package for map copy utilities.

**Integration role**
- Central registration point for all experimental metric instruments in-process.
- Produces strongly-typed handles used by instrumentation call sites and recorder implementations.
- Bridges registry state to stable `stats.MetricSet` via `DefaultMetrics`.

**Risks / pitfalls**
- Explicitly not thread-safe; intended only during init-time registration.
- Duplicate metric names call `logger.Fatalf` (process-terminating behavior).
- Global mutable state may create test-order coupling if snapshots are mishandled.
- `snapshotMetricsRegistryForTesting` appears to self-copy empty new maps:
  - `maps.Copy(registeredMetrics, registeredMetrics)` and same for `metricsRegistry`.
  - Likely intended to copy from old maps; current code does no effective copy.

**Study notes**
- Handle types are aliases over `MetricDescriptor`, so pointer casts avoid extra allocations and keep descriptor metadata accessible at record time.
- Async support is currently marker-based (`AsyncMetric` + `isAsync`) with only int async gauge implemented here.

---

## `metrics.go` (`.../grpc/experimental/stats/metrics.go`)

**Purpose**
Defines the experimental metrics recording interfaces and context label helpers, plus compatibility aliases/shims to stable `grpc/stats` metric set APIs.

**Important symbols / configuration**
- Context label propagation:
  - `NewContextWithCustomLabel(ctx, label)` and `CustomLabelFromContext(ctx)`.
  - Uses private key type `customLabelKey`.
- Recording interfaces:
  - `MetricsRecorder` for synchronous instruments + async reporter registration.
  - `AsyncMetricsRecorder` for async metric writes (`RecordInt64AsyncGauge`).
  - `AsyncMetricReporter` and function adapter `AsyncMetricReporterFunc`.
- Forward-compatibility mechanism:
  - `MetricsRecorder` includes `internal.EnforceMetricsRecorderEmbedding`.
  - Implementers are expected to embed `UnimplementedMetricsRecorder`.
- Legacy aliases:
  - `type Metrics = stats.MetricSet`, `type Metric = string`, `NewMetrics(...)`.
  - Comments indicate future removal.

**Dependencies**
- `context` for label propagation.
- `google.golang.org/grpc/internal` for interface-embedding enforcement.
- `google.golang.org/grpc/stats` for stable `MetricSet` aliasing.

**Integration role**
- Contract layer between instrumented gRPC components and backend metric exporters/collectors.
- Enables async metric collection lifecycle via `RegisterAsyncReporter(...AsyncMetric) func()` with required idempotent teardown.
- Preserves compatibility during migration from experimental naming (`Metrics`) to stable `stats.MetricSet`.

**Risks / pitfalls**
- `context.WithValue` label is untyped string payload; no validation/normalization here.
- Recorder label varargs rely on caller discipline (ordering/count expectations are external).
- Async reporter uniqueness requirement is documented but not enforced by interface (backend implementations must police duplicates).
- Legacy alias APIs are marked for deletion, creating future upgrade churn.

**Study notes**
- `UnimplementedMetricsRecorder` no-op methods provide ABI/API resilience: new methods can be added without forcing immediate downstream breakage.
- `RegisterAsyncReporter` returning a non-nil no-op cleanup in the default implementation avoids nil-call panics in consumers.

