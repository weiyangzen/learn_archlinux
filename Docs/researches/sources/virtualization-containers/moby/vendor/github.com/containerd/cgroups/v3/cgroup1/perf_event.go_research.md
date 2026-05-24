# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/cgroups/v3/cgroup1/perf_event.go

Source group: `group-033104-a6135c8d88a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `.../cgroup1/blkio.go`
- **Purpose & integration:** Implements cgroup v1 `blkio` controller create/update/stat flows; wired into overall `Cgroup.Stat()` and resource apply path.
- **Key symbols/config:** `blkioController`, `NewBlkio(root, options...)`, `ProcRoot(...)`, `createBlkioSettings(...)`, `readEntry(...)`, `getDevices(...)`; writes `blkio.*` control files and reads both CFQ and `throttle.*` stats.
- **Dependencies:** OCI runtime spec (`specs.LinuxBlockIO`), local stats types (`v1.BlkIOStat`, `v1.BlkIOEntry`), `/proc/partitions`, helpers like `defaultFilePerm`.
- **Risks & study notes:** Parsing expects strict kernel line formats; missing device mapping yields empty `Device` name; CFQ-first then throttle fallback handles mixed schedulers, but any unexpected token shape returns hard error.

## FILE: `.../cgroup1/cgroup.go`
- **Purpose & integration:** Core cgroup object lifecycle and operations (`New`, `Load`, `Add*`, `Delete`, `Stat`, `Update`, `Processes/Tasks`, `Freeze/Thaw`, `MoveTo`, memory event registration).
- **Key symbols/config:** `cgroup{path, subsystems, mu, err}`, `writeCgroupProcs` retry-on-`EINVAL`, `subsystemsFilter`, `checkExists`; deletion marks terminal `ErrCgroupDeleted`.
- **Dependencies:** Subsystem interfaces (`creator/stater/updater/deleter/pather`), path resolver `Path`, kernel cgroup files (`cgroup.procs`, `tasks`), sync primitives.
- **Risks & study notes:** `Stat` runs subsystem `Stat` calls concurrently against one shared `stats` struct (possible field-write race if overlapping writers); `MoveTo` filters “no such process” by string match; long operations hold `c.mu`, reducing concurrency.

## FILE: `.../cgroup1/control.go`
- **Purpose & integration:** Declares public `Cgroup` interface and core process/task types used across controller implementations.
- **Key symbols/config:** `procType` (`cgroup.procs`/`tasks`), `defaultDirPerm`, mutable `defaultFilePerm` test hook, `Process`/`Task` structs, `Cgroup` method contract.
- **Dependencies:** OCI resources and v1 metrics types.
- **Risks & study notes:** `defaultFilePerm` default is `0` (relies on cgroup pseudo-files existing in real systems; tests override behavior).

## FILE: `.../cgroup1/cpu.go`
- **Purpose & integration:** CPU controller for setting cpu/cfs/rt knobs and collecting throttling stats.
- **Key symbols/config:** `cpuController`, `Create/Update` write `cpu.rt_period_us`, `cpu.rt_runtime_us`, `cpu.shares`, `cpu.cfs_period_us`, `cpu.cfs_quota_us`; `Stat` parses `cpu.stat`.
- **Dependencies:** `specs.LinuxResources.CPU`, `parseKV`, `v1.CPUStat`.
- **Risks & study notes:** Only throttling fields are read here; total usage comes from `cpuacct` controller, so both must be active for full CPU metrics.

## FILE: `.../cgroup1/cpuacct.go`
- **Purpose & integration:** Reads CPU accounting usage totals, user/system split, and per-CPU usage.
- **Key symbols/config:** `cpuacctController.Stat`, `getUsage`, `percpuUsage`, `clockTicks` and `nanosecondsInSecond` conversion.
- **Dependencies:** `cpuacct.stat`, `cpuacct.usage`, `cpuacct.usage_percpu`, `parseKV`, `readUint`.
- **Risks & study notes:** Assumes `user` and `system` keys exist in `cpuacct.stat`; conversion uses hardcoded 100 ticks (Linux-oriented assumption).

## FILE: `.../cgroup1/cpuset.go`
- **Purpose & integration:** Handles cpuset hierarchy setup and inheritance of `cpuset.cpus`/`cpuset.mems` to make child groups valid.
- **Key symbols/config:** `ensureParent`, `copyIfNeeded`, `isEmpty`, `Create/Update`; writes `cpuset.cpus` and `cpuset.mems` from `resources.CPU`.
- **Dependencies:** filesystem path recursion, `cleanPath`, OCI CPU fields.
- **Risks & study notes:** cpuset correctness depends on parent files being populated; empty or missing parent values can fail child initialization.

## FILE: `.../cgroup1/devices.go`
- **Purpose & integration:** Applies device allow/deny rules for v1 devices controller.
- **Key symbols/config:** `allowDeviceFile`, `denyDeviceFile`, `Create/Update`, `deviceString`, wildcard handling via `deviceNumber`.
- **Dependencies:** `specs.LinuxDeviceCgroup` and cgroup pseudo-files `devices.allow`/`devices.deny`.
- **Risks & study notes:** Behavior depends on kernel parser side effects per write; malformed type/access fields propagate directly to kernel write errors.

## FILE: `.../cgroup1/errors.go`
- **Purpose & integration:** Central error constants and error-handler plumbing for cgroup operations.
- **Key symbols/config:** `ErrInvalidPid`, `ErrControllerNotActive`, `ErrCgroupDeleted`, etc.; `ErrorHandler`, `IgnoreNotExist`, `errPassthrough`.
- **Dependencies:** standard `errors`, `os`.
- **Risks & study notes:** Error-handler behavior changes `Stat` failure semantics; callers must choose strict vs ignore patterns intentionally.

## FILE: `.../cgroup1/freezer.go`
- **Purpose & integration:** Implements freezer state transitions for pause/resume semantics.
- **Key symbols/config:** `Freeze`, `Thaw`, `waitState`, `changeState`, `state`; uses `freezer.state`.
- **Dependencies:** `State` enum, filesystem writes/reads.
- **Risks & study notes:** `waitState` loops until convergence with no timeout; can spin indefinitely if kernel never reaches target state.

## FILE: `.../cgroup1/hierarchy.go`
- **Purpose & integration:** Defines `Hierarchy` function type to supply subsystem sets for initialization.
- **Key symbols/config:** `type Hierarchy func() ([]Subsystem, error)`.
- **Dependencies:** `Subsystem` interface.
- **Risks & study notes:** Minimal file, but hierarchy selection is high-impact for which controllers become active.

## FILE: `.../cgroup1/hugetlb.go`
- **Purpose & integration:** HugeTLB controller for limit writes and per-page-size stats reads.
- **Key symbols/config:** `NewHugetlb` (detect sizes), `Create` writes `hugetlb.<size>.limit_in_bytes`, `Stat/readSizeStat`.
- **Dependencies:** `hugePageSizes()` helper, `readUint`, OCI hugepage limits, `v1.HugetlbStat`.
- **Risks & study notes:** Requires host hugepage support and matching files; missing size-specific files fail stat collection.

## FILE: `.../cgroup1/memory.go`
- **Purpose & integration:** Full memory controller: apply limits, parse memory + OOM stats, and register eventfd notifications.
- **Key symbols/config:** memory event types (`OOMEvent`, `MemoryThresholdEvent`, `MemoryPressureEvent`), `IgnoreModules`, `OptionalSwap`, `Create/Update/Stat`, `memoryEvent`.
- **Dependencies:** `specs.LinuxMemory`, many `memory.*` files, `unix.Eventfd`, `parseKV/readUint`.
- **Risks & study notes:** `Update` reorder logic comment says swap-first, but current swap is between indexes 0/1 (limit/soft limit), worth validating; module-ignore behavior is essential on kernels lacking `memsw/kmem`.

## FILE: `.../cgroup1/named.go`
- **Purpose & integration:** Generic named controller path wrapper for mountpoints like `systemd`.
- **Key symbols/config:** `namedController{Name, Path}`, `NewNamed`.
- **Dependencies:** `filepath.Join`.
- **Risks & study notes:** No create/stat/update methods; only contributes path identity in subsystem lists.

## FILE: `.../cgroup1/net_cls.go`
- **Purpose & integration:** Writes network class ID for traffic classification.
- **Key symbols/config:** `netclsController.Create/Update`, writes `net_cls.classid` if `resources.Network.ClassID > 0`.
- **Dependencies:** OCI network resources, strconv formatting.
- **Risks & study notes:** Silent no-op when class ID missing/zero; expected behavior for optional controller.

## FILE: `.../cgroup1/net_prio.go`
- **Purpose & integration:** Applies per-interface network priorities.
- **Key symbols/config:** `netprioController.Create`, `formatPrio(name, prio)`, writes `net_prio.ifpriomap`.
- **Dependencies:** OCI `resources.Network.Priorities`.
- **Risks & study notes:** Writes once per entry; correctness relies on kernel file semantics for repeated writes.

## FILE: `.../cgroup1/opts.go`
- **Purpose & integration:** Initialization policy and hierarchy options for `New`/`Load`.
- **Key symbols/config:** `InitOpts`, `InitConfig`, `InitCheck`, `AllowAny`, `RequireDevices`, `WithHierarchy`, deprecated `WithHiearchy`.
- **Dependencies:** subsystem names and errors.
- **Risks & study notes:** Default policy requires devices subsystem; this can fail in constrained environments unless caller overrides `InitCheck`.

## FILE: `.../cgroup1/paths.go`
- **Purpose & integration:** Path strategy layer mapping subsystem names to cgroup-relative paths.
- **Key symbols/config:** `Path` type, `StaticPath`, `NestedPath`, `PidPath`, `existingPath`, `subPath`, `ErrControllerNotActive`.
- **Dependencies:** `/proc/*/cgroup` parsing, mount destination lookup.
- **Risks & study notes:** Correctness depends on mountinfo parsing and subsystem naming (`name=<controller>` fallback for named hierarchies).

## FILE: `.../cgroup1/perf_event.go`
- **Purpose & integration:** Minimal controller for perf_event hierarchy path participation.
- **Key symbols/config:** `PerfEventController{Name, Path}`, `NewPerfEvent`.
- **Dependencies:** none beyond path joins.
- **Risks & study notes:** No create/stat/update logic; inclusion is structural for membership and task placement.

## FILE: `.../cgroup1/pids.go`
- **Purpose & integration:** PIDs controller for max process limits and usage stats.
- **Key symbols/config:** `pidsController.Create/Update/Stat`, writes `pids.max`, reads `pids.current` and `pids.max`.
- **Dependencies:** OCI `resources.Pids`, `readUint`, `v1.PidsStat`.
- **Risks & study notes:** `readUint` maps `"max"` to `0`, so unlimited may appear as zero (back-compat behavior to remember in consumers).

## FILE: `.../cgroup1/rdma.go`
- **Purpose & integration:** RDMA controller for HCA handle/object limits and stats parsing.
- **Key symbols/config:** `createCmdString`, `Create/Update`, `parseRdmaKV`, `toRdmaEntry`, `Stat`.
- **Dependencies:** OCI `resources.Rdma`, `rdma.current` / `rdma.max`, local parse helpers.
- **Risks & study notes:** `Create` returns on first eligible map entry, so only one device limit may be written; stats return nil if file lengths differ (device hot-remove tolerance).

## FILE: `.../cgroup1/state.go`
- **Purpose & integration:** Defines lifecycle/freezer state enum for cgroup state APIs.
- **Key symbols/config:** `State` with `Unknown`, `Thawed`, `Frozen`, `Freezing`, `Deleted`.
- **Dependencies:** referenced by freezer and `cgroup.State()`.
- **Risks & study notes:** `Unknown` is empty string; callers should not treat empty as success state.

## FILE: `.../cgroup1/subsystem.go`
- **Purpose & integration:** Declares subsystem names/interfaces and default subsystem list logic.
- **Key symbols/config:** `Name` constants, interface contracts (`creator/stater/updater/...`), `Subsystems()`, `SingleSubsystem(...)`.
- **Dependencies:** user namespace detection (`moby/sys/userns`), host hugepage presence.
- **Risks & study notes:** Devices omitted in userns; hugetlb conditional on host path, so active controller set varies by runtime environment.

## FILE: `.../cgroup1/systemd.go`
- **Purpose & integration:** Systemd-backed controller for transient unit creation/deletion in cgroup v1 setups.
- **Key symbols/config:** `Systemd()`, `Slice(...)`, `SystemdController.Create/Delete`, delegate capability probe via `once.Do`.
- **Dependencies:** `go-systemd/dbus`, `godbus/dbus`, transient unit properties (`CPUAccounting`, `MemoryAccounting`, `BlockIOAccounting`, optional `Delegate`).
- **Risks & study notes:** Global `canDelegate` probe is process-wide; D-Bus/unit-name handling errors propagate directly and can block cgroup creation.

## FILE: `.../cgroup1/ticks.go`
- **Purpose & integration:** Provides CPU clock tick constant for cpuacct conversion without cgo.
- **Key symbols/config:** `getClockTicks() -> 100`.
- **Dependencies:** used by `cpuacct.go`.
- **Risks & study notes:** Assumes Linux constant behavior; portability outside expected environments is limited.

## FILE: `.../cgroup1/utils.go`
- **Purpose & integration:** Shared helpers for default subsystem construction, parsing, filesystem retries, mountinfo lookup, and path normalization.
- **Key symbols/config:** `defaults`, `remove`, `readPids`, `hugePageSizes`, `readUint`, `parseUint`, `parseKV`, `ParseCgroupFile*`, `getCgroupDestination`, `initializeSubsystem`.
- **Dependencies:** `containerd/cgroups` unified parser, `docker/go-units`, userns detection, `/proc/self/mountinfo`, `/sys/kernel/mm/hugepages`.
- **Risks & study notes:** `readUint("max") => 0` and negative parse coercion to `0` are compatibility choices that can hide sentinel semantics; mountinfo parsing is format-sensitive.

## FILE: `.../cgroup1/v1.go`
- **Purpose & integration:** Entry points for default v1 hierarchy discovery and root mountpoint resolution.
- **Key symbols/config:** `Default()`, `v1MountPoint()`.
- **Dependencies:** `defaults(root)`, `/proc/self/mountinfo`, path filtering by existing subsystem roots.
- **Risks & study notes:** `v1MountPoint()` picks first `cgroup` entry and returns parent dir of mountpoint field; assumes mountinfo layout and single-hierarchy expectations.

