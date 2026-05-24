# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fs2/defaultpath.go

Source group: `group-035415-3f5c966fab7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fs2/cpu.go`
- **Purpose:** Applies CPU-related cgroup v2 limits (`cpu.idle`, `cpu.weight`, `cpu.max`, `cpu.max.burst`) and parses `cpu.stat` into `cgroups.Stats`.
- **Important symbols/config:** `isCPUSet`, `setCPU`, `statCpu`; default CPU period fallback is `100000` when quota/period is being set and period is zero.
- **Dependencies:** `cgroups.WriteFile/OpenFile`, `fscommon.ParseKeyValue`, `golang.org/x/sys/unix` for `EINVAL` handling.
- **Integration role:** Called from `Manager.Set` and `Manager.GetStats` in `fs2.go`; contributes to v1-compatible CPU/throttling/burst fields.
- **Risks:** Write ordering around `cpu.max.burst` is kernel-sensitive; code retries burst after quota update only for `EINVAL`+quota case. Unknown `cpu.stat` keys are ignored, which is forward-compatible but may hide missing mappings.
- **Study notes:** Time fields in `cpu.stat` are `usec` and are converted to nanoseconds (`*1000`) for stats struct compatibility.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fs2/cpuset.go`
- **Purpose:** Writes cpuset constraints (`cpuset.cpus`, `cpuset.mems`) when configured.
- **Important symbols/config:** `isCpusetSet`, `setCpuset`; only non-empty strings are written.
- **Dependencies:** `cgroups.WriteFile`.
- **Integration role:** Invoked by `Manager.Set` after devices and before hugetlb.
- **Risks:** No validation of CPU/memory node syntax here; kernel rejects invalid values.
- **Study notes:** Minimal wrapper; assumes parent cgroup/controller enabling already handled elsewhere (`CreateCgroupPath`).

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fs2/create.go`
- **Purpose:** Builds cgroup v2 path and enables subtree controllers; contains controller-availability and threading/domain-mode checks.
- **Important symbols/config:** `supportedControllers`, `needAnyControllers`, `containsDomainController`, `CreateCgroupPath`; uses `cgroup.type` and `cgroup.subtree_control`.
- **Dependencies:** `cgroups.ReadFile/WriteFile`, `os.Mkdir`, `filepath`, `strings`.
- **Integration role:** `Manager.Apply` calls `CreateCgroupPath` before writing PID; rootless error behavior depends on `needAnyControllers`.
- **Risks:** Partial controller enablement is tolerated (best-effort per-controller writes). Domain-invalid/threaded mode handling can fail when domain controllers are requested in unsuitable hierarchy state.
- **Study notes:** Deferred cleanup removes newly created directories on error, reducing leaked cgroup nodes.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fs2/defaultpath.go`
- **Purpose:** Resolves default cgroup path for manager creation and parses `/proc/*/cgroup` for unified hierarchy entry.
- **Important symbols/config:** `UnifiedMountpoint`, `defaultDirPath`, `parseCgroupFile`, `parseCgroupFromReader`.
- **Dependencies:** `opencontainers/cgroups/internal/path.Inner`, `os`, `bufio`, `strings.CutPrefix`.
- **Integration role:** `NewManager` uses `defaultDirPath` when caller does not provide `dirPath`.
- **Risks:** Assumes unified line format `0::...`; malformed `/proc/self/cgroup` leads to “cgroup path not found”. Uses process-wide cgroup assumption (“all threads same cgroup”).
- **Study notes:** For relative inner paths, it uses parent of current cgroup to avoid creating under a populated user scope that cannot enable controllers.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fs2/freezer.go`
- **Purpose:** Implements freeze/thaw/get state logic via `cgroup.freeze` and polling `cgroup.events`.
- **Important symbols/config:** `setFreezer`, `getFreezer`, `readFreezer`, `waitFrozen`, `ignoreNotExistOrNoDeviceError`; polling uses `10ms * 1000` timeout window.
- **Dependencies:** `cgroups.OpenFile`, `unix` error constants, `bufio.Scanner`, `time.Sleep`.
- **Integration role:** `Manager.Freeze`, `Manager.Set` (for resource freezer), and `Manager.GetFreezerState`.
- **Risks:** Polling implementation is simple and may delay or timeout under load. Graceful ignore paths for `ENOENT/ENODEV` can mask races where cgroup disappears.
- **Study notes:** Freezer support is treated as optional for thaw/undefined requests, but freezing explicitly errors when unsupported.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fs2/fs2.go`
- **Purpose:** Core cgroup v2 manager implementation: lifecycle (`Apply`, `Destroy`), membership (`AddPid`), resource updates (`Set`), and stats collection (`GetStats`).
- **Important symbols/config:** `Manager` (`config`, `dirPath`, `controllers`), `NewManager`, `Set`, `GetStats`, `setUnified`, `CheckMemoryUsage`, rootless-specific error handling.
- **Dependencies:** local setters/stats funcs (`setMemory`, `statIo`, etc.), `cgroups` package helpers, `fscommon` for rdma/oom utilities.
- **Integration role:** Central orchestration point for all per-controller files in this package; presents the external manager API to Podman/runc stack via vendored library.
- **Risks:** Rootless mode intentionally suppresses some errors (devices/stat paths), which can hide partial enforcement. `setUnified` depends on controller cache read and gives different errors for unavailable controllers vs permission issues.
- **Study notes:** `GetStats` aggregates errors and only returns combined error in non-rootless mode; stats object may still contain partial data.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fs2/hugetlb.go`
- **Purpose:** Applies hugetlb limits and collects hugetlb usage/fail counts.
- **Important symbols/config:** `isHugeTlbSet`, `setHugeTlb`, `statHugeTlb`; writes `hugetlb.<pagesize>.max` and optionally `.rsvd.max`.
- **Dependencies:** `cgroups.WriteFile`, `fscommon.GetCgroupParamUint/GetValueByKey`, `cgroups.HugePageSizes`.
- **Integration role:** Used by `Manager.Set` and `Manager.GetStats`.
- **Risks:** `skipRsvd` is global during loop; once one page size lacks `.rsvd`, later page sizes skip reserved writes even if supported.
- **Study notes:** Stats fallback toggles between `.rsvd.current` and `.current` for compatibility with kernels lacking reserved accounting files.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fs2/io.go`
- **Purpose:** Applies IO weight/throttle limits and parses `io.stat` into v1-style blkio stat tables.
- **Important symbols/config:** `isIoSet`, `setIo`, `bfqDeviceWeightSupported`, `readCgroup2MapFile`, `statIo`; BFQ file `io.bfq.weight` preferred when available.
- **Dependencies:** `cgroups` helpers, `strconv`, `strings`, `logrus` for unknown stat entry debug logging.
- **Integration role:** `Manager.Set` applies IO controls; `Manager.GetStats` maps cgroup v2 IO metrics into existing `BlkioStats` fields.
- **Risks:** Per-device BFQ support detection is heuristic (parse-as-int failure implies support). Unknown `io.stat` keys are dropped (logged only at debug).
- **Study notes:** Includes mapping layer for compatibility (`rbytes/wbytes/rios/wios` -> v1 recursive tables; `cost.*` into dedicated cost tables).

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fs2/memory.go`
- **Purpose:** Applies memory/swap/reservation limits and reads memory usage/statistics with v1-compat normalization.
- **Important symbols/config:** `numToStr`, `setMemory`, `statMemory`, `getMemoryDataV2`, `rootStatsFromMeminfo`; special `-1 -> "max"` conversion.
- **Dependencies:** `cgroups.ConvertMemorySwapToCgroupV2Value`, `fscommon` readers/parsers, `unix.ENOENT` handling.
- **Integration role:** `Manager.Set` calls `setMemory`; `Manager.GetStats` calls `statMemory`; `CheckMemoryUsage` from `fs2.go` guards unsafe updates.
- **Risks:** Swap behavior varies by kernel config/boot flags; missing swap files are partly ignored. Root cgroup special-case emulation may diverge from kernel-native counters.
- **Study notes:** Reports combined mem+swap in `SwapUsage` to preserve cgroup v1 expectations; `memory.peak`/`memory.swap.peak` support is kernel-version dependent.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fs2/misc.go`
- **Purpose:** Reads `misc.current` and `misc.events` into `stats.MiscStats`.
- **Important symbols/config:** `statMisc`; trims `.max` suffix from keys before map insertion.
- **Dependencies:** `cgroups.OpenFile`, `bufio.Scanner`, `fscommon.ParseKeyValue`.
- **Integration role:** Optional stats collector invoked from `Manager.GetStats` (kernel >=5.13 comment in caller).
- **Risks:** Parser errors are returned directly (no file/path wrapping), giving less context than other modules.
- **Study notes:** Updates usage/events in two passes keyed by resource name.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fs2/pids.go`
- **Purpose:** Applies pids limits and reads pids stats with fallback paths when controller file is absent.
- **Important symbols/config:** `setPids`, `statPids`, `statPidsFromCgroupProcs`; `limit==0` remapped to `"1"` for systemd compatibility.
- **Dependencies:** `cgroups.WriteFile/ReadFile`, `fscommon.GetCgroupParamUint`, `unix.ENOTSUP`.
- **Integration role:** `Manager.Set` and `Manager.GetStats`.
- **Risks:** Fallback counting via newline count in `cgroup.procs`/`cgroup.threads` is approximate snapshot and can race with process churn.
- **Study notes:** Converts `pids.max == max` (unlimited) to `0` to preserve historical API behavior.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/cgroups/fs2/psi.go`
- **Purpose:** Parses PSI (`cpu.pressure`, `memory.pressure`, `io.pressure`) into structured stats.
- **Important symbols/config:** `statPSI`, `parsePSIData`; handles keys `avg10`, `avg60`, `avg300`, `total`.
- **Dependencies:** `cgroups.OpenFile`, `bufio.Scanner`, `strconv`, `unix.ENOTSUP`.
- **Integration role:** `Manager.GetStats` uses it for CPU/Memory/IO PSI fields.
- **Risks:** Assumes tokenized format lines beginning with `some`/`full`; malformed lines can cause parse errors. Missing/disabled PSI silently returns `nil` stats, which callers must handle.
- **Study notes:** Explicit compatibility for kernels without PSI support or with PSI disabled via `cgroup.pressure`/kernel cmdline behavior.

