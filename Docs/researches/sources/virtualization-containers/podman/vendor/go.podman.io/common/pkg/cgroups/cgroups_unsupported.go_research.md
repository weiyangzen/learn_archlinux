# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/cgroups/cgroups_unsupported.go

Source group: `group-035616-42d3cfb5d0da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/cgroups/blkio_linux.go`
- **Purpose:** Parse cgroup v2 `io.stat` and populate `cgroups.Stats.BlkioStats.IoServiceBytesRecursive`.
- **Important symbols/config:** `blkioStat`, `readCgroup2MapFile`, op-name normalization (`rbytes`→`read`, `wbytes`→`write`), `cgroups.BlkioStatEntry`.
- **Dependencies:** `github.com/opencontainers/cgroups`; helpers from same package (`readCgroup2MapFile`).
- **Integration role:** Registered via `handlers[Blkio]` in `cgroups_linux.go`; contributes blkio metrics in `CgroupControl.Stat()`.
- **Risks:** Device tuple parsing appears swapped (`major:minor` key is read into `minor, major`), which can mislabel devices in stats.
- **Study notes:** Ignores malformed tokens (`continue`), but parse failures on numeric fields are hard errors.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/cgroups/cgroups_linux.go`
- **Purpose:** Core Linux cgroup v2 control plane: create/load/update/delete cgroups, gather stats, helper parsing, unified-mode detection, ownership checks.
- **Important symbols/config:** `CgroupControl`, `New/NewSystemd/Load`, `Stat`, `AvailableControllers`, `createCgroupv2Path`, `rmDirRecursively`, `IsCgroup2UnifiedMode` (`sync.Once`-cached), constants (`cgroupRoot`, controller names), `handlers` map.
- **Dependencies:** `opencontainers/cgroups`, `opencontainers/cgroups/fs2`, `go-systemd/dbus`, `godbus/dbus`, `golang.org/x/sys/unix`, Podman storage libs (`fileutils`, `unshare`).
- **Integration role:** Central orchestrator used by per-controller stat files and `systemd_linux.go`; bridges direct cgroupfs and systemd-managed paths.
- **Risks:**
  - `DeleteByPathConn(path, ...)` ignores `path` for non-systemd and uses `c.config.Path`.
  - `createCgroupv2Path` defers cleanup inside loop; closure capture of `current` can make rollback behavior fragile.
  - `Stat()` iterates map handlers (non-deterministic order), usually fine but can affect debugging consistency.
  - Retry loops (`EBUSY`) and signal escalation in `rmDirRecursively` are aggressive; may kill lingering processes.
- **Study notes:** Handles rootless controller discovery via `/proc/<pid>/cgroup`; uses cgroup v2 semantics (`cgroup.controllers`, `cgroup.subtree_control`, `cgroup.kill`).

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/cgroups/cgroups_unsupported.go`
- **Purpose:** Non-Linux stub implementation.
- **Important symbols/config:** `IsCgroup2UnifiedMode`, `UserOwnsCurrentSystemdCgroup` both return `(false, nil)`.
- **Dependencies:** None.
- **Integration role:** Build-tag fallback (`!linux`) so package compiles on unsupported platforms.
- **Risks:** Silent “not supported” behavior (no error) can mask platform mismatch if callers expect explicit failure.
- **Study notes:** Minimal compatibility shim only.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/cgroups/cpu_linux.go`
- **Purpose:** Populate CPU usage stats from cgroup v2 `cpu.stat`.
- **Important symbols/config:** `cpuStat`, keys `usage_usec` and `system_usec`, microseconds→nanoseconds conversion (`*1000`).
- **Dependencies:** `opencontainers/cgroups`, `readCgroup2MapFile`.
- **Integration role:** Bound to `handlers[CPU]`; fills `m.CpuStats`.
- **Risks:** Only reads total and kernel usage; user-mode or throttling fields are not populated here.
- **Study notes:** Missing keys are tolerated (field remains zero), parse errors are fatal.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/cgroups/memory_linux.go`
- **Purpose:** Populate memory usage/limit for cgroup v2.
- **Important symbols/config:** `memoryStat`, reads `memory.current`, `memory.stat` key `inactive_file`, `memory.max`; usage computed as `max(0, current-inactive_file)`.
- **Dependencies:** `opencontainers/cgroups`, helper readers (`readFileAsUint64`, `readFileByKeyAsUint64`).
- **Integration role:** Bound to `handlers[Memory]`; fills `m.MemoryStats`.
- **Risks:** Requires `inactive_file` to exist; if kernel file format differs/missing key, function errors out.
- **Study notes:** Mirrors Docker-style “working set” calculation rather than raw `memory.current`.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/cgroups/pids_linux.go`
- **Purpose:** Populate PID count from `pids.current`.
- **Important symbols/config:** `pidsStat`, guard on empty `ctr.config.Path`.
- **Dependencies:** `opencontainers/cgroups`, `readFileAsUint64`.
- **Integration role:** Bound to `handlers[Pids]`; sets `m.PidsStats.Current`.
- **Risks:** Empty path returns success with no data, which may hide misconfiguration.
- **Study notes:** Minimal controller reader, no limit parsing.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/cgroups/systemd_linux.go`
- **Purpose:** Create/destroy transient systemd units for cgroup control and translate OCI cgroup resources into systemd properties.
- **Important symbols/config:** `systemdCreate`, `systemdDestroyConn`, `resourcesToProps`, `rangeToBits`, `BlkioDev`.
- **Dependencies:** `go-systemd/dbus`, `godbus/dbus`, `opencontainers/cgroups`, `math/big`, `slices`.
- **Integration role:** Invoked by `CgroupControl.CreateSystemdUnit/CreateSystemdUserUnit`; enables systemd-backed cgroup management path.
- **Risks:**
  - CPU quota conversion uses unsigned math; negative quotas (if present) can misconvert.
  - Assumes blkio throttled devices are `/dev/block/major:minor`; comment notes this is an approximation.
  - Waits on unit job channel without timeout.
  - `MemorySwapMax` uses `uint64(-1)` convention; correctness depends on systemd’s interpretation.
- **Study notes:** First attempt sets `Delegate=true`, second attempt omits it (compatibility fallback).

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/cgroups/utils_linux.go`
- **Purpose:** Low-level cgroup file I/O helpers, blkio config writers, and process/cgroup migration utilities.
- **Important symbols/config:** `OpenFile` (secure `openat2` path resolution), `WriteFile`, `ReadFile`, `BlkioFiles`, `SetBlkioThrottle`, `GetOwnCgroup/GetCgroupProcess`, `MoveUnderCgroup`, `MaybeMoveToSubCgroup`, `TestMode`.
- **Dependencies:** `golang.org/x/sys/unix`, `opencontainers/cgroups`, `logrus`, stdlib I/O/path packages.
- **Integration role:** Shared utility layer used by cgroup setup and runtime migration flows; encapsulates safety checks for cgroup file access.
- **Risks:**
  - Possible file-descriptor leak around `fdTest` in `OpenFile` (opened cgroup root fd is not visibly closed in normal path).
  - `MoveUnderCgroup` best-effort PID moves log debug on failures; partial migration can occur silently at higher levels.
  - Fallback path (when `openat2` unavailable) relies on runtime `statfs` verification, less strict than `RESOLVE_*` protections.
- **Study notes:** `MaybeMoveToSubCgroup` is `sync.Once`-guarded and only moves when current cgroup is `/` on cgroup v2 systems.

