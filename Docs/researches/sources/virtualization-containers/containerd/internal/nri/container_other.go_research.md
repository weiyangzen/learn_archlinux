# Research: sources/virtualization-containers/containerd/internal/nri/container_other.go

Source group: `group-028493-a597afe56477`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/internal/nri/config.go`
- **Purpose:** Defines NRI runtime configuration and converts it into `nri.Option` values for adaptation initialization.
- **Important symbols/configuration:**
  - `Config` fields: enable/disable, socket/plugin paths, plugin timeouts, external connection toggle, default validator config.
  - `DefaultConfig()`: seeds defaults from `nri` package constants.
  - `toOptions()`: builds options including socket/path settings, validator, metrics (`newNRIMetrics()`), and ttrpc OpenTelemetry interceptors.
  - `ConfigureTimeouts()`: sets global NRI plugin registration/request timeouts.
- **Dependencies:** `containerd/internal/tomlext`, `containerd/nri/pkg/adaptation`, default validator plugin config, `ttrpc`, `otelttrpc`.
- **Integration role:** Entry-point glue between containerd config (TOML/JSON) and the NRI adaptation engine in `nri.go`.
- **Risks:** Timeout setters are global; misconfiguration can affect all plugin interactions. Empty paths skip option injection (can be intentional or accidental).
- **Study notes:** Observability and RPC interception are enabled centrally here, not in call sites.

### `sources/virtualization-containers/containerd/internal/nri/container.go`
- **Purpose:** Defines container abstraction used by NRI bridge and common conversion to NRI container model.
- **Important symbols/configuration:**
  - `ContainerStatus`, `Container`, `LinuxContainer` interfaces.
  - `commonContainerToNRI()` maps shared fields/status into `*nri.Container`.
  - `containersToNRI()` batch conversion via platform-specific `containerToNRI()`.
- **Dependencies:** `containerd/nri/pkg/adaptation` types (`Mount`, `Hooks`, `User`, etc.).
- **Integration role:** Decouples containerd internals from NRI schema; domain implementations satisfy these interfaces.
- **Risks:** Assumes `GetStatus()` is non-nil; nil status would panic. Field completeness depends on caller implementations.
- **Study notes:** Linux-specific fields are intentionally deferred to build-tagged files.

### `sources/virtualization-containers/containerd/internal/nri/container_linux.go`
- **Purpose:** Linux-only enrichment of container conversion.
- **Important symbols/configuration:** `containerToNRI()` adds `nri.LinuxContainer` fields (namespaces, devices/resources, OOM score, cgroup, I/O priority, scheduler, net devices, RDT, seccomp, sysctl).
- **Dependencies:** Linux build tag, `nri.Int()` helper for optional OOM score pointer conversion.
- **Integration role:** Ensures plugin view includes Linux runtime/resource/security details.
- **Risks:** Assumes `GetLinuxContainer()` returns non-nil valid object; nil may panic when dereferenced.
- **Study notes:** This is the only place Linux container-specific metadata gets attached before plugin RPCs.

### `sources/virtualization-containers/containerd/internal/nri/container_other.go`
- **Purpose:** Non-Linux fallback conversion.
- **Important symbols/configuration:** `containerToNRI()` returns only common container fields.
- **Dependencies:** `!linux` build tag.
- **Integration role:** Keeps API buildable cross-platform without Linux-specific runtime structures.
- **Risks:** Plugins on non-Linux won’t receive Linux resource/security metadata.
- **Study notes:** Mirrors Linux split pattern used for pod sandbox conversion too.

### `sources/virtualization-containers/containerd/internal/nri/domain.go`
- **Purpose:** Registry and dispatcher for namespace-scoped NRI domains (pods/containers + update/eviction operations).
- **Important symbols/configuration:**
  - `Domain` interface (listing, lookup, update, eviction).
  - Global `domains` (`domainTable`) with mutex-protected map.
  - `RegisterDomain()`, `list*`, `getContainer()`, `updateContainers()`, `evictContainers()`.
- **Dependencies:** containerd `namespaces.WithNamespace`, `errdefs`, `log`, NRI update/eviction types.
- **Integration role:** Routes plugin-driven updates/evictions to the correct containerd namespace implementation.
- **Risks:** `getContainer` scans all domains and notes possible cross-namespace ID collisions (explicit TODO). Per-call locking + repeated scans can become expensive at scale.
- **Study notes:** Update failure semantics: only non-`IgnoreFailure` updates contribute to returned failure list.

### `sources/virtualization-containers/containerd/internal/nri/metrics.go`
- **Purpose:** Implements NRI metrics adapter for plugin calls, latency, adjustments, and active plugin count.
- **Important symbols/configuration:**
  - Global metrics in `init()` under namespace `containerd_nri_*`.
  - `nriMetrics` implementing `nri.Metrics`.
  - `RecordPluginInvocation`, `RecordPluginLatency`, `RecordPluginAdjustments`, `UpdatePluginCount`.
  - `getErrorType()` maps context and gRPC errors to snake_case labels via `grpcCodeToSnake`.
- **Dependencies:** `docker/go-metrics`, Prometheus-compatible gatherer path, gRPC `status/codes`.
- **Integration role:** Wired from `Config.toOptions()` via `nri.WithMetrics(...)`, so adaptation runtime invokes these hooks.
- **Risks:** New/unknown gRPC codes collapse to `"unknown_code"`/`"other"` (reduced error granularity).
- **Study notes:** Label normalization is explicitly done to follow Prometheus naming conventions.

### `sources/virtualization-containers/containerd/internal/nri/metrics_test.go`
- **Purpose:** Verifies metric recording behavior and label/type correctness.
- **Important symbols/configuration:**
  - Tests for invocation status/error label mapping, latency histogram, adjustment counters, plugin gauge.
  - Helpers: `assertCounter`, `assertGauge`, `assertTimer`, `matchesLabels`.
- **Dependencies:** Prometheus default gatherer, `testify`, gRPC status/codes.
- **Integration role:** Regression guard for observability contract (metric names + labels).
- **Risks:** Uses global default gatherer and “greater-or-equal” assertions, so tests are tolerant to prior metric increments but can hide exact-count regressions.
- **Study notes:** Coverage explicitly includes context cancellation/deadline and gRPC code mapping cases.

### `sources/virtualization-containers/containerd/internal/nri/nri.go`
- **Purpose:** Core containerd↔NRI orchestration layer implementing lifecycle callbacks and plugin synchronization/update handling.
- **Important symbols/configuration:**
  - `API` interface for pod/container lifecycle hooks and plugin sync blocking.
  - `local` struct with mutex, config, `*nri.Adaptation`, and container state map.
  - `New()` initializes adaptation with sync/update callbacks and options; honors disable flag.
  - Lifecycle methods (`RunPodSandbox`, `CreateContainer`, `UpdateContainer`, `StopContainer`, `RemoveContainer`, etc.).
  - Sync/update helpers: `syncPlugin`, `updateFromPlugin`, `applyUpdates`, `evictContainers`.
  - State helpers: `setState`, `needsStopping`, `needsRemoval`.
- **Dependencies:** `containerd/version`, `containerd/log`, NRI adaptation package, global `domains` registry.
- **Integration role:** Main runtime bridge; translates events into NRI RPCs and applies plugin-suggested updates/evictions back into domains.
- **Risks:**
  - Several plugin-induced update/eviction failures are logged and intentionally ignored (TODOs), so divergence can persist.
  - Uses one coarse mutex for most operations; protects state but can serialize high event volume.
  - `NotifyContainerExit` runs async goroutine that acquires same lock; potential backlog under contention.
- **Study notes:** `UpdateContainer` treats last plugin update entry as return value resources for caller, applying earlier updates separately.

### `sources/virtualization-containers/containerd/internal/nri/sandbox.go`
- **Purpose:** Defines pod sandbox abstraction and common conversion to NRI pod schema.
- **Important symbols/configuration:**
  - `PodSandbox` and `LinuxPodSandbox` interfaces.
  - `commonPodSandboxToNRI()` and `podSandboxesToNRI()`.
- **Dependencies:** NRI adaptation pod/resource types.
- **Integration role:** Parallel to container abstraction; provides plugin-facing pod metadata for lifecycle and sync flows.
- **Risks:** Similar interface contract risk: incomplete implementations can yield partial metadata.
- **Study notes:** Linux-only enrichment is separated into build-tagged file.

### `sources/virtualization-containers/containerd/internal/nri/sandbox_linux.go`
- **Purpose:** Linux-only pod conversion enrichment.
- **Important symbols/configuration:** `podSandboxToNRI()` attaches `nri.LinuxPodSandbox` (namespaces, pod overhead/resources, cgroup parent/path, resources).
- **Dependencies:** Linux build tag and NRI Linux pod schema.
- **Integration role:** Supplies Linux scheduling/resource context to plugins for pod-level decisions.
- **Risks:** Assumes `GetLinuxPodSandbox()` non-nil.
- **Study notes:** This complements `UpdatePodSandbox` flows in `nri.go` where Linux resources are passed to plugins.

### `sources/virtualization-containers/containerd/internal/nri/sandbox_other.go`
- **Purpose:** Non-Linux pod conversion fallback.
- **Important symbols/configuration:** `podSandboxToNRI()` returns common pod structure only.
- **Dependencies:** `!linux` build tag.
- **Integration role:** Maintains cross-platform buildability with reduced pod detail.
- **Risks:** No Linux cgroup/resource context for plugins on non-Linux targets.
- **Study notes:** Clean platform split; behavior mirrors container conversion strategy.

