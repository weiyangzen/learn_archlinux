# Research: sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs2/defaultpath.go

Source group: `group-037116-d0f446412f4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs2/cpu.go`
- **Purpose:** Apply cgroup v2 CPU limits (`cpu.idle`, `cpu.weight`, `cpu.max`, `cpu.max.burst`) and collect CPU stats from `cpu.stat`.
- **Important symbols/config:** `isCPUSet`, `setCPU`, `statCpu`; default `cpu.max` period is `100000` when quota/period is requested without explicit period.
- **Dependencies:** `cgroups.WriteFile/OpenFile`, `fscommon.ParseKeyValue`, `unix.EINVAL`.
- **Integration role:** Called from `Manager.Set` and `Manager.GetStats` in `fs2.go`.
- **Risks:** `cpu.max.burst` ordering is kernel-sensitive (explicit EINVAL retry path exists); `CpuShares` is intentionally not handled here (caller must convert); unrecognized `cpu.stat` keys are ignored.
- **Study notes:** Usage and throttling values are parsed in microseconds and converted to nanoseconds (`*1000`) for stats compatibility.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs2/cpuset.go`
- **Purpose:** Set cpuset CPU/memory-node constraints for cgroup v2.
- **Important symbols/config:** `isCpusetSet`, `setCpuset`, files `cpuset.cpus` and `cpuset.mems`.
- **Dependencies:** `cgroups.WriteFile`.
- **Integration role:** Invoked by `Manager.Set`.
- **Risks:** No validation of cpuset syntax/availability here; kernel write errors surface directly.
- **Study notes:** Minimal wrapper; controller enablement is handled earlier in path creation.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs2/create.go`
- **Purpose:** Discover available controllers and create/prepare cgroup v2 directory hierarchy with subtree controller enabling.
- **Important symbols/config:** `supportedControllers`, `needAnyControllers`, `containsDomainController`, `CreateCgroupPath`; uses `cgroup.type` and `cgroup.subtree_control`.
- **Dependencies:** `cgroups.ReadFile/WriteFile`, `os.Mkdir`, `filepath`, `strings`.
- **Integration role:** `Manager.Apply` calls `CreateCgroupPath` before attaching PID.
- **Risks:** Mode transitions (`domain invalid`, `threaded`, `domain threaded`) can reject domain controllers; partial controller enabling is tolerated; path handling assumes unified mount layout.
- **Study notes:** Includes per-directory deferred cleanup on errors for newly created nodes.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs2/defaultpath.go`
- **Purpose:** Resolve default cgroup v2 path when explicit path is not provided.
- **Important symbols/config:** `UnifiedMountpoint`, `defaultDirPath`, `parseCgroupFile`, `parseCgroupFromReader`.
- **Dependencies:** `cgroups/internal/path.Inner`, `/proc/self/cgroup` parsing.
- **Integration role:** Used by `NewManager` in `fs2.go`.
- **Risks:** Assumes all runc threads share cgroup membership; relative-path mode depends on current process cgroup and then moves to parent scope.
- **Study notes:** Expects `0::...` format from cgroup v2 proc entry.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs2/freezer.go`
- **Purpose:** Implement freezer set/get logic for cgroup v2.
- **Important symbols/config:** `setFreezer`, `getFreezer`, `readFreezer`, `waitFrozen`, `ignoreNotExistOrNoDeviceError`; writes/reads `cgroup.freeze`, polls `cgroup.events`.
- **Dependencies:** `cgroups.OpenFile`, `unix` errors, `time.Sleep`.
- **Integration role:** Used by `Manager.Freeze`, `Manager.Set`, and `Manager.GetFreezerState`.
- **Risks:** Poll loop (`10ms * 1000`) can add up to ~10s wait; relies on expected `cgroup.events` format; freezer unsupported paths are conditionally ignored.
- **Study notes:** Explicitly validates post-write state, not just write success.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs2/fs2.go`
- **Purpose:** Main cgroup v2 manager implementation (lifecycle, apply, set resources, stats, freezer, unified knobs).
- **Important symbols/config:** `Manager` struct; methods `Apply`, `Set`, `GetStats`, `Destroy`, `OOMKillCount`, `CheckMemoryUsage`, `setUnified`.
- **Dependencies:** Local subsystem setters/statters, `cgroups` core APIs, `fscommon`.
- **Integration role:** Central orchestration point for all fs2 subsystem files.
- **Risks:** Resource updates are sequential without rollback; rootless mode intentionally suppresses some errors; unified key validation is filename-only plus controller availability check.
- **Study notes:** `GetStats` aggregates multi-subsystem errors and only hard-fails non-rootless callers.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs2/hugetlb.go`
- **Purpose:** Configure and read hugetlb limits/usage in cgroup v2.
- **Important symbols/config:** `isHugeTlbSet`, `setHugeTlb`, `statHugeTlb`; files `hugetlb.<size>.max`, optional `.rsvd.max`, usage from `.current` or `.rsvd.current`, fail count from `.events:max`.
- **Dependencies:** `cgroups.WriteFile`, `fscommon` value readers.
- **Integration role:** Called by `Manager.Set` and `Manager.GetStats`.
- **Risks:** `skipRsvd` disables reserved-limit writes after first `ENOENT`, assuming kernel-wide absence; partial kernel feature variance across page sizes.
- **Study notes:** Uses `cgroups.HugePageSizes()` as authoritative page-size list.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs2/io.go`
- **Purpose:** Apply IO weights/throttles and parse IO stats for cgroup v2.
- **Important symbols/config:** `isIoSet`, `setIo`, `bfqDeviceWeightSupported`, `readCgroup2MapFile`, `statIo`; files `io.weight`, `io.bfq.weight`, `io.max`, `io.stat`.
- **Dependencies:** `cgroups` helpers, `logrus` (debug logs), parsing via `bufio/strings/strconv`.
- **Integration role:** Used by `Manager.Set` and `Manager.GetStats`.
- **Risks:** Kernel capability branching (BFQ/per-device weight) is heuristic; unknown `io.stat` entries are skipped; malformed map lines may be ignored.
- **Study notes:** Maps cgroup v2 metrics into v1-style `BlkioStats` tables for compatibility.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs2/memory.go`
- **Purpose:** Set memory/swap limits and gather memory stats with v1-compatible shaping.
- **Important symbols/config:** `numToStr`, `setMemory`, `statMemory`, `getMemoryDataV2`, `rootStatsFromMeminfo`; files `memory.max`, `memory.low`, `memory.swap.max`, `memory.stat`, `memory.current/max/peak`.
- **Dependencies:** `cgroups.ConvertMemorySwapToCgroupV2Value`, `CheckMemoryUsage`, `fscommon` getters, `/proc/meminfo`.
- **Integration role:** Called by `Manager.Set`, `Manager.GetStats`, and memory pre-check flow in `fs2.go`.
- **Risks:** Best-effort pre-check can race with live usage changes; swap support varies by kernel config/boot params; root cgroup has special emulation path.
- **Study notes:** Exposes mem+swap combined `SwapUsage` for backward compatibility with cgroup v1 expectations.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs2/misc.go`
- **Purpose:** Read misc controller current usage and event counters.
- **Important symbols/config:** `statMisc`; reads `misc.current` and `misc.events`, normalizes keys by trimming `.max`.
- **Dependencies:** `cgroups.OpenFile`, `fscommon.ParseKeyValue`.
- **Integration role:** Optional stats component in `Manager.GetStats`.
- **Risks:** Any read/parse error aborts this stats path; no `parseError` wrapping here unlike several other files.
- **Study notes:** Merges per-key usage/events into `stats.MiscStats` map entries.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs2/pids.go`
- **Purpose:** Set PID limits and read PID stats.
- **Important symbols/config:** `isPidsSet`, `setPids`, `statPids`, `statPidsFromCgroupProcs`; file `pids.max`, `pids.current`.
- **Dependencies:** `cgroups.WriteFile/ReadFile`, `fscommon.GetCgroupParamUint`, `unix.ENOTSUP`.
- **Integration role:** Used by `Manager.Set` and `Manager.GetStats`.
- **Risks:** `PidsLimit==0` remapped to `"1"` (systemd compatibility behavior, non-obvious semantics); fallback counting via newline in proc/thread lists is approximate representation of current tasks.
- **Study notes:** Converts kernel “max” to internal `0` for historical no-limit representation.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/fs2/psi.go`
- **Purpose:** Parse pressure stall information (PSI) stats for CPU/memory/IO.
- **Important symbols/config:** `statPSI`, `parsePSIData`; expected fields `some/full` with `avg10/avg60/avg300/total`.
- **Dependencies:** `cgroups.OpenFile`, `bufio.Scanner`, `unix.ENOTSUP` handling.
- **Integration role:** Called in `Manager.GetStats` for `cpu.pressure`, `memory.pressure`, `io.pressure`.
- **Risks:** PSI availability is kernel/config/runtime dependent (returns nil stats when absent/unsupported); parser is format-dependent and returns parse errors on invalid key-value tokens.
- **Study notes:** Designed to degrade gracefully when PSI is disabled or unavailable, rather than failing all stats.

