# Research: sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/perf_event.go

Source group: `group-037115-68bfae5c4c66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/blkio.go`
- **Purpose:** Implements cgroup v1 `blkio` controller apply/set/stat collection, including weight, per-device weight, and throttle limits.
- **Important symbols/config:** `BlkioGroup`, `detectWeightFilenames` (`blkio.weight*` vs `blkio.bfq.weight*`), `getBlkioStat`, ordered stat fallback groups (`bfqDebugStats` → `bfqStats` → `cfqStats` → throttle/base).
- **Dependencies:** `cgroups` file IO helpers; shared parse helpers (`malformedLine`, `parseError`).
- **Integration role:** `Manager.Set` uses this for I/O limits; `Manager.GetStats` uses scheduler-specific fallback logic to populate `stats.BlkioStats`.
- **Risks:** Parser assumes strict numeric/token formats; mixed scheduler files can lead to partial/empty stats; cached weight filename selection is path-sensitive and process-global per `BlkioGroup` instance.
- **Study notes:** Verify behavior on kernels exposing only throttle files and on BFQ vs CFQ environments.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/cpu.go`
- **Purpose:** Manages cgroup v1 `cpu` controls (shares, CFS quota/period/burst, RT scheduling, idle flag) and reads throttling stats.
- **Important symbols/config:** `SetRtSched`, `Set` retry/order handling for `EINVAL`; `cpu.cfs_burst_us` gracefully ignored on `ENOENT`; shares readback validation.
- **Dependencies:** `cgroups` write/open helpers, `fscommon.GetCgroupParamUint`/`ParseKeyValue`, `unix` errno checks.
- **Integration role:** Applied during container cgroup join and resource updates; populates `stats.CpuStats.ThrottlingData`.
- **Risks:** Ordering-sensitive writes can still fail under parent constraints; strict shares min/max check may surprise callers; RT knobs require kernel support/permissions.
- **Study notes:** Compare with cgroup v2 CPU semantics to avoid portability assumptions.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/cpuacct.go`
- **Purpose:** Collects CPU accounting stats from `cpuacct` subsystem (total, per-CPU, user/system breakdown).
- **Important symbols/config:** `clockTicks=100`, `nsInSec`, `getCpuUsageBreakdown` (ticks→ns conversion), `getPercpuUsageInModes` header check (`cpu user system`).
- **Dependencies:** `cgroups` file IO; `fscommon.GetCgroupParamUint`; shared parse errors.
- **Integration role:** Fills `stats.CpuStats.CpuUsage` fields in `Manager.GetStats`.
- **Risks:** Hardcoded tick rate assumes Linux constant behavior; parser expects specific token order; `usage_all` parsing via `SplitN(" ", 4)` is whitespace-fragile.
- **Study notes:** Confirm accounting units and parser tolerance on distro/custom kernel variants.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/cpuset.go`
- **Purpose:** Handles cpuset cgroup creation/setup, cpus/mems assignment, inheritance from parents, and cpuset stats.
- **Important symbols/config:** Global `cpusetPrefix`/`cpusetFastPath` with `cpusetLock`; `ApplyDir`; recursive `cpusetEnsureParent`; `cpusetCopyIfNeeded`; `getCpusetStat` range expansion.
- **Dependencies:** `cgroups` read/write helpers, `fscommon` getters, `unix.Access/Statfs`.
- **Integration role:** Special-case apply flow before writing pid to `cgroup.procs`; enables cpuset correctness with `cpu_exclusive`.
- **Risks:** Global prefix detection can be brittle in mixed test environments; large ranges can inflate memory on stat parse; recursion and mount-type detection are subtle.
- **Study notes:** Validate behavior for noprefix Android-style mounts and rootless/non-mounted cpuset cases.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/devices.go`
- **Purpose:** Enforces device access policy via v1 devices controller.
- **Important symbols/config:** `SkipDevices`, hard failure on missing devices path (`errSubsystemDoesNotExist`), `DevicesSetV1` function pointer gate.
- **Dependencies:** `cgroups.DevicesSetV1`, `cgroups.ErrDevicesUnsupported`.
- **Integration role:** Security-critical during apply/set; manager has rootless-specific ignore behavior for devices errors.
- **Risks:** Missing devices subsystem blocks container for security; runtime behavior depends on external `DevicesSetV1` injection.
- **Study notes:** Trace where `DevicesSetV1` is wired to ensure policy backend is present.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/error.go`
- **Purpose:** Centralizes parser error typing and malformed-line construction.
- **Important symbols/config:** `type parseError = fscommon.ParseError`, `malformedLine`.
- **Dependencies:** `fscommon.ParseError`.
- **Integration role:** Shared by all subsystem parsers for consistent diagnostics.
- **Risks:** Error text includes raw line content; caller-facing logs may contain unexpected kernel/custom data.
- **Study notes:** Useful anchor for grepping parse failures across subsystem readers.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/freezer.go`
- **Purpose:** Implements freezer state transitions and robust state reads for cgroup v1 freezer controller.
- **Important symbols/config:** Retry loop (`for i := range 1000`) with periodic thaw/sleeps; rollback-on-failure defer; `GetState` handling of `freezer.self_freezing`.
- **Dependencies:** `cgroups` IO, `logrus` debug logging, `unix` ENODEV checks.
- **Integration role:** Used by `Manager.Freeze` and `Manager.GetFreezerState`.
- **Risks:** Freeze reliability is probabilistic under task churn; transient `FREEZING` can prolong operations; old-kernel compatibility branches may mask nuanced states.
- **Study notes:** Important for pause/unpause correctness under concurrent exec/fork workloads.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/fs.go`
- **Purpose:** Core cgroup v1 manager orchestration: subsystem registry, apply/set/stats lifecycle, pid operations, freeze, existence, OOM kill count.
- **Important symbols/config:** `subsystems` ordered list; `Manager` (`mu`, `cgroups`, `paths`); rootless error policy (`isIgnorableError`); hybrid mode init adds empty-name `NameGroup`.
- **Dependencies:** All subsystem types in package; `cgroups` APIs; `fscommon.GetValueByKey`.
- **Integration role:** Main entry point used by runtime to manipulate per-container v1 cgroups.
- **Risks:** Subsystem order affects behavior; rootless path deletion on apply failure can hide later expectations; `GetPids` uses devices path as representative cgroup path.
- **Study notes:** Review interplay of `Apply` then `Set` error semantics for user-facing failures.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/hugetlb.go`
- **Purpose:** Applies and reads hugetlb limits/stats per huge page size.
- **Important symbols/config:** Writes `.limit_in_bytes` and optional `.rsvd.limit_in_bytes`; `skipRsvd` optimization; stat read fallback from `.rsvd` to non-reserved.
- **Dependencies:** `cgroups.HugePageSizes`, `cgroups` file helpers, `fscommon` param readers.
- **Integration role:** Enforces hugepage memory controls and exposes usage/fail counts into `stats.HugetlbStats`.
- **Risks:** Shared `rsvd` variable mutation in `GetStats` can influence subsequent page-size iterations; optional files differ by kernel.
- **Study notes:** Validate per-pagesize behavior on kernels lacking `rsvd` files.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/memory.go`
- **Purpose:** Manages memory/swap limits and gathers comprehensive memory stats including NUMA page distribution.
- **Important symbols/config:** `setMemoryAndSwap` sequencing logic; EBUSY-specific diagnostic in `setMemory`; swappiness validation (0–100 or -1 sentinel); `getMemoryData`; `getPageUsageByNUMA`.
- **Dependencies:** `cgroups` IO, `fscommon` parsers/getters, `unix` errno, parse helpers.
- **Integration role:** Critical resource control path for container memory policy and observability.
- **Risks:** Limit update ordering is delicate; optional controllers (memsw/kmem) can vary by kernel; NUMA parser is strict after first token and may reject nonstandard formatting mid-line.
- **Study notes:** High-value file for debugging memory-limit update failures and stat mismatches.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/name.go`
- **Purpose:** Supports named cgroup hierarchies (`name=...`) primarily for optional join behavior.
- **Important symbols/config:** `NameGroup{GroupName, Join}`; `Apply` ignores errors when `Join` is true.
- **Dependencies:** shared `apply`.
- **Integration role:** Included in subsystem list for `name=systemd`, `misc`, and hybrid v2 join marker.
- **Risks:** Silent ignore on join failure may obscure missing/nonfunctional named hierarchies.
- **Study notes:** Track where named groups are expected by higher-level runtime/systemd integration.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/net_cls.go`
- **Purpose:** Applies network class ID (`net_cls.classid`) for packet classification.
- **Important symbols/config:** `NetClsClassid` write if non-zero.
- **Dependencies:** `cgroups.WriteFile`.
- **Integration role:** Optional network QoS/iptables/tc tagging path during resource set.
- **Risks:** No stats/readback verification; kernel support and downstream tc rules are external prerequisites.
- **Study notes:** Confirm classid consumers (tc/iptables) elsewhere to assess operational impact.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/net_prio.go`
- **Purpose:** Applies interface priority mappings via `net_prio.ifpriomap`.
- **Important symbols/config:** Iterates `r.NetPrioIfpriomap` and writes `CgroupString()` per entry.
- **Dependencies:** `cgroups.WriteFile`.
- **Integration role:** Optional network priority tuning hook in `Set`.
- **Risks:** Repeated writes depend on kernel behavior for append/replace semantics; no stats/readback path.
- **Study notes:** Verify expected cumulative behavior of multiple `ifpriomap` writes on target kernels.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/paths.go`
- **Purpose:** Resolves cgroup v1 root and per-subsystem absolute paths; provides generic `apply`.
- **Important symbols/config:** Cached global `cgroupRoot`; `tryDefaultCgroupRoot` validation chain; `rootPath` mountinfo fallback; `subsysPath` absolute vs relative cgroup logic.
- **Dependencies:** `cgroups` mount/path discovery (`GetCgroupMounts`, `FindCgroupMountpoint`, `GetOwnCgroupPath`), internal `path.Inner`, `unix` stat APIs.
- **Integration role:** Used by `NewManager` to initialize subsystem directory map.
- **Risks:** Global root cache assumes stable mount topology; mixed mount setups/subsystem co-mounts can complicate path resolution.
- **Study notes:** Key file for debugging “subsystem not found” and wrong-cgroup-path issues.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/perf_event.go`
- **Purpose:** Minimal `perf_event` subsystem integration (join only, no tunables/stats).
- **Important symbols/config:** No-op `Set` and `GetStats`.
- **Dependencies:** shared `apply`.
- **Integration role:** Ensures process can join perf_event cgroup when present.
- **Risks:** Absence of validation/stat collection may hide perf_event-specific issues.
- **Study notes:** Likely intentionally thin; check upstream if additional knobs were added later.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/pids.go`
- **Purpose:** Enforces process-count limits and reads pids usage stats.
- **Important symbols/config:** `PidsLimit` mapping (`>0` numeric, `0` remapped to `"1"`, otherwise `"max"`); max-uint64 to `0` normalization for “no limit”.
- **Dependencies:** `cgroups.WriteFile`, `fscommon.GetCgroupParamUint`.
- **Integration role:** Protects against fork bombs; exports `stats.PidsStats`.
- **Risks:** `0 -> 1` compatibility remap may surprise callers expecting literal zero behavior.
- **Study notes:** Important subtle compatibility behavior with systemd TasksMax semantics.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs/rdma.go`
- **Purpose:** Delegates RDMA limit/stat handling to shared fscommon helpers.
- **Important symbols/config:** `Set` → `fscommon.RdmaSet`, `GetStats` → `fscommon.RdmaGetStats`.
- **Dependencies:** `fscommon` RDMA helper implementations.
- **Integration role:** Optional subsystem in manager’s apply/set/stats pipeline.
- **Risks:** Behavior is opaque from this file; correctness depends entirely on helper package and kernel RDMA controller support.
- **Study notes:** Follow into `fscommon` RDMA code for actual format parsing and error behavior.

