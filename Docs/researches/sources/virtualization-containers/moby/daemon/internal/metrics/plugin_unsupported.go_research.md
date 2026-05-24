# Research: sources/virtualization-containers/moby/daemon/internal/metrics/plugin_unsupported.go

Source group: `group-032470-2fa8a4bbb643`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/metrics/metrics.go`

- **Purpose**: Defines daemon-level metrics (timers, gauges, counters) and a custom Prometheus collector for container state counts.
- **Important symbols/config**
  - `metricsNS = gometrics.NewNamespace("engine", "daemon", nil)`: metric namespace/prefix.
  - Timers: `ContainerActions`, `NetworkActions`, `HostInfoFunctions`, `ImageActions`, `HealthCheckStartDuration`.
  - Gauges: `EngineInfo` (labeled metadata gauge), `EngineCPUs`, `EngineMemory`, `EventSubscribers`.
  - Counters: `HealthChecksCounter`, `HealthChecksFailedCounter`, `EventsCounter`.
  - `StateCtr`: custom collector via `StateCounter` with descriptor `container_states{state=...}`.
  - `init()`: pre-seeds `ContainerActions` labels (`start`, `changes`, `commit`, `create`, `delete`) with `0`, then registers namespace.
- **Dependencies**
  - `github.com/docker/go-metrics` for namespace + metric primitives.
  - `github.com/prometheus/client_golang/prometheus` for custom collector/descriptor/metric emission.
  - `sync` for state map locking.
- **Integration role**
  - Central metric definitions consumed across daemon code.
  - `StateCounter` exposes runtime container-state aggregates to Prometheus by implementing `Describe/Collect`.
- **Risks / caveats**
  - `StateCounter` only counts `"running"`, `"paused"`, `"stopped"` string labels; other states are ignored.
  - In-code `FIXME` notes mismatch with actual container state model (`"stopped"` alignment concern).
  - `states` map can drift if `Delete` is missed on lifecycle paths.
- **Study notes**
  - `StartTimer(t)` is a thin wrapper around `gometrics.StartTimer`; useful for `defer` timing patterns.
  - `EngineInfo` is an “info gauge” pattern: value is typically constant; labels carry metadata.

### `sources/virtualization-containers/moby/daemon/internal/metrics/plugin_unix.go`

- **Purpose**: Unix-only metrics plugin bridge. Starts a Unix socket HTTP metrics endpoint and coordinates plugin start/stop hooks for `MetricsCollector` capability.
- **Important symbols/config**
  - Build tag: `//go:build !windows`.
  - `pluginType = "MetricsCollector"`.
  - `Plugin` interface: `StartMetrics()` / `StopMetrics()`.
  - `metricsPluginAdapter`: wraps `plugins.Client` RPC calls to `/MetricsCollector.StartMetrics` and `/MetricsCollector.StopMetrics`.
  - `RegisterPlugin(store, path)`:
    - calls `listen(path)` to serve `/metrics`.
    - registers runtime spec mount: host socket `path` -> plugin `/run/docker/metrics.sock` as `bind,ro`.
    - registers handler to call `StartMetrics` when plugin is handled.
  - `CleanupPlugin(store)`: iterates managed plugins by capability and calls `StopMetrics`; closes global `listener`.
  - `listen(path)`:
    - removes existing socket path (`os.Remove`), listens on Unix socket, serves `gometrics.Handler()` at `/metrics`.
    - `ReadHeaderTimeout: 5 * time.Minute` (explicit gosec suppression rationale in comment).
- **Dependencies**
  - Daemon plugin system: `daemon/pkg/plugin`, `pkg/plugingetter`, `pkg/plugins`.
  - OCI spec mounts: `opencontainers/runtime-spec/specs-go`.
  - Logging: `containerd/log`.
  - HTTP/net/os/time + `github.com/pkg/errors`.
- **Integration role**
  - Connects daemon metrics endpoint to managed plugins via mounted socket and lifecycle callbacks.
  - Enables plugin-side collectors to push/pull metrics through daemon-exposed endpoint.
- **Risks / caveats**
  - Global `listener` state implies singleton behavior; repeated registration paths could conflict.
  - `os.Remove(path)` is unconditional; misconfigured `path` can remove unexpected filesystem entry.
  - In `Handle` callback, `store.Get(...)` errors are silently ignored (early return, no log).
  - Cleanup/start failures are logged but non-fatal; partial plugin metrics state is possible.
- **Study notes**
  - Mounting socket read-only still permits connecting to Unix socket; `ro` mainly constrains filesystem mount semantics.
  - Handler wiring suggests Prometheus scrapes via plugin-accessible local socket endpoint.

### `sources/virtualization-containers/moby/daemon/internal/metrics/plugin_unsupported.go`

- **Purpose**: Windows stub implementation for plugin metrics hooks.
- **Important symbols/config**
  - Build tag: `//go:build windows`.
  - `RegisterPlugin(*plugin.Store, string) error { return nil }`
  - `CleanupPlugin(plugingetter.PluginGetter) {}`
- **Dependencies**
  - Imports plugin types only for signature compatibility.
- **Integration role**
  - Keeps cross-platform build behavior consistent while disabling Unix-socket metrics plugin feature on Windows.
- **Risks / caveats**
  - No-op behavior means capability is silently unavailable on Windows; callers must not assume plugin metrics lifecycle hooks run.
- **Study notes**
  - This file pairs with `plugin_unix.go` via build tags to provide platform-specific compilation paths.

