# Research: sources/virtualization-containers/containerd/core/metrics/cgroups/v1/hugetlb.go

Source group: `group-028392-9d9e9a3ce4ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/core/metrics/cgroups/v1/blkio.go`
- **Purpose:** Defines cgroup v1 block I/O Prometheus metric specs and value extraction from `v1.Metrics.Blkio`.
- **Important symbols/config:** `blkioMetrics` (7 metric definitions), `blkioValues()` (maps `[]*v1.BlkIOEntry` to internal `[]value` with labels `op/device/major/minor`), Linux-only build tag.
- **Dependencies:** `core/metrics/types/v1` for stats schema, `docker/go-metrics` for units, Prometheus client for metric type.
- **Integration role:** Appended into collector metric list in `NewCollector`; each metric is emitted per task during scrape.
- **Risks:** All blkio signals use `GaugeValue` even when semantically cumulative counters; label cardinality can grow by device/op combinations; nil-guard returns no data silently.
- **Study notes:** Understand `BlkIOEntry` field semantics (`Value`, `Op`, `Device`, major/minor) and how cgroup v1 blkio files populate them.

### `sources/virtualization-containers/containerd/core/metrics/cgroups/v1/cgroups.go`
- **Purpose:** Provides task monitor wiring that combines periodic cgroup stats collection with OOM event monitoring/publishing.
- **Important symbols/config:** `NewTaskMonitor`, `cgroupsMonitor`, `Monitor`, `Stop`, `trigger`; `cgroupTask` interface (`Cgroup() (cgroups.Cgroup, error)`).
- **Dependencies:** containerd runtime/events APIs, namespace propagation (`namespaces.WithNamespace`), cgroup1 library, errdefs/logging, go-metrics namespace.
- **Integration role:** Entry point used by runtime monitoring layer; registers tasks with collector and attaches OOM watchers when supported.
- **Risks:** OOM unsupported path only logs warning (monitoring partially degraded); if task doesn’t implement `cgroupTask`, OOM monitoring is skipped; stop only removes metrics, does not explicitly detach OOM entry here.
- **Study notes:** Trace where `runtime.TaskMonitor` is instantiated and lifecycle-managed to verify OOM collector close/cleanup path elsewhere.

### `sources/virtualization-containers/containerd/core/metrics/cgroups/v1/cpu.go`
- **Purpose:** Declares CPU-related cgroup v1 metric specs and extraction logic.
- **Important symbols/config:** `cpuMetrics` includes total/kernel/user/per-cpu usage and throttling (`Periods`, `ThrottledPeriods`, `ThrottledTime`); per-cpu label key `cpu`.
- **Dependencies:** same metric stack (`types/v1`, go-metrics units, Prometheus).
- **Integration role:** Included in collector’s metric set, producing one or many samples per task scrape.
- **Risks:** Reported as gauges despite mostly monotonic counters; per-CPU series count scales with host CPU count.
- **Study notes:** Confirm consumer queries use rate/irate where needed despite gauge type.

### `sources/virtualization-containers/containerd/core/metrics/cgroups/v1/hugetlb.go`
- **Purpose:** Defines hugetlb usage/failure/max metric mappings keyed by page size.
- **Important symbols/config:** `hugetlbMetrics` with labels `page`; fields read: `Usage`, `Failcnt`, `Max`.
- **Dependencies:** cgroup stats schema v1 + metric libraries.
- **Integration role:** Adds hugepage visibility to per-task scrape output.
- **Risks:** Multiple page sizes increase series cardinality; missing `stats.Hugetlb` yields silent absence.
- **Study notes:** Page-size label values come from kernel format (e.g., `2MB`, `1GB`), useful for dashboard grouping.

### `sources/virtualization-containers/containerd/core/metrics/cgroups/v1/memory.go`
- **Purpose:** Large catalog of cgroup v1 memory metrics, including raw memory.stat-like fields and structured usage/swap/kernel sub-objects.
- **Important symbols/config:** `memoryMetrics` covers base, total/hierarchical, and substruct metrics (`Usage`, `Swap`, `Kernel`, `KernelTCP`) with nil-safe access via getters (`GetMemory().GetUsage()` etc.).
- **Dependencies:** `types/v1` memory schema and Prometheus/go-metrics stack.
- **Integration role:** Primary source of container memory observability in v1 collector.
- **Risks:** Very high metric volume per container; many cumulative fields emitted as gauges; some unit choices (`metrics.Bytes`) on page-fault counters appear semantically counter-like rather than bytes.
- **Study notes:** Map each field back to kernel cgroup v1 memory files to interpret correctly; prioritize a subset for SLO dashboards to control cardinality/noise.

### `sources/virtualization-containers/containerd/core/metrics/cgroups/v1/metric.go`
- **Purpose:** Core metric abstraction and common emission logic for all v1 metric families.
- **Important symbols/config:** `IDName = "container_id"`, `value`, `metric`, `desc()`, `collect()`; auto-adds labels `container_id`, `namespace` before family-specific labels.
- **Dependencies:** metrics namespace descriptor creation and Prometheus `MustNewConstMetric`.
- **Integration role:** Shared primitive used by all metric definition files and by `Collector.collect`.
- **Risks:** Non-blocking mode drops samples if channel is full; descriptor recomputation on each emit call (small overhead); label ordering must stay consistent with descriptor.
- **Study notes:** Distinguish blocking vs non-blocking collection path; here normal scrape path uses blocking in `Collector.Collect`.

### `sources/virtualization-containers/containerd/core/metrics/cgroups/v1/metrics.go`
- **Purpose:** Implements Prometheus collector lifecycle for cgroup v1 task stats (register/add/remove/scrape).
- **Important symbols/config:** `NewCollector`, `Collector` struct (`tasks`, `metrics`, `storedMetrics`, mutex), `collect`, `Add`, `Remove`, `RemoveAll`; timeout uses `cmetrics.ShimStatsRequestTimeout`.
- **Dependencies:** cgroup1 type for trigger signature, containerd common stat interface, namespace/timeout/typeurl packages, logging, Prometheus/go-metrics.
- **Integration role:** Central orchestrator that fetches task stats, unmarshals into `v1.Metrics`, and fans out to metric definitions.
- **Risks:** Code comment highlights potential lock-order deadlock risk between namespace lock and collector lock; one goroutine per task per scrape can be expensive at scale; stats/unmarshal errors only logged, causing silent gaps in metrics.
- **Study notes:** Review caller path that may use `storedMetrics` (buffered overflow/async use); verify deadlock concern status in newer revisions.

### `sources/virtualization-containers/containerd/core/metrics/cgroups/v1/oom.go`
- **Purpose:** OOM event collector using Linux `epoll` + cgroup eventfd; also exports OOM count metric and invokes triggers.
- **Important symbols/config:** `newOOMCollector`, `oomCollector`, `oom` struct (`atomic.Int64 count` alignment-sensitive), `Add`, `start`, `process`, `flushEventfd`, metric name `memory_oom`.
- **Dependencies:** `x/sys/unix` epoll/eventfd APIs, containerd cgroup1 API (`OOMEventFD`, `State`), `pkg/sys.IgnoringEINTR`, Prometheus/go-metrics.
- **Integration role:** Connected by `cgroupsMonitor.Monitor`; increments per-container OOM counter and publishes runtime OOM events via trigger callback.
- **Risks:** `set` entries persist until deletion event path runs (potential leak if lifecycle irregular); background goroutine exits permanently on epoll wait failure; `Describe` emits `o.desc` even if namespace/desc is nil (depends on registration usage patterns).
- **Study notes:** Important concurrency pattern: lock for map access, atomic for counter; deletion handling relies on `cgroup.State()==Deleted` and fd close semantics.

### `sources/virtualization-containers/containerd/core/metrics/cgroups/v1/pids.go`
- **Purpose:** Defines PID controller metrics for cgroup v1 (`limit` and `current`).
- **Important symbols/config:** `pidMetrics` contains two entries sharing name `pids` but different `metrics.Unit` values (`limit`, `current`).
- **Dependencies:** stats schema `stats.Pids`, Prometheus/go-metrics.
- **Integration role:** Adds process-count visibility for each monitored task.
- **Risks:** Same metric name with different units/help may be confusing depending on descriptor handling in `go-metrics`; gauge type used for both values (appropriate for instantaneous readings).
- **Study notes:** Validate how `metrics.Namespace.NewDesc(name, help, unit, ...)` materializes final Prometheus names to ensure no collision ambiguity.

