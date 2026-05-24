# Research: sources/virtualization-containers/containerd/core/metrics/cgroups/v2/metrics.go

Source group: `group-028393-c28cd13677cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/core/metrics/cgroups/v2/cgroups.go`

- **Purpose**: Adapts cgroup v2 metric collection into containerd’s `runtime.TaskMonitor` interface.
- **Important symbols/config**:
  - `NewTaskMonitor(...)` builds a `Collector` and returns `*cgroupsMonitor`.
  - `cgroupsMonitor.Monitor(...)` registers a task via `collector.Add`.
  - `cgroupsMonitor.Stop(...)` unregisters via `collector.Remove`.
  - `//go:build linux` gates this implementation to Linux.
- **Dependencies**:
  - `events.Publisher` (stored but not used in this file),
  - `runtime.TaskMonitor`, `runtime.Task`,
  - `github.com/docker/go-metrics.Namespace`.
- **Integration role**: Entry point from task lifecycle hooks to metrics collector registration/removal.
- **Risks**:
  - `publisher`/`context` are currently unused here; may indicate future eventing path or dead fields.
  - No extra cleanup beyond `Remove`; relies on caller discipline.
- **Study notes**: Start from `NewTaskMonitor` to trace runtime wiring; then jump to `Collector.Add/Remove`.

## FILE: `sources/virtualization-containers/containerd/core/metrics/cgroups/v2/cpu.go`

- **Purpose**: Declares cgroup v2 CPU metric definitions and extraction logic from `v2.Metrics`.
- **Important symbols/config**:
  - `cpuMetrics []*metric` with fields `name/help/unit/value type/getValues`.
  - Exposed metrics: `cpu_usage_usec`, `cpu_user_usec`, `cpu_system_usec`, `cpu_nr_periods`, `cpu_nr_throttled`, `cpu_throttled_usec`.
  - All use `prometheus.GaugeValue`.
- **Dependencies**:
  - `core/metrics/types/v2.Metrics` (`stats.CPU` fields),
  - `go-metrics` units, Prometheus value type.
- **Integration role**: Appended into collector in `NewCollector`; each metric contributes one sample per task when CPU stats exist.
- **Risks**:
  - Some values are monotonic counters but exported as gauges; acceptable but can confuse query semantics.
  - Nil CPU block causes silent metric absence.
- **Study notes**: Compare naming/unit conventions with cgroup v1 collectors and Prometheus query expectations.

## FILE: `sources/virtualization-containers/containerd/core/metrics/cgroups/v2/io.go`

- **Purpose**: Defines per-device IO metrics for cgroup v2.
- **Important symbols/config**:
  - `ioMetrics []*metric` for `io_rbytes`, `io_wbytes`, `io_rios`, `io_wios`.
  - Labels: `major`, `minor` derived from device numbers via `strconv.FormatUint`.
  - Iterates `stats.Io.Usage` and emits one sample per device entry.
- **Dependencies**:
  - `v2.Metrics.Io.Usage`,
  - Prometheus labels and gauge type.
- **Integration role**: Adds labeled per-device cardinality to container metrics stream.
- **Risks**:
  - Potential label cardinality growth if many devices appear.
  - Uses gauge for values that may be cumulative counters.
  - Missing `stats.Io` yields no series.
- **Study notes**: Validate how `Io.Usage` is populated by runtime shim and whether device churn impacts scrape size.

## FILE: `sources/virtualization-containers/containerd/core/metrics/cgroups/v2/memory.go`

- **Purpose**: Large catalog of cgroup v2 memory and memory-event metrics.
- **Important symbols/config**:
  - `memoryMetrics []*metric` includes usage/limits/swap, reclaim/page activity fields, anon/file/slab breakdown, THP stats, and `memory_oom`.
  - Most values sourced from `stats.Memory`; OOM from `stats.MemoryEvents`.
  - Units mostly `metrics.Bytes`; `memory_oom` uses `metrics.Total`.
- **Dependencies**:
  - `v2.Metrics.Memory` and `v2.Metrics.MemoryEvents`,
  - Prometheus gauge emission model.
- **Integration role**: Supplies deep memory observability for each monitored task.
- **Risks**:
  - Several fields look like event counters but are tagged as bytes and gauges, which can mislead dashboards.
  - Metric volume is high; per-task scrape payload can be sizable.
  - Missing sub-structs result in silent omissions.
- **Study notes**: Cross-check each metric’s semantic type against kernel `memory.stat`/`memory.events` to validate unit/type correctness.

## FILE: `sources/virtualization-containers/containerd/core/metrics/cgroups/v2/metric.go`

- **Purpose**: Core metric descriptor/emission abstraction shared by pid/cpu/memory/io metric sets.
- **Important symbols/config**:
  - `IDName = "container_id"` fixed label key.
  - `type metric` contains metadata and `getValues(stats)` callback.
  - `desc(...)` prepends labels `container_id`, `namespace`, then metric-specific labels.
  - `collect(..., block bool)` supports blocking send or drop-on-full non-blocking send.
- **Dependencies**:
  - Prometheus descriptor/const metric APIs,
  - containerd `v2.Metrics` typed payload.
- **Integration role**: Normalizes how all metric families become Prometheus samples.
- **Risks**:
  - Non-blocking path intentionally drops metrics under channel pressure.
  - Rebuilds descriptors on each call (`m.desc(ns)`), potentially extra allocation overhead.
- **Study notes**: Understand `block` call sites to know where loss is tolerated vs forbidden.

## FILE: `sources/virtualization-containers/containerd/core/metrics/cgroups/v2/metrics.go`

- **Purpose**: Implements the collector lifecycle, task registry, concurrent scraping, and Prometheus integration.
- **Important symbols/config**:
  - `NewCollector(ns)` initializes task map, metric families (`pid/cpu/memory/io`), buffered `storedMetrics`, and registers collector with namespace.
  - `Collector` fields: `ns`, `tasks map`, `metrics []*metric`, `storedMetrics chan`, `mu sync.RWMutex`.
  - `Collect(ch)`:
    - `RLock`, spawn goroutine per task (`collect`), flush `storedMetrics`, unlock, then `wg.Wait`.
  - `collect(...)`:
    - requests shim stats with `ShimStatsRequestTimeout`,
    - injects namespace via `namespaces.WithNamespace`,
    - unmarshals via `typeurl.UnmarshalTo` into `v2.Metrics`,
    - emits all metric families.
  - `Add/Remove/RemoveAll` manage monitored task set; `Add` is idempotent by `taskID(id, namespace)`.
- **Dependencies**:
  - containerd metrics common interfaces (`common.Statable`), namespace/timeout utilities, typeurl unmarshal, logging, Prometheus/go-metrics.
- **Integration role**: Central bridge from runtime task stats RPC to exported cgroup v2 Prometheus series.
- **Risks**:
  - Existing TODO notes possible lock-order deadlock risk between collector lock and namespace lock.
  - Goroutine-per-task per scrape can become expensive at large task counts.
  - `storedMetrics` is flushed but not populated in shown files; either vestigial or populated elsewhere.
  - Stats errors only logged; missing task metrics may be intermittent and silent to consumers.
- **Study notes**: Review lock interactions with `go-metrics.Namespace` internals; inspect where/if `storedMetrics` gets writes in other files.

## FILE: `sources/virtualization-containers/containerd/core/metrics/cgroups/v2/pids.go`

- **Purpose**: Defines PID-related cgroup v2 metrics.
- **Important symbols/config**:
  - `pidMetrics []*metric` has two entries sharing metric name `pids` but different units: `limit` and `current`.
  - Values come from `stats.Pids.Limit` and `stats.Pids.Current`.
- **Dependencies**:
  - `v2.Metrics.Pids`,
  - `go-metrics.Unit` differentiation, Prometheus gauge type.
- **Integration role**: Adds process-count constraints and current usage to per-task metrics.
- **Risks**:
  - Same metric name with differing units may be surprising for consumers depending on exposition conventions.
  - Nil `stats.Pids` drops both series.
- **Study notes**: Check how `go-metrics` encodes unit into final Prometheus metric name; that determines whether these collide or become distinct series.

