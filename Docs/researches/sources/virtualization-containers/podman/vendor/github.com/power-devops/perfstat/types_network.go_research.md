# Research: sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/types_network.go

Source group: `group-035452-218d25956934`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/LICENSE`
- **Purpose:** MIT license for vendored `power-devops/perfstat`.
- **Important symbols/config:** Standard MIT grant + warranty disclaimer.
- **Dependencies:** None.
- **Integration role:** Defines redistribution/compliance terms for Podman’s vendored copy.
- **Risks:** Low technical risk; compliance risk if notice text is removed in downstream packaging.
- **Study notes:** Keep license file intact when pruning/updating vendor content.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/c_helpers.c`
- **Purpose:** C-side glue for cgo: array element accessors, boot time query, filesystem mount/stat collection, paging-space union field access.
- **Important symbols/config:** `GETFUNC(...)` expansions, `boottime()`, `get_mounts()`, `getfsinfo()`, `get_all_fs()`, `fill_fsinfo()`, `get_ps_*`.
- **Dependencies:** AIX APIs (`libperfstat`, `mntctl`, `vmount`, `statfs`, `utmpx`), libc allocation/string APIs.
- **Integration role:** Supplies helpers that Go code calls where direct cgo access is awkward (C unions, pointer arithmetic, vmount iteration).
- **Risks:** `getfsinfo` computes `devname_size` before host-prefix rewrite (possible truncation); `get_mounts` calls `exit(-1)` on malloc failure (library-hostile); `strtok` mutates `options`; multiple allocations are never freed from Go path; no bounds checks in index accessors.
- **Study notes:** If hardening, first target memory lifecycle and `exit()` removal.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/c_helpers.h`
- **Purpose:** Header for C helper declarations/macros and shared `fsinfo` struct.
- **Important symbols/config:** `GETFUNC`/`GETFUNC_EXT`, `struct fsinfo`, declarations for boot/fs/paging helpers.
- **Dependencies:** AIX headers (`mntctl`, `vmount`, `statfs`, `libperfstat`, `utmpx`).
- **Integration role:** Central ABI bridge consumed by most `aix` Go files via cgo.
- **Risks:** Declares `fill_statfs` but implementation is `fill_fsinfo` (prototype mismatch/typo).
- **Study notes:** Header/implementation signature drift should be corrected before strict builds/tooling.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/config.go`
- **Purpose:** Runtime toggles for LVM perf counters.
- **Important symbols/config:** Build tag `aix`; `EnableLVMStat`, `DisableLVMStat`; `#cgo LDFLAGS: -lperfstat`.
- **Dependencies:** `libperfstat` `perfstat_config`.
- **Integration role:** Optional feature gate for `LogicalVolume`/`VolumeGroup` IO counters.
- **Risks:** No error return from `perfstat_config` is surfaced.
- **Study notes:** Add status/error propagation if callers need reliability guarantees.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/cpustat.go`
- **Purpose:** CPU inventory, aggregate CPU stats, and utilization computation wrappers.
- **Important symbols/config:** `CpuStat`, `CpuTotalStat`, `CpuUtilStat`, `CpuUtilTotalStat`, global `old_cpu_total_stat`.
- **Dependencies:** AIX `perfstat_cpu*` APIs, `runtime.NumCPU`, `time.Sleep`, C helper indexer.
- **Integration role:** Primary CPU metrics ingress for higher-level monitoring.
- **Risks:** `C.CString(...)` passed to `strcpy` without `C.free` (leak); global `old_cpu_total_stat` unsynchronized (race in concurrent calls); `runtime.NumCPU` may mismatch perfstat count.
- **Study notes:** Concurrency-safe snapshot handling is needed for reliable `CpuUtilTotalStat` in multithreaded usage.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/diskstat.go`
- **Purpose:** Disk, adapter, path, and FC adapter stat collection.
- **Important symbols/config:** `DiskTotalStat`, `DiskAdapterStat`, `DiskStat`, `DiskPathStat`, `FCAdapterStat`.
- **Dependencies:** AIX `perfstat_disk*`/`perfstat_fcstat`, helper indexers.
- **Integration role:** Storage observability surface for device and path-level performance.
- **Risks:** Repeated `C.CString` leaks; `FCAdapterStat` seeds with `FIRST_NETINTERFACE` (suspicious identifier choice); generic error text reduces diagnosability.
- **Study notes:** Verify FC “first ID” constant correctness against AIX API docs/version headers.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/doc.go`
- **Purpose:** Non-AIX stub implementation so package compiles cross-platform.
- **Important symbols/config:** Build tag `!aix`; all exported APIs return “not implemented”/zero values.
- **Dependencies:** Go stdlib only.
- **Integration role:** Keeps imports/builds valid on non-AIX while explicitly disabling runtime functionality.
- **Risks:** Runtime callers may hit stub unexpectedly if build tags/platform assumptions are wrong.
- **Study notes:** Consumers should guard usage by OS or tolerate “not implemented” errors.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/fsstat.go`
- **Purpose:** Go wrapper for filesystem stats from C helper path.
- **Important symbols/config:** `FileSystemStat()` using `C.get_all_fs` and `fsinfo2filesystem`.
- **Dependencies:** `c_helpers` fs APIs.
- **Integration role:** Exposes mounted filesystem utilization/capacity information.
- **Risks:** C-allocated `fsinfo`/embedded strings are not freed, so repeated calls leak.
- **Study notes:** Add explicit C-side free function and call it after conversion.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/helpers.go`
- **Purpose:** Field-by-field converters from C perfstat structs to Go structs.
- **Important symbols/config:** `perfstat*2*` conversion functions across CPU/disk/lpar/memory/net/process/fs types.
- **Dependencies:** `libperfstat` struct layouts, helper C accessors for union fields and MHz extraction.
- **Integration role:** Core translation layer preserving typed API surface.
- **Risks:** High maintenance burden when AIX struct versions change; bitflag decoding correctness is critical; numeric cast assumptions may hide overflow/sign issues.
- **Study notes:** This file is the schema contract center; diff it carefully on vendor upgrades.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/lparstat.go`
- **Purpose:** LPAR configuration and runtime partition info wrappers.
- **Important symbols/config:** `PartitionStat`, `LparInfo`.
- **Dependencies:** `perfstat_partition_config`, `lpar_get_info` (`sys/dr.h`), conversion helpers.
- **Integration role:** Virtualization-aware host/partition topology and entitlement metadata.
- **Risks:** Error messages do not include errno/context; assumes AIX format2 struct compatibility.
- **Study notes:** Pair `PartitionStat` and `LparInfo` for full static+dynamic partition view.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/lvmstat.go`
- **Purpose:** Logical volume and volume group enumeration/stats.
- **Important symbols/config:** `LogicalVolumeStat`, `VolumeGroupStat`.
- **Dependencies:** `perfstat_logicalvolume`, `perfstat_volumegroup`, helper indexers.
- **Integration role:** LVM-level storage metrics layer (enhanced by `EnableLVMStat`).
- **Risks:** `C.CString("")` leaks; requires runtime config toggling for some fields to be meaningful.
- **Study notes:** Validate expectations around `IOCnt/KBReads/KBWrites` with config state.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/memstat.go`
- **Purpose:** Memory totals, per-page-size stats, and paging-space stats.
- **Important symbols/config:** `MemoryTotalStat`, `MemoryPageStat`, `PagingSpaceStat`.
- **Dependencies:** `perfstat_memory_total`, `perfstat_memory_page`, `perfstat_pagingspace`.
- **Integration role:** Main memory health/capacity/caching exposure.
- **Risks:** `C.CString(C.FIRST_PAGINGSPACE)` leak; API returns error for zero rows rather than empty set semantics in some paths.
- **Study notes:** Paging-space type/union fields are surfaced via C helper union accessors.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/netstat.go`
- **Purpose:** Network interface/adapter/buffer stats wrappers.
- **Important symbols/config:** `NetIfaceTotalStat`, `NetBufferStat`, `NetIfaceStat`, `NetAdapterStat`.
- **Dependencies:** `perfstat_net*` family APIs, helper indexers.
- **Integration role:** Network traffic/error telemetry source.
- **Risks:** `C.CString` leaks; inconsistent zero-result handling (`[]...{}, error` vs error only); typo in error string (`netadater`).
- **Study notes:** Caller-side behavior should account for “empty with error” return shape.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/procstat.go`
- **Purpose:** Process and thread stat collection.
- **Important symbols/config:** `ProcessStat`, `ThreadStat`.
- **Dependencies:** `perfstat_process`, `perfstat_thread`, helper indexers.
- **Integration role:** Per-process/thread CPU/memory/IO visibility.
- **Risks:** `C.CString("")` leaks; scan cost scales with system process/thread counts.
- **Study notes:** Useful for snapshot-style introspection, not lightweight high-frequency polling without optimization.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/sysconf.go`
- **Purpose:** Exposes many `_SC_*` numeric constants and wraps `sysconf`.
- **Important symbols/config:** Large constant table, `Sysconf(name int32)`.
- **Dependencies:** libc `sysconf`.
- **Integration role:** Generic kernel/system tunable lookup support for AIX.
- **Risks:** Treats any `-1` as error without errno disambiguation; some `sysconf` names may validly return indeterminate `-1`.
- **Study notes:** Error handling is coarse; precision callers may need errno-aware wrapper.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/systemcfg.go`
- **Purpose:** AIX `getsystemcfg` constant catalog and convenience capability predicates.
- **Important symbols/config:** `SC_*`, `IMPL_*`, `PV_*`, `KERN_*` constants; helpers like `POWER9OrNewer`, `IsLPAR`, `SmtEnabled`, etc.
- **Dependencies:** `golang.org/x/sys/unix.Getsystemcfg`.
- **Integration role:** Feature/capability detection layer used by callers for behavior gating.
- **Risks:** `IMPL_POWER10` equals `IMPL_POWER9` (same bit), so POWER9/10 detection is ambiguous; `GetCPUImplementation` checks POWER9 before POWER10; many wrappers duplicate patterns and may diverge.
- **Study notes:** This file is correctness-sensitive for architecture gating and likely needs constant audit.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/types_cpu.go`
- **Purpose:** Go public data models for CPU stats/utilization.
- **Important symbols/config:** `CPU`, `CPUTotal`, `CPUUtil` fields mirroring perfstat structures.
- **Dependencies:** Consumed by converter/wrapper files.
- **Integration role:** Stable API contract for CPU metrics consumers.
- **Risks:** Very large structs increase compatibility/mapping upkeep burden.
- **Study notes:** Field docs clarify units (ticks, nanoseconds, percentages) and should guide downstream normalization.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/types_disk.go`
- **Purpose:** Public types/constants for disk and FC stats.
- **Important symbols/config:** `DiskTotal`, `DiskAdapter`, `Disk`, `DiskPath`, `FCAdapter`, adapter/type constants.
- **Dependencies:** Filled by converter functions in `helpers.go`.
- **Integration role:** Storage telemetry schema exposed to package users.
- **Risks:** Semantic confusion possible (some comments swap read/write wording in places); typed fields rely on upstream struct stability.
- **Study notes:** Queue-depth/service-time fields are rich enough for latency/backpressure diagnostics.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/types_fs.go`
- **Purpose:** Filesystem model + type/flag decoding helpers.
- **Important symbols/config:** `FileSystem`, `TypeString()`, `FlagsString()`, `FS_*`, `VFS_*` constants.
- **Dependencies:** `strings` package.
- **Integration role:** Human-readable filesystem classification and mount-option interpretation.
- **Risks:** `FlagsString` uses `switch` with boolean cases, returning only the first matched flag (not all set bits).
- **Study notes:** `FlagsString` likely intended as multi-flag accumulator and should use repeated `if` checks.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/types_lpar.go`
- **Purpose:** LPAR/partition configuration and runtime info models.
- **Important symbols/config:** `PartitionType`, `PartitionValue`, `PartitionConfig`, `PartitionInfo`, AME/LPAR flags constants.
- **Dependencies:** Converter functions in `helpers.go`.
- **Integration role:** Typed interface for virtualization topology, entitlement, and memory-sharing data.
- **Risks:** Many fields are platform-specific and easy to misinterpret without AIX domain context.
- **Study notes:** Distinguish config-like `PartitionConfig` from runtime counters in `PartitionInfo`.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/types_lvm.go`
- **Purpose:** LVM entity models.
- **Important symbols/config:** `LogicalVolume`, `VolumeGroup`.
- **Dependencies:** Filled from perfstat converters.
- **Integration role:** Schema for logical-storage inventory and optional perf counters.
- **Risks:** Counter fields may remain zero unless LVM stats enabled.
- **Study notes:** `VariedState` indicates VG availability status and is useful for filtering inactive groups.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/types_memory.go`
- **Purpose:** Memory and paging-space models/constants.
- **Important symbols/config:** `MemoryTotal`, `MemoryPage`, `PagingSpace`, paging type constants (`LV_PAGING`, `NFS_PAGING`).
- **Dependencies:** Converter mappings.
- **Integration role:** Memory pressure, paging activity, and compressed-pool observability schema.
- **Risks:** Mixed units (pages, KB, bytes) require careful downstream interpretation.
- **Study notes:** Comments are critical; callers should normalize units before aggregation.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/types_network.go`
- **Purpose:** Network iface/adapter/buffer models and interface type constants.
- **Important symbols/config:** `IFT_*` constants, `NetIfaceTotal`, `NetIface`, `NetBuffer`, `NetAdapter`, adapter class constants.
- **Dependencies:** Converter functions.
- **Integration role:** Network metrics schema for throughput/error/driver-level analysis.
- **Risks:** Extremely broad legacy `IFT_*` set may exceed real AIX usage; mapping must stay aligned with kernel definitions.
- **Study notes:** Adapter metrics provide lower-level diagnostics beyond interface counters.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/types_process.go`
- **Purpose:** Process/thread metrics models.
- **Important symbols/config:** `Process`, `Thread`.
- **Dependencies:** Populated via `perfstatprocess2process`/`perfstatthread2thread`.
- **Integration role:** API contract for per-entity CPU/memory/IO observability.
- **Risks:** `UCpuTime`/`SCpuTime` semantics vary by source API mode (percentage vs milliseconds).
- **Study notes:** Callers should tag metric provenance before combining with other CPU sources.

### `sources/virtualization-containers/podman/vendor/github.com/power-devops/perfstat/uptime.go`
- **Purpose:** Boot time and uptime helpers.
- **Important symbols/config:** `BootTime()`, `UptimeSeconds()`, `timeSince`.
- **Dependencies:** C helper `boottime()` (utmpx), Go `time`.
- **Integration role:** Lightweight system liveness timing utilities.
- **Risks:** Depends on utmpx boot record availability; returns generic error when missing.
- **Study notes:** Uses wall-clock `time.Now().Unix()`, so uptime can be skewed by clock changes.

