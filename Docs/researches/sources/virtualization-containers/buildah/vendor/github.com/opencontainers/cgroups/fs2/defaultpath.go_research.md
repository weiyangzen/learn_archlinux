# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fs2/defaultpath.go

Source group: `group-027785-98f26281b3c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fs2/cpu.go`
- **Purpose:** Apply cgroup v2 CPU limits (`cpu.idle`, `cpu.weight`, `cpu.max`, `cpu.max.burst`) and parse `cpu.stat` into `cgroups.Stats`.
- **Important symbols/config:** `isCPUSet`, `setCPU`, `statCpu`; default `cpu.max` period is `100000` when only quota is specified; `CpuShares` is intentionally not converted here.
- **Dependencies:** `cgroups.WriteFile/OpenFile`, `fscommon.ParseKeyValue`, `unix.EINVAL` handling.
- **Integration role:** Called by `Manager.Set` and `Manager.GetStats` in `fs2.go`; bridges OCI-style resource fields to kernel cgroup2 CPU files.
- **Risks:** Ordering sensitivity for burst/quota updates; relies on kernel semantics where temporary `EINVAL` for burst is retried after quota write.
- **Study notes:** Unit conversion is microseconds (`*_usec`) to nanoseconds (`*1000`) for usage and throttling fields.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fs2/cpuset.go`
- **Purpose:** Apply cpuset CPU/memory node masks in cgroup v2.
- **Important symbols/config:** `isCpusetSet`, `setCpuset`; writes `cpuset.cpus` and `cpuset.mems` only when non-empty.
- **Dependencies:** `cgroups.WriteFile`.
- **Integration role:** Invoked from `Manager.Set`.
- **Risks:** No local validation of cpuset syntax/availability; failures are deferred to kernel write errors.
- **Study notes:** Minimal adapter layer; all policy about valid masks is outside this file.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fs2/create.go`
- **Purpose:** Create cgroup v2 directory path and enable available controllers along the hierarchy.
- **Important symbols/config:** `supportedControllers`, `needAnyControllers`, `containsDomainController`, `CreateCgroupPath`; uses `cgroup.type` and `cgroup.subtree_control`.
- **Dependencies:** `cgroups.ReadFile/WriteFile`, `os.Mkdir`, `filepath`.
- **Integration role:** `Manager.Apply` calls `CreateCgroupPath` before writing PID.
- **Risks:** Threaded/domain mode transitions are constrained; domain controllers are rejected in `domain invalid`, `threaded`, or `domain threaded` states; partial controller enablement may occur in rootless/containerized environments.
- **Study notes:** Enables controllers with bulk write then one-by-one fallback; has deferred cleanup for newly created directories on error.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fs2/defaultpath.go`
- **Purpose:** Compute default cgroup v2 directory path when explicit path is absent.
- **Important symbols/config:** `UnifiedMountpoint`, `defaultDirPath`, `parseCgroupFile`, `parseCgroupFromReader`.
- **Dependencies:** `/proc/self/cgroup`, `cgroups/internal/path.Inner`, `filepath`.
- **Integration role:** Used by `NewManager` to resolve `dirPath`.
- **Risks:** Assumes unified hierarchy entry format `0::...`; if format missing, returns “cgroup path not found”.
- **Study notes:** For relative inner paths, it uses the parent of current cgroup to avoid controller-enable failures in already-populated scopes.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fs2/freezer.go`
- **Purpose:** Set/read freezer state via `cgroup.freeze` and wait until frozen state is observable.
- **Important symbols/config:** `setFreezer`, `getFreezer`, `readFreezer`, `waitFrozen`, `ignoreNotExistOrNoDeviceError`; polls `cgroup.events` up to 1000 iterations with 10ms sleep.
- **Dependencies:** `cgroups.OpenFile`, `unix` errors, `time`, `bufio`.
- **Integration role:** Called by `Manager.Freeze`, `Manager.Set` (for resource freezer field), and `Manager.GetFreezerState`.
- **Risks:** Poll-based waiting can timeout; freezer unsupported behavior differs by requested state (non-frozen requests can be ignored).
- **Study notes:** Handles race-y deletion/kernel capability gaps by mapping `ENOENT/ENODEV` to undefined/no-op semantics.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fs2/fs2.go`
- **Purpose:** Main cgroup v2 manager implementation (apply pids, set limits, collect stats, freeze, destroy, unified writes, OOM count).
- **Important symbols/config:** `Manager` struct, `NewManager`, `Apply`, `Set`, `GetStats`, `setUnified`, `CheckMemoryUsage`, rootless-specific error behavior.
- **Dependencies:** `cgroups` package operations, `fscommon` helpers, subsystem helpers in sibling files.
- **Integration role:** Central orchestrator that composes all fs2 subsystem setters/stats readers.
- **Risks:** Rootless mode intentionally suppresses some errors, which can mask partial enforcement; `setUnified` permits arbitrary file targets (slash-protected but still broad); path safety in `AddPid` relies on prefix check after `filepath.Join`.
- **Study notes:** Stats collection is best-effort per subsystem, but strict error aggregation for non-rootless.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fs2/hugetlb.go`
- **Purpose:** Apply and read HugeTLB limits/stats for each page size.
- **Important symbols/config:** `isHugeTlbSet`, `setHugeTlb`, `statHugeTlb`; writes `hugetlb.<size>.max` and optional `.rsvd.max`.
- **Dependencies:** `cgroups.WriteFile`, `fscommon.GetCgroupParamUint/GetValueByKey`, `cgroups.HugePageSizes`.
- **Integration role:** Hooked from `Manager.Set` and `Manager.GetStats`.
- **Risks:** `skipRsvd` is global once missing file is detected, so later sizes skip reserved-limit writes too (intentional compatibility shortcut).
- **Study notes:** Reader falls back from `.rsvd.current` to `.current` when reserved accounting files are absent.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fs2/io.go`
- **Purpose:** Apply IO weights/throttles and parse `io.stat` into v1-compatible blkio stat tables.
- **Important symbols/config:** `isIoSet`, `bfqDeviceWeightSupported`, `setIo`, `readCgroup2MapFile`, `statIo`; BFQ path via `io.bfq.weight`, fallback weight conversion to `io.weight`.
- **Dependencies:** `cgroups` helpers, `logrus`, `strconv/strings/bufio`.
- **Integration role:** Invoked by `Manager.Set`/`Manager.GetStats`.
- **Risks:** Kernel/IOScheduler dependent behavior for BFQ and per-device weights; unknown `io.stat` keys are silently debug-logged and ignored.
- **Study notes:** Translates cgroup2 keys (`rbytes`, `wios`, etc.) into cgroup1-style `BlkioStats` tables for API compatibility.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fs2/memory.go`
- **Purpose:** Apply memory/swap/reservation limits and collect memory stats with v1-compat reporting semantics.
- **Important symbols/config:** `numToStr`, `setMemory`, `statMemory`, `getMemoryDataV2`, `rootStatsFromMeminfo`; `-1 => "max"`, reservation writes to `memory.low`.
- **Dependencies:** `cgroups.ConvertMemorySwapToCgroupV2Value`, `fscommon` readers, `unix.ENOENT`, `/proc/meminfo`.
- **Integration role:** Called from `Manager.Set`, `Manager.GetStats`, and pre-check path via `CheckMemoryUsage` in `fs2.go`.
- **Risks:** Swap behavior varies by kernel config/boot params (`CONFIG_MEMCG_SWAP`, `swapaccount`); root cgroup lacks normal files and uses emulation path.
- **Study notes:** Reports combined mem+swap in `SwapUsage` for v1 compatibility even though v2 tracks swap separately.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fs2/misc.go`
- **Purpose:** Parse cgroup v2 `misc.current` and `misc.events` into `stats.MiscStats`.
- **Important symbols/config:** `statMisc`; strips `.max` suffix from keys before mapping.
- **Dependencies:** `cgroups.OpenFile`, `fscommon.ParseKeyValue`.
- **Integration role:** Included in `Manager.GetStats` for kernel 5.13+ misc controller metrics.
- **Risks:** Any parse/open error aborts this subsystem stat collection.
- **Study notes:** Aggregates usage and events per key across two files into one struct map.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fs2/pids.go`
- **Purpose:** Apply pids limit and collect process-count stats.
- **Important symbols/config:** `isPidsSet`, `setPids`, `statPids`, `statPidsFromCgroupProcs`; maps limit `0` to `"1"` for systemd parity.
- **Dependencies:** `cgroups.WriteFile/ReadFile`, `fscommon.GetCgroupParamUint`, `unix.ENOTSUP`.
- **Integration role:** Used by `Manager.Set` and `Manager.GetStats`; fallback for missing `pids.current`.
- **Risks:** Fallback counting newline entries in `cgroup.procs`/`cgroup.threads` can differ from controller-native semantics.
- **Study notes:** Converts readback “no limit” (`MaxUint64`) to `0` to preserve historical API behavior.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/cgroups/fs2/psi.go`
- **Purpose:** Read Pressure Stall Information files and parse PSI data.
- **Important symbols/config:** `statPSI`, `parsePSIData`; parses `some/full` lines with `avg10/avg60/avg300/total`.
- **Dependencies:** `cgroups.OpenFile`, `bufio.Scanner`, `unix.ENOTSUP`.
- **Integration role:** `Manager.GetStats` calls it for `cpu.pressure`, `memory.pressure`, and `io.pressure`.
- **Risks:** PSI may be unavailable due to old kernel, config off, or runtime toggle (`cgroup.pressure`); parser assumes well-formed tokenized lines.
- **Study notes:** Returns `nil` PSI stats instead of errors for common unsupported cases, preserving best-effort stats behavior.

