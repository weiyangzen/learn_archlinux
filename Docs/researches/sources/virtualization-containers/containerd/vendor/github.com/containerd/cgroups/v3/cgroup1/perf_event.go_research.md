# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/perf_event.go

Source group: `group-028717-fb8ef77a3eb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/blkio.go`
- **Purpose:** Implements v1 `blkio` controller create/update and blkio metrics collection.
- **Key symbols/config:** `NewBlkio`, `ProcRoot`, `blkioController.Create/Update/Stat`, `createBlkioSettings`, `readEntry`, `getDevices`; supports CFQ stats first, then throttle fallback.
- **Dependencies:** `specs.LinuxBlockIO`, `v1.BlkIOStat`, `/proc/partitions`, `blkio.*` pseudo-files.
- **Integration role:** Converts OCI BlockIO spec into file writes and normalizes kernel blkio stats into `v1.Metrics`.
- **Risks:** Parsing assumes expected kernel file formats; malformed `/proc/partitions` lines could break `getDevices`; stat path/file absence returns errors rather than partial stats.
- **Study notes:** Confirm behavior on non-CFQ schedulers and with mixed device mapper names; verify expected semantics of empty `Device` mapping.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/cgroup.go`
- **Purpose:** Core cgroup object lifecycle and operations (create/load/add/delete/stat/update/move/freeze/memory events/state).
- **Key symbols/config:** `New`, `Load`, `cgroup` struct (`mu`, `err`), `add`, `writeCgroupProcs` retry-on-`EINVAL`, `Delete`, `Stat` goroutine fan-out, `MoveTo`.
- **Dependencies:** `Subsystem` interfaces (`creator/stater/updater/deleter/pather`), `Path`, `InitOpts`, kernel cgroup files.
- **Integration role:** Central orchestrator tying per-controller implementations into one runtime control surface.
- **Risks:** Concurrent `Stat` writes assume controllers touch disjoint metrics fields; delete/move can race with process churn; sticky `c.err` turns object into deleted state.
- **Study notes:** Good file to trace end-to-end control flow from API call to controller file operations.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/control.go`
- **Purpose:** Defines public `Cgroup` interface and shared process/task types/constants.
- **Key symbols/config:** `Cgroup` methods, `Process`/`Task`, `cgroupProcs`, `cgroupTasks`, `defaultDirPerm`, mutable `defaultFilePerm`.
- **Dependencies:** `specs.LinuxResources`, `v1.Metrics`.
- **Integration role:** Contract layer that higher-level runtime code uses, implemented by `cgroup` in `cgroup.go`.
- **Risks:** `defaultFilePerm` default is zero and relies on test/runtime expectations for existing pseudo-files.
- **Study notes:** Treat as API surface reference before reading controller internals.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/cpu.go`
- **Purpose:** CPU controller for configuring quotas/shares/RT values and reading throttling stats.
- **Key symbols/config:** `Create` writes `cpu.rt_period_us`, `rt_runtime_us`, `shares`, `cfs_period_us`, `cfs_quota_us`; `Stat` parses `cpu.stat`.
- **Dependencies:** `specs.LinuxResources.CPU`, `parseKV`, `v1.CPUStat`.
- **Integration role:** Applies OCI CPU limits and reports throttling counters.
- **Risks:** Missing/unsupported files fail hard; no validation of combinations (left to kernel).
- **Study notes:** Pair with `cpuacct.go` since both populate `stats.CPU`.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/cpuacct.go`
- **Purpose:** CPU accounting controller collecting total/user/kernel/per-CPU usage.
- **Key symbols/config:** `Stat`, `getUsage` from `cpuacct.stat`, `percpuUsage` from `cpuacct.usage_percpu`, tick-to-ns conversion via `clockTicks`.
- **Dependencies:** `parseKV`, `readUint`, `getClockTicks`, `v1.CPUUsage`.
- **Integration role:** Supplies usage accounting fields complementary to `cpu` throttling data.
- **Risks:** Expects `user` and `system` keys to exist; conversion assumes Linux constant clock tick value.
- **Study notes:** Verify units expectations at call sites (nanoseconds after conversion).

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/cpuset.go`
- **Purpose:** Cpuset controller ensuring hierarchy has valid inherited `cpuset.cpus`/`cpuset.mems` before writes.
- **Key symbols/config:** `ensureParent`, `copyIfNeeded`, `getValues`, `isEmpty`, writes `cpuset.cpus`/`cpuset.mems`.
- **Dependencies:** filesystem recursion and parent inheritance behavior of cpuset cgroup.
- **Integration role:** Handles cpuset’s stricter initialization semantics that many controllers don’t need.
- **Risks:** Recursive parent creation/copy is subtle; incorrect root/path handling could propagate bad cpuset values.
- **Study notes:** Focus on `ensureParent` + `cleanPath` interaction for path safety.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/devices.go`
- **Purpose:** Devices controller applying allow/deny rules.
- **Key symbols/config:** `allowDeviceFile`, `denyDeviceFile`, `deviceString`, `deviceNumber` with wildcard support.
- **Dependencies:** `specs.LinuxDeviceCgroup`.
- **Integration role:** Enforces device access policy when `devices` subsystem is active.
- **Risks:** Order of writes matters for final allow/deny state; no conflict resolution in code.
- **Study notes:** Check caller-provided rule ordering in OCI spec translation path.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/errors.go`
- **Purpose:** Shared error values and error handling helpers.
- **Key symbols/config:** `ErrInvalidPid`, `ErrCgroupDeleted`, `ErrControllerNotActive` companion usage, `ErrorHandler`, `IgnoreNotExist`.
- **Dependencies:** stdlib `os.IsNotExist`.
- **Integration role:** Normalizes behavior across controller and lifecycle code.
- **Risks:** Error string matching elsewhere still possible; handlers can suppress important errors if misused.
- **Study notes:** Track where `ErrorHandler` is passed into `Stat()` for partial metrics behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/freezer.go`
- **Purpose:** Freezer controller for freeze/thaw and state polling.
- **Key symbols/config:** `Freeze`, `Thaw`, `waitState`, `changeState`, `state`.
- **Dependencies:** `freezer.state` cgroup file semantics.
- **Integration role:** Implements cgroup pause/resume features used by `cgroup.State/Freeze/Thaw`.
- **Risks:** Busy-loop with 1ms sleep and no timeout can block indefinitely if kernel never reaches target state.
- **Study notes:** Consider timeout/cancel behavior if integrating in long-running control loops.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/hierarchy.go`
- **Purpose:** Defines `Hierarchy` function type.
- **Key symbols/config:** `type Hierarchy func() ([]Subsystem, error)`.
- **Dependencies:** `Subsystem`.
- **Integration role:** Injection point for subsystem discovery strategy (`Default`, `Systemd`, single subsystem wrappers).
- **Risks:** None directly; behavior comes from hierarchy providers.
- **Study notes:** Small but foundational for initialization customization.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/hugetlb.go`
- **Purpose:** Hugetlb controller for setting limits and reading per-page-size usage stats.
- **Key symbols/config:** `NewHugetlb` loads `sizes`, `Create` writes `hugetlb.<size>.limit_in_bytes`, `Stat/readSizeStat`.
- **Dependencies:** `hugePageSizes()` from `utils.go`, `readUint`, `specs.HugepageLimits`.
- **Integration role:** Adds hugepage accounting/limits when host supports hugetlb.
- **Risks:** Fails if any size-specific stat file missing; relies on correct size normalization format.
- **Study notes:** Validate size string format compatibility with kernel filenames.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/memory.go`
- **Purpose:** Memory controller for limits, stats, OOM/pressure/threshold event registration.
- **Key symbols/config:** `MemoryEvent` interface; `MemoryThresholdEvent`, `OOMEvent`, `MemoryPressureEvent`; `IgnoreModules`, `OptionalSwap`; `Create/Update/Stat`, `memoryEvent`.
- **Dependencies:** `specs.LinuxMemory`, `v1.MemoryStat`, `unix.Eventfd`, memory cgroup files.
- **Integration role:** One of the richest controllers; both policy application and runtime telemetry/notifications.
- **Risks:** Update ordering logic for limit/swap is critical; unsupported modules can hard-fail unless ignored; eventfd lifecycle ownership is external after return.
- **Study notes:** Review module-ignore behavior (`memsw`, `kmem`) against target kernel config.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/named.go`
- **Purpose:** Generic named controller wrapper with only `Name` and `Path`.
- **Key symbols/config:** `NewNamed`, `namedController`.
- **Dependencies:** none beyond `filepath`.
- **Integration role:** Represents subsystems that need path presence without custom create/stat/update logic.
- **Risks:** Minimal; path composition only.
- **Study notes:** Used in defaults for `"systemd"` path entry.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/net_cls.go`
- **Purpose:** net_cls controller writing classid.
- **Key symbols/config:** `Create` writes `net_cls.classid` when `resources.Network.ClassID > 0`.
- **Dependencies:** `specs.LinuxResources.Network`.
- **Integration role:** Network packet classification support via classid tagging.
- **Risks:** No stat readback; silent no-op if classid unset/zero.
- **Study notes:** Confirm whether decimal classid format is expected by consumers.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/net_prio.go`
- **Purpose:** net_prio controller assigning per-interface priorities.
- **Key symbols/config:** `Create` iterates `resources.Network.Priorities`, writes `net_prio.ifpriomap`, `formatPrio`.
- **Dependencies:** `specs.LinuxResources.Network`.
- **Integration role:** Enables traffic prioritization by interface.
- **Risks:** Multiple writes overwrite/append behavior depends on kernel file semantics; code does not aggregate.
- **Study notes:** Verify kernel handling of repeated writes to `ifpriomap`.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/opts.go`
- **Purpose:** Initialization options and subsystem error policy.
- **Key symbols/config:** `InitOpts`, `InitConfig`, `InitCheck`, defaults (`RequireDevices`, `Default` hierarchy), `WithHierarchy`, deprecated `WithHiearchy`.
- **Dependencies:** used by `New` and `Load`.
- **Integration role:** Policy hook for strict vs permissive subsystem activation.
- **Risks:** Default requiring `devices` can fail in environments lacking active devices controller.
- **Study notes:** Important for runtime portability tuning.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/paths.go`
- **Purpose:** Path resolution strategies for cgroups across subsystems and existing process context.
- **Key symbols/config:** `Path` func type, `StaticPath`, `NestedPath`, `PidPath`, `existingPath`, `ErrControllerNotActive`, `subPath`.
- **Dependencies:** `ParseCgroupFile`, `getCgroupDestination`.
- **Integration role:** Decouples logical cgroup target from mount topology.
- **Risks:** Depends on `/proc` parsing and mountinfo mapping correctness; inactive controllers surface as `ErrControllerNotActive`.
- **Study notes:** Key file for understanding behavior differences between create-new and load-existing flows.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/perf_event.go`
- **Purpose:** Minimal perf_event controller path/name provider.
- **Key symbols/config:** `NewPerfEvent`, `PerfEventController`.
- **Dependencies:** none beyond path join.
- **Integration role:** Ensures perf_event subsystem can be included in hierarchy operations.
- **Risks:** No custom operations; relies on generic initialization.
- **Study notes:** Straightforward placeholder-style controller.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/pids.go`
- **Purpose:** PIDs controller for process count limit and stats.
- **Key symbols/config:** `Create` writes `pids.max` when limit > 0; `Stat` reads `pids.current` and `pids.max`.
- **Dependencies:** `readUint`, `specs.LinuxResources.Pids`, `v1.PidsStat`.
- **Integration role:** Enforces and reports per-cgroup process caps.
- **Risks:** Uses `readUint` where `"max"` maps to `0`, which can blur unlimited vs zero in consumers.
- **Study notes:** Check downstream interpretation of `stats.Pids.Limit == 0`.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/rdma.go`
- **Purpose:** RDMA controller limit write and current/max stats parsing.
- **Key symbols/config:** `createCmdString`, `Create`, `Stat`, `parseRdmaKV`, `toRdmaEntry`.
- **Dependencies:** `specs.LinuxResources.Rdma`, `v1.RdmaStat`, `parseUint`.
- **Integration role:** Supports RDMA resource control and reporting.
- **Risks:** `Create` returns on first matching device, so multiple RDMA devices in spec are not fully applied.
- **Study notes:** Multi-device handling is the first area to review for behavioral gaps.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/state.go`
- **Purpose:** Declares cgroup state enum-like string constants.
- **Key symbols/config:** `State`, `Unknown`, `Thawed`, `Frozen`, `Freezing`, `Deleted`.
- **Dependencies:** used by freezer and `cgroup.State()`.
- **Integration role:** Shared state vocabulary across APIs.
- **Risks:** None.
- **Study notes:** Keep aligned with kernel freezer state values and internal deleted marker.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/subsystem.go`
- **Purpose:** Subsystem naming, default subsystem list, and subsystem capability interfaces.
- **Key symbols/config:** `Name` constants, `Subsystems()`, interfaces (`creator`, `stater`, etc.), `SingleSubsystem`.
- **Dependencies:** `userns.RunningInUserNS`, `/sys/kernel/mm/hugepages` presence.
- **Integration role:** Type system backbone for controller polymorphism and discovery.
- **Risks:** Environment-conditional subsystem list affects behavior across hosts/user namespaces.
- **Study notes:** Compare `Subsystems()` vs `defaults()`/`Default()` usage paths for subtle differences.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/systemd.go`
- **Purpose:** Systemd-backed controller creating/deleting transient units and providing systemd-aware pathing.
- **Key symbols/config:** `Systemd()`, `Slice()`, `SystemdController.Create/Delete`, global `canDelegate` and `once`.
- **Dependencies:** `go-systemd/dbus`, `godbus/dbus`, transient unit APIs.
- **Integration role:** Bridges cgroup management with systemd slice/unit lifecycle.
- **Risks:** Delegate capability detection is global and one-time; unit name case mismatch in test stop call (`testdelegate` vs `testDelegate`) may leave noise.
- **Study notes:** Critical for systemd hosts; inspect unit naming/propagation semantics when debugging startup failures.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/ticks.go`
- **Purpose:** Provides hard-coded Linux clock tick value.
- **Key symbols/config:** `getClockTicks() -> 100`.
- **Dependencies:** consumed by `cpuacct` conversion.
- **Integration role:** Avoids cgo dependency for `_SC_CLK_TCK`.
- **Risks:** Assumes Linux constant remains valid for target environments.
- **Study notes:** Small but unit-conversion critical.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/utils.go`
- **Purpose:** Shared helpers for default subsystem construction, file parsing, path cleanup, and mount/cgroup discovery.
- **Key symbols/config:** `defaults`, `remove`, `readPids`, `hugePageSizes`, `readUint`, `parseUint`, `parseKV`, `ParseCgroupFile`, `getCgroupDestination`, `initializeSubsystem`.
- **Dependencies:** `containerd/cgroups/v3` parser, `docker/go-units`, kernel `/proc` and `/sys` files.
- **Integration role:** Utility backbone used across many controllers and lifecycle methods.
- **Risks:** `parseUint` maps negative values to `0` (compatibility but lossy); `readUint("max") -> 0` can hide unlimited semantics; mountinfo parsing assumptions are format-sensitive.
- **Study notes:** Best file to understand cross-controller conventions and edge-case handling.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup1/v1.go`
- **Purpose:** Default v1 hierarchy discovery and mountpoint detection.
- **Key symbols/config:** `Default()`, `v1MountPoint()`.
- **Dependencies:** `/proc/self/mountinfo`, `defaults`, `pathers`.
- **Integration role:** Main entry for discovering enabled controllers in single-hierarchy v1 setups.
- **Risks:** `v1MountPoint` returns first cgroup entry-derived directory; unusual mount layouts could affect detection.
- **Study notes:** Useful starting point for understanding how this package selects controller roots on real hosts.

