# Research: sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/rdt/ctrlmongroup.go

Source group: `group-028898-4f0fa4415b94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/rdt/bitmask.go`
- **Purpose:** Core `bitmask` utilities for CAT/MBA parsing and formatting (64-bit mask handling, JSON form, human-readable list form).
- **Important symbols/config:**
  - `type bitmask uint64`
  - `listStr()` converts mask to cpuset-like ranges (`"0-3,6"`).
  - `listStrToBitmask()` parses range/list strings into masks.
  - `lsbOne()`, `msbOne()`, `lsbZero()` use `math/bits` for fast bit scans.
- **Dependencies:** `fmt`, `math/bits`, `strconv`, `strings`.
- **Integration role:** Used by config parsing and CAT overlay math to validate and transform user input into kernel `schemata` values.
- **Risks:** Edge-case shift/range behavior around high bit indexes can be subtle; parser rejects descending/invalid ranges but does not enforce semantic constraints beyond syntax.
- **Study notes:** This file is foundational; understanding `lsb/msb` helpers and list parsing is key to following CAT allocation logic.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/rdt/config.go`
- **Purpose:** Defines user-facing RDT config model and resolves it into runtime-ready partition/class schemas for CAT and MBA.
- **Important symbols/config:**
  - Public config types: `Config`, `CatConfig`, `MbaConfig`, `CacheIdCatConfig`, `CacheIdMbaConfig`, `CacheProportion`, `MbProportion`, `Options`.
  - Runtime types: `config`, `partitionSet`, `classSet`, `catSchema`, `mbSchema`, `catAllocation`.
  - Resolution pipeline: `resolve() -> resolvePartitions() + resolveClasses()`.
  - CAT alloc types implement `cacheAllocation` via `Overlay(...)`: absolute, percentage, percentage-range.
  - Per-cache-id defaults via `CacheIdAll` (`"all"`).
- **Dependencies:** Uses global hardware discovery `info`, global logger `log`, `utils.SortUint64s`/`DumpJSON`, JSON unmarshal helpers.
- **Integration role:** Central translation layer between YAML/JSON config and concrete kernel schemata strings consumed by group configuration.
- **Risks:**
  - Heavy reliance on global `info` state; invalid/uninitialized environment breaks resolution.
  - Strict consistency checks can hard-fail mixed/missing partition specs.
  - Integer/rounding behavior in percentage-to-bit resolution may surprise users for small masks/min-bit constraints.
- **Study notes:** Focus on `toSchema()` methods, `cacheResolver.resolveRelative/resolveAbsolute`, and CAT `Overlay()` methods; these govern most behavioral outcomes.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/rdt/ctrlmongroup.go`
- **Purpose:** Filesystem-backed implementation of CTRL/MON group lifecycle and monitoring data retrieval.
- **Important symbols/config:**
  - Interfaces: `CtrlGroup`, `ResctrlGroup`, `MonGroup`.
  - Concrete types: `ctrlGroup`, `monGroup`, `resctrlGroup`.
  - Test hooks: `groupCreateFunc`, `groupRemoveFunc`.
  - Key ops: `CreateMonGroup`, `DeleteMonGroup(s)`, `AddPids`, `GetMonData`.
- **Dependencies:** `os`, `filepath`, `syscall`, globals `rdt`, `info`, `log`.
- **Integration role:** Operational bridge to resctrl filesystem (`tasks`, `schemata`, `mon_data`), used by higher-level API and metrics exporters.
- **Risks:**
  - Concurrent file-system mutations can race with discovery/deletion.
  - `AddPids` ignores `ESRCH` per PID (best effort), which may hide transient assignment failures.
  - Monitoring read path is tolerant (logs and continues), so partial data is expected.
- **Study notes:** Track `relPath()/path()` semantics for root vs mon groups; key to understanding on-disk layout.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/rdt/info.go`
- **Purpose:** Detects resctrl mount and hardware/software RDT capabilities from kernel files.
- **Important symbols/config:**
  - `resctrlInfo` global capability snapshot.
  - Feature structs: `catInfoAll/catInfo`, `l3MonInfo`, `mbInfo`.
  - Discovery functions: `getRdtInfo`, `getCatInfo`, `getL3MonInfo`, `getMBInfo`, `getCacheIds`, `getResctrlMountInfo`.
- **Dependencies:** Linux filesystem contracts (`/proc/mounts`, resctrl `info/*`, `schemata` format).
- **Integration role:** Supplies runtime feature flags/limits (`cbm_mask`, `min_cbm_bits`, `num_closids`, MB mode) that drive config validation and schema generation.
- **Risks:**
  - Tight coupling to kernel file format/naming; unexpected format changes fail initialization.
  - `mba_MBps` mode inferred from mount options, not MB info directory.
- **Study notes:** `Supported()` methods define feature gates used throughout the package.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/rdt/kubernetes.go`
- **Purpose:** Resolves effective RDT class from Kubernetes/CRI annotations and enforces class validity/policy.
- **Important symbols/config:**
  - Annotation keys: `RdtContainerAnnotation`, `RdtPodAnnotation`, `RdtPodAnnotationContainerPrefix`.
  - `ContainerClassFromAnnotations(...)`.
- **Dependencies:** `github.com/intel/goresctrl/pkg/kubernetes`, global `rdt` state and resolved class config.
- **Integration role:** Admission/control-plane helper for mapping pod/container metadata to goresctrl class names.
- **Risks:**
  - Requires initialized RDT state when annotations specify class.
  - Enforces deny flags (`DenyPodAnnotation`, `DenyContainerAnnotation`) which can reject workloads if misconfigured.
- **Study notes:** Behavior depends on annotation origin precedence from external kubernetes helper.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/rdt/otel.go`
- **Purpose:** Exposes RDT monitoring data as OpenTelemetry observable instruments.
- **Important symbols/config:**
  - `RegisterOpenTelemetryInstruments`, `registerInstrument`, `createInstrument`.
  - Observation path: `observeInstrument` -> `observeGroup`.
  - Attribute enrichment via `getMonGroupAttributes` + global `customLabels`.
- **Dependencies:** `go.opentelemetry.io/otel/metric`, `attribute`, package APIs (`GetClasses`, `GetMonFeatures`).
- **Integration role:** Parallel to Prometheus exporter; allows OTel-native metric ingestion without separate adapter.
- **Risks:**
  - Spawns goroutines per monitoring group on each callback; large group counts may increase collection overhead.
  - Unknown features mapped heuristically; metric type choice may not match semantic expectations.
- **Study notes:** Metric names are normalized to `l3.*`; cache ID emitted as string attribute.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/rdt/prometheus.go`
- **Purpose:** Prometheus collector for L3 monitoring metrics from classes and mon groups.
- **Important symbols/config:**
  - `collector` implementing `prometheus.Collector`.
  - `RegisterCustomPrometheusLabels` controls extra labels sourced from mon-group annotations.
  - `describeL3`, `collectGroupMetrics`, `promValueTypeL3`.
- **Dependencies:** `github.com/prometheus/client_golang/prometheus`, package monitoring APIs and annotation registry.
- **Integration role:** Primary scrape-friendly exporter for CMT/MBM stats.
- **Risks:**
  - Descriptor map has no explicit locking; expected safe only under Prometheus collector call model.
  - Per-mon-group goroutines can add overhead at high cardinality.
  - Custom labels increase metric cardinality quickly.
- **Study notes:** Label set is fixed per feature descriptor; custom label registration should happen before scrape starts.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/rdt/rdt.go`
- **Purpose:** Top-level package control plane: initialization, configuration load/apply, class discovery, and annotation registry.
- **Important symbols/config:**
  - Constants: `RootClassName`, `RootClassAlias`.
  - Globals: `log`, `info`, `rdt`.
  - Lifecycle APIs: `Initialize`, `SetConfig`, `SetConfigFromData/File`, `GetClass(es)`, `MonSupported`, `GetMonFeatures`.
  - Internal apply path: `setConfig` -> `configureResctrl`.
- **Dependencies:** `sigs.k8s.io/yaml`, filesystem operations, resolved config and group implementations.
- **Integration role:** Orchestrates entire RDT management flow and mediates all external callers.
- **Risks:**
  - Global mutable singleton state; not designed for multi-instance isolation.
  - `force=false` prevents deleting non-empty stale groups; operationally safer but may block config changes.
  - Annotation registry is in-memory and reset on `Initialize()`.
- **Study notes:** `configureResctrl` cleanup/apply order and `cmdError()` (`info/last_cmd_status`) are key for understanding failure surfaces.

