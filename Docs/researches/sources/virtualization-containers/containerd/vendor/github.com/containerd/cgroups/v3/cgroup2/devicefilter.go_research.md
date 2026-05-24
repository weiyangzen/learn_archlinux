# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/cgroups/v3/cgroup2/devicefilter.go

Source group: `group-028719-72bdd42eeb27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `cpu.go`
- **Purpose**: Models cgroup v2 CPU settings and serializes/deserializes `cpu.max`, `cpu.weight`, `cpuset.cpus`, `cpuset.mems`.
- **Important symbols/config**:
  - `CPUMax` (`"quota period"` string form), defaults: `"max 100000"`.
  - `NewCPUMax(quota, period)` builds kernel-compatible string.
  - `CPUMax.extractQuotaAndPeriod()` parses for systemd translation.
  - `CPU.Values()` emits `Value` entries for filesystem writes.
- **Dependencies**: `strconv`, `strings`, `math`; shared `ErrInvalidFormat`, `Value`.
- **Integration role**: Used by `Resources.Values()` and `NewSystemd()` (CPU quota mapping).
- **Risks**:
  - Parser only accepts 1–2 space-separated tokens; malformed whitespace formats fail.
  - `"max"` maps to `math.MaxInt64`, which callers must interpret correctly.
- **Study notes**: Key bridge between OCI CPU config and both direct cgroup fs writes and systemd property conversion.

## `devicefilter.go`
- **Purpose**: Builds eBPF instruction program for cgroup v2 device allow/deny policy from OCI `LinuxDeviceCgroup` rules.
- **Important symbols/config**:
  - `DeviceFilter(devices)` compiles full program.
  - `program.init()` loads `bpf_cgroup_dev_ctx` fields into BPF registers.
  - `appendDevice()` emits match block + `acceptBlock(allow)` return.
  - `hasWildCard` short-circuits trailing rules once full wildcard is encountered.
  - `license = "Apache"` for kernel verifier.
- **Dependencies**: `github.com/cilium/ebpf/asm`, OCI specs, `golang.org/x/sys/unix`.
- **Integration role**: Called by `setDevices()` in `manager.go`, then attached via `LoadAttachCgroupDeviceFilter`.
- **Risks**:
  - Assumes `dev.Major`/`dev.Minor` pointers are non-nil.
  - Error text for minor overflow prints `dev.Major` (likely typo).
  - Rule evaluation order is reversed intentionally; misuse breaks OCI semantics.
- **Study notes**: This is the policy compiler; correctness depends on preserving OCI rule precedence.

## `ebpf.go`
- **Purpose**: Loads and attaches/detaches compiled device-filter eBPF program to a cgroup directory FD.
- **Important symbols/config**:
  - `LoadAttachCgroupDeviceFilter(insts, license, dirFD)` creates `ebpf.ProgramSpec{Type: CGroupDevice}` and attaches with `BPF_F_ALLOW_MULTI`.
  - `isRWM()` checks full `rwm` permission set.
  - `canSkipEBPFError()` allows attach failures only for deny-all-ish rule sets.
- **Dependencies**: `github.com/cilium/ebpf`, `link`, OCI specs, `unix`.
- **Integration role**: Runtime attach path used by `setDevices()`; skip logic controls behavior on eBPF-unavailable hosts.
- **Risks**:
  - Returned closer only detaches; explicit program close lifecycle is implicit.
  - Skip logic is narrow; mixed allow/partial-access rules fail hard on attach errors.
- **Study notes**: Critical compatibility boundary between cgroup config intent and kernel eBPF capability.

## `errors.go`
- **Purpose**: Defines package-level sentinel errors.
- **Important symbols/config**:
  - `ErrInvalidFormat`
  - `ErrInvalidGroupPath`
- **Dependencies**: stdlib `errors`.
- **Integration role**: Shared parse/validation contract across files (`cpu`, `utils`, `paths`, `Value.write`).
- **Risks**: Coarse-grained error categories can obscure exact parse/write failure source.
- **Study notes**: Useful for caller-side branching and tests around invalid input behavior.

## `hugetlb.go`
- **Purpose**: Represents hugeTLB limits and converts them into cgroup v2 file writes.
- **Important symbols/config**:
  - `HugeTlb` slice of `HugeTlbEntry{HugePageSize, Limit}`.
  - `Values()` writes `hugetlb.<size>.max`.
- **Dependencies**: `strings`; shared `Value`.
- **Integration role**: Included in `Resources.Values()`, populated by `ToResources()` from OCI hugepage limits.
- **Risks**: No validation of `HugePageSize` format before filename construction.
- **Study notes**: Write path is simple; read-side/stat parsing is in `utils.go` (`readHugeTlbStats`).

## `io.go`
- **Purpose**: Models cgroup v2 IO throttling/BFQ settings and serializes write entries.
- **Important symbols/config**:
  - `IOType`: `rbps`, `wbps`, `riops`, `wiops`.
  - `Entry.String()` -> `<major>:<minor> <type>=<rate>` for `io.max`.
  - `IO.Values()` writes `io.bfq.weight` and repeated `io.max`.
- **Dependencies**: `fmt`; shared `Value`.
- **Integration role**: `ToResources()` maps OCI BlockIO into this model; `Manager.Update/NewManager` apply values.
- **Risks**:
  - No in-struct validation for device numbers/rates.
  - Kernel support for `io.bfq.weight` may vary by scheduler/config.
- **Study notes**: This file handles write-side shaping; runtime IO usage stats are parsed in `utils.go`.

## `manager.go`
- **Purpose**: Core cgroup v2 manager: create/load/update/delete groups, process/thread assignment, controller toggling, stats, freezing, events, and systemd-backed lifecycle.
- **Important symbols/config**:
  - Constants for key files (`cgroup.subtree_control`, `cgroup.kill`, etc.), default mount/slice.
  - `Resources` aggregate + `EnabledControllers()` + `Values()`.
  - `Manager` methods: `NewManager`, `Load`, `Update`, `NewChild`, `AddProc/AddThread`, `Kill/fallbackKill`, `Delete`, `Stat/StatFiltered`, `Freeze/Thaw`, `EventChan`.
  - Systemd path: `NewSystemd`, `LoadSystemd`, `DeleteSystemd`, CPU quota period gating via `cpuQuotaPeriodUSecSupportedVersion`.
- **Dependencies**: heavy stdlib fs/process/time usage; package `stats`; `systemd dbus`; OCI specs; `unix`; package helpers in `utils.go`, `devicefilter.go`, `state.go`.
- **Integration role**: Main public API consumed by higher layers (container runtime integration) to enforce limits and observe metrics.
- **Risks**:
  - `ToggleControllers()` ignores intermediate EPERM except last error; may hide partial failures.
  - `fallbackKill()` race-prone with process lifecycle; best effort semantics.
  - `EventChan()` goroutine exits on read/stat errors; consumers must monitor `errCh`.
  - Systemd unit creation retry/reset behavior may still fail under stale unit states.
- **Study notes**: Most behavior hinges on composing `Value` writes + helper parsers; this is the orchestration center of the package.

## `memory.go`
- **Purpose**: Models cgroup v2 memory limit knobs and serializes them.
- **Important symbols/config**:
  - Fields: `Swap`, `Min`, `Max`, `Low`, `High`, `OOMGroup`.
  - `Values()` maps to `memory.swap.max`, `memory.min/max/low/high`, `memory.oom.group`.
- **Dependencies**: shared `Value`.
- **Integration role**: Populated via `ToResources()`; written by manager.
- **Risks**:
  - Uses signed integers; caller must ensure kernel-acceptable ranges.
  - `OOMGroup` bool to int conversion is implicit (0/1), no validation layer.
- **Study notes**: Straight write-model; memory stats/events observation lives in `manager.go` + `utils.go`.

## `paths.go`
- **Purpose**: Resolves and validates cgroup paths for current/target processes.
- **Important symbols/config**:
  - `NestedGroupPath(suffix)` from `/proc/self/cgroup`.
  - `PidGroupPath(pid)` from `/proc/<pid>/cgroup`.
  - `VerifyGroupPath(g)` enforces absolute, clean, non-`/sys/fs/cgroup`-prefixed relative-to-mount path.
- **Dependencies**: `filepath`, `strings`, `fmt`; `parseCgroupFile` helper from `utils.go`.
- **Integration role**: Guardrails for `Load/NewManager` path safety and restoration flows.
- **Risks**:
  - Validation is syntactic only; existence/accessibility checked elsewhere.
  - Rejects full fs paths by design, which can surprise callers.
- **Study notes**: Distinguishes API-level “group path” from absolute mountpoint path.

## `pids.go`
- **Purpose**: Models `pids.max` writing semantics.
- **Important symbols/config**:
  - `Pids{Max int64}`.
  - `Values()`: `Max > 0` numeric, `Max < 0` => `"max"`, `Max == 0` => unset/no write.
- **Dependencies**: `strconv`; shared `Value`.
- **Integration role**: Used in resource application and systemd `TasksMax` mapping.
- **Risks**: `0` silently means “don’t modify”, not “set zero”; caller must know this contract.
- **Study notes**: Encodes cgroup convention where negative often means unlimited.

## `rdma.go`
- **Purpose**: Models RDMA limits and serializes `rdma.max` entries.
- **Important symbols/config**:
  - `RDMAEntry{Device, HcaHandles, HcaObjects}`.
  - `String()` format: `<dev> hca_handle=<n> hca_object=<n>`.
  - `RDMA.Values()` emits one `rdma.max` write per entry.
- **Dependencies**: `fmt`; shared `Value`.
- **Integration role**: Populated by `ToResources()` from OCI `Rdma`; stats parsed in `utils.go`.
- **Risks**: No validation for empty device names here (filtered earlier in `ToResources()`).
- **Study notes**: Simple write model mirroring kernel file format.

## `state.go`
- **Purpose**: Represents cgroup freeze state and translates it to/from `cgroup.freeze`.
- **Important symbols/config**:
  - `State` enum-like strings: `Thawed`, `Frozen`, `Deleted`, `Unknown`.
  - `State.Values()` writes `"1"`/`"0"` for freeze control.
  - `fetchState(path)` reads current state.
- **Dependencies**: `os`, `filepath`, `strings`; shared `Value`.
- **Integration role**: Used by `Manager.freeze()/Freeze()/Thaw()` loop.
- **Risks**:
  - `Deleted` constant exists but is not derived by `fetchState`.
  - Unknown values return `Unknown` without extra diagnostics.
- **Study notes**: Freeze/thaw reliability depends on manager retry loop around this file’s primitives.

## `utils.go`
- **Purpose**: Shared parsing/conversion/stat helpers plus systemd utility checks and hugetlb/PSI readers.
- **Important symbols/config**:
  - Core constants: `cgroup.procs`, `cgroup.threads`, default perms.
  - Parsing: `parseCgroupTasksFile`, `parseKV`, `parseUint`, `parseCgroupFile`, `parseCgroupFromReader`.
  - Conversion: `ConvertCPUSharesToCgroupV2Value`, `ToResources(OCI -> Resources)`.
  - Stats helpers: `getStatFileContentUint64`, `readIoStats`, `rdmaStats`, `readHugeTlbStats`, `getStatPSIFromFile`, `parsePSIData`.
  - Systemd helpers: `isUnitExists`, `systemdUnitFromPath`.
  - Process helper: `getSubreaper`.
- **Dependencies**: wide stdlib set, OCI specs, `dbus`, `unix`, package `stats`, logging.
- **Integration role**: Foundation layer used extensively by `manager.go` and resource-specific files.
- **Risks**:
  - `parseUint` coerces negative values to `0`; may hide malformed/overflowed kernel/user inputs.
  - Many stat readers are fail-soft (return zero/empty), trading observability for resilience.
  - `ToResources()` contains policy choices (e.g., swap conversion, BFQ weight scaling) that may differ from caller expectations.
- **Study notes**: Highest leverage file for understanding package behavior; it encodes most format semantics and v1→v2 translation logic.

