# Research: sources/virtualization-containers/containerd/core/metrics/cgroups/metrics_test.go

Source group: `group-028390-7024c29b28db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/core/metrics/cgroups/cgroups.go`

**Purpose**
- Registers the Linux-only `cgroups` task monitor plugin and initializes the correct cgroups metrics monitor (`v1` or `v2`) at runtime.
- Optionally enables Prometheus namespace registration for emitted metrics.

**Important symbols / configuration**
- `type Config struct { NoPrometheus bool }`: TOML flag `no_prometheus` disables Prometheus namespace creation/registration.
- `init()`: plugin registration:
  - `Type: plugins.TaskMonitorPlugin`
  - `ID: "cgroups"`
  - `Requires: plugins.EventPlugin`
  - `ConfigMigration`: migrates old plugin key `io.containerd.monitor.v1.cgroups` to new `<TaskMonitorPlugin>.cgroups` when config version is older.
- `New(ic *plugin.InitContext)`: factory that:
  - Reads config.
  - Gets event publisher dependency.
  - Switches on `cgroups.Mode()` to build `v2.NewTaskMonitor(...)` for unified mode, otherwise `v1.NewTaskMonitor(...)`.
  - Registers metrics namespace when enabled.
  - Appends default platform to plugin metadata.

**Dependencies**
- Runtime cgroup mode detection: `github.com/containerd/cgroups/v3`.
- Event system: `core/events`, `plugins.EventPlugin`.
- Versioned monitor implementations: `core/metrics/cgroups/v1`, `.../v2`.
- Plugin framework: `github.com/containerd/plugin`, `registry`.
- Metrics backend: `github.com/docker/go-metrics`.
- Platform metadata: `github.com/containerd/platforms`.

**Integration role**
- Bridge layer between containerd plugin lifecycle and cgroups metrics collectors.
- Ensures older config keys remain usable after plugin naming changes.
- Central dispatch point selecting cgroups v1/v2 monitor implementation based on host mode.

**Risks / caveats**
- Hard type assertion `ep.(events.Publisher)` assumes event plugin satisfies interface; mismatch would panic.
- Metrics namespace registration is global; duplicate or conflicting registration behavior depends on `go-metrics` internals.
- Linux build-tagged; non-Linux builds get no equivalent behavior from this file.

**Study notes**
- To trace emitted metrics/events, follow `v1.NewTaskMonitor` and `v2.NewTaskMonitor`.
- Config migration logic is important for upgrade compatibility testing (pre-`version.ConfigVersion` configs).


### FILE: `sources/virtualization-containers/containerd/core/metrics/cgroups/metrics_test.go`

**Purpose**
- Regression test for containerd issue #6772: verifies no deadlock when metric `Collect` and collector `Add` execute concurrently.

**Important symbols / configuration**
- `TestRegressionIssue6772`:
  - Creates namespace `test-container`.
  - Chooses collector implementation by `cgroups.Mode()`:
    - unified => `v2.NewCollector`
    - legacy => `v1.NewCollector`
  - Starts continuous `ns.Collect(metricCh)` loop in goroutine to stress concurrent collection.
  - Concurrently performs `maxItem` (`100`) `collector.Add(...)` calls via `sync.WaitGroup`.
  - Timeout guard: fails if adds do not complete within `30s`.
- `type Collector` local interface:
  - `Collect(chan<- prometheus.Metric)`
  - `Add(common.Statable, map[string]string) error`
- `mockStatT` test stub implementing `common.Statable`:
  - Returns minimal serialized metrics payload (`v1types.Metrics{}` or `v2types.Metrics{}`) via `typeurl.MarshalAnyToProto`.

**Dependencies**
- cgroups mode detection and v1/v2 collectors.
- Common collector input contract: `core/metrics/cgroups/common`.
- Metrics protobuf types:
  - v1: `core/metrics/types/v1`
  - v2: `core/metrics/types/v2`
- Prometheus metric channel type and docker metrics namespace.

**Integration role**
- Concurrency safety validation at package boundary where namespace collection and collector mutation interact.
- Guards against regressions in locking behavior across both cgroups versions.

**Risks / caveats**
- Test is timing-sensitive (`30s`) and relies on goroutine scheduling; can be flaky under extreme CI contention.
- Background collect goroutine is intentionally unbounded until `doneCh` close; safe in test scope but worth noting for similar patterns.
- Uses `for i := range maxItem` (Go 1.22+ integer range); portability depends on toolchain level.

**Study notes**
- Useful entry point for understanding thread-safety expectations of collector internals.
- If deadlock resurfaces, inspect lock ordering inside `v1.NewCollector` / `v2.NewCollector` implementations and namespace collection paths.

