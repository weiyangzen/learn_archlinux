# Research: sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/blockio/kubernetes.go

Source group: `group-028895-f2a49f8a8eab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/blockio/blockio.go`
- **Purpose:** Core of block I/O class resolution: loads YAML config, validates quantities, resolves device wildcards/symlinks to block major:minor, checks scheduler compatibility, and builds in-memory `BlockIOParameters` per class.
- **Important symbols/config:** `classBlockIO` (global class→params map), `SetConfigFromFile`, `SetConfigFromData`, `SetConfig`, `GetClasses`, `devicesParametersToCgBlockIO`, `parseAndValidateQuantity`, `getCurrentIOSchedulers`, `platformInterface`/`defaultPlatform`, `sysfsBlockDeviceIOSchedulerPaths`.
- **Dependencies:** `sigs.k8s.io/yaml` (`UnmarshalStrict`), `k8s.io/apimachinery/pkg/api/resource` (quantity parsing), `golang.org/x/sys/unix` + `syscall.Stat_t` (major/minor), filesystem/sysfs (`/sys/block/*/queue/scheduler`), `goresctrl/pkg/path`.
- **Integration role:** Produces normalized class data consumed by OCI conversion (`oci.go`) and likely cgroup writers elsewhere in package; exposes logger injection and class enumeration for higher-level runtime integration.
- **Risks:** Global mutable state (`classBlockIO`, logger, `currentPlatform`) is not synchronized; scheduler parsing assumes sysfs format and path tokenization; device matching is best-effort (warnings + partial apply); `force=true` can silently degrade policy correctness.
- **Study notes:** Precedence is “last update wins” per device via `Update`; class-level weight (`Devices == nil`) is distinct from per-device parameters; throttling without `Devices` is explicitly ignored with joined error; wildcard/symlink origin tracking is for diagnostics.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/blockio/cgroups.go`
- **Purpose:** Defines canonical internal data model for blkio settings and helper mutation methods.
- **Important symbols/config:** `BlockIOParameters`, `DeviceWeight`, `DeviceRate`, `DeviceWeights`, `DeviceRates`, `NewBlockIOParameters` (`Weight=-1` sentinel), `Append`/`Update`, `DeviceParameters` interface.
- **Dependencies:** Pure internal types; no external imports.
- **Integration role:** Shared schema between config parsing (`blockio.go`) and OCI projection (`oci.go`), and likely cgroup fs writing paths in other package files.
- **Risks:** Sentinel semantics (`-1`, `0`, positive) must be consistently respected by all consumers; `Update` is linear scan (fine for small sets, potentially costly with many devices).
- **Study notes:** `Update` provides deterministic override behavior for duplicate `(major,minor)` entries, enabling layered class rules.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/blockio/config.go`
- **Purpose:** Declares external configuration schema for block I/O classes.
- **Important symbols/config:** `Config{Classes map[string][]DevicesParameters}`, `DevicesParameters` fields (`Devices`, `Throttle*`, `Weight`) as strings for Kubernetes-style quantity parsing.
- **Dependencies:** No imports; parsed by YAML logic in `blockio.go`.
- **Integration role:** Input contract for config file/data loaders; drives class construction pipeline.
- **Risks:** Stringly-typed numeric values defer validation to runtime; malformed or ambiguous quantities only surface during `SetConfig`.
- **Study notes:** `json:",omitempty"` tags are also used by YAML unmarshal path, supporting sparse configs and omission-based defaults.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/blockio/kubernetes.go`
- **Purpose:** Maps Kubernetes/CRI annotations to an effective blockio class name.
- **Important symbols/config:** `BlockioContainerAnnotation`, `BlockioPodAnnotation`, `BlockioPodAnnotationContainerPrefix`, `ContainerClassFromAnnotations`.
- **Dependencies:** `github.com/intel/goresctrl/pkg/kubernetes` helper `ContainerClassFromAnnotations`.
- **Integration role:** Annotation bridge used by container orchestration layers to select class before applying blkio/OCI settings.
- **Risks:** Function currently hardcodes `nil` error return (reserved error path), so upstream cannot distinguish malformed annotation states via this API.
- **Study notes:** Precedence logic is delegated entirely to shared kubernetes helper; this file defines blockio-specific annotation keys only.

### `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/blockio/oci.go`
- **Purpose:** Converts internal class parameters to OCI runtime-spec `LinuxBlockIO`.
- **Important symbols/config:** `OciLinuxBlockIO`, `ociLinuxWeightDevices`, `ociLinuxThrottleDevices`.
- **Dependencies:** `github.com/opencontainers/runtime-spec/specs-go`.
- **Integration role:** Output path for runtimes that consume OCI spec structs instead of direct cgroup fs writes.
- **Risks:** Missing class returns error; weight casts to `uint16` (safe only if upstream validation preserved range); conversion depends on `classBlockIO` global state being preloaded.
- **Study notes:** Nil slices are returned when empty (clean OCI output); each device entry preserves resolved `(major,minor)` and mapped rate/weight exactly from internal structures.

