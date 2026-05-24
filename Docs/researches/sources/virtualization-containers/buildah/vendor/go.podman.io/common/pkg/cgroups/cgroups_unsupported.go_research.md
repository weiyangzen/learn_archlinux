# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/cgroups/cgroups_unsupported.go

Source group: `group-027910-9b300f361736`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/cgroups/blkio_linux.go`
- Purpose: Populates `m.BlkioStats.IoServiceBytesRecursive` from cgroup v2 `io.stat`.
- Important symbols/config: `blkioStat`, `readCgroup2MapFile`, `cgroups.BlkioStatEntry`; normalizes op names `rbytes->read`, `wbytes->write` for v1-style compatibility.
- Dependencies: `strconv`, `strings`, `github.com/opencontainers/cgroups`; relies on `CgroupControl.config.Path` and `io.stat` key/value format.
- Integration role: Registered through `handlers[Blkio]` in `cgroups_linux.go`, contributing one controller’s stats to `CgroupControl.Stat()`.
- Risks: Parses device key as `minor=d[0], major=d[1]` from `k="X:Y"`, which appears reversed versus common `major:minor` conventions; malformed tokens are silently skipped, reducing observability.
- Study notes: Expects map entries like `"<dev>": ["rbytes=...", "wbytes=..."]`; returns hard errors on parse failures but tolerates format fragments via `continue`.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/cgroups/cgroups_linux.go`
- Purpose: Core cgroup v2 control plane for create/load/update/delete/stat, systemd integration entry points, controller discovery, path setup, ownership checks, and recursive removal.
- Important symbols/config: `CgroupControl`, `handlers`, `New/NewSystemd/Load`, `Stat`, `createCgroupv2Path`, `rmDirRecursively`, `IsCgroup2UnifiedMode`, `AvailableControllers`, `SystemCPUUsage`, `TestMode`.
- Dependencies: `opencontainers/cgroups`, `opencontainers/cgroups/fs2`, `coreos/go-systemd/dbus`, `godbus/dbus`, `storage/pkg/unshare`, `storage/pkg/fileutils`, `x/sys/unix`, procfs and `/sys/fs/cgroup`.
- Integration role: Central orchestrator; stat handlers (`cpu/memory/pids/blkio`) plug into `Stat()`, fs2 manager handles `Set/Apply`, systemd helper functions are called from systemd-specific flows.
- Risks: `Stat()` iterates map `handlers` (non-deterministic order); `createCgroupv2Path` enables all root controllers down tree and retries `EBUSY` with tight loop; `sync.Once` cache in `IsCgroup2UnifiedMode` can hide runtime mount changes in long-lived/test processes; aggressive kill path in `rmDirRecursively` escalates to `SIGKILL`.
- Study notes: `readFileAsUint64` and keyed variant treat `"max"` as `math.MaxUint64`; rootless controller discovery switches to current process cgroup path; `ErrStatCgroup` indicates all handlers missing/not readable.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/cgroups/cgroups_unsupported.go`
- Purpose: Non-Linux build stub.
- Important symbols/config: `IsCgroup2UnifiedMode`, `UserOwnsCurrentSystemdCgroup` both return `(false, nil)`.
- Dependencies: None beyond package.
- Integration role: Keeps package buildable on unsupported OSes without cgroup behavior.
- Risks: Silent false/`nil` may mask unsupported behavior unless callers explicitly gate for platform.
- Study notes: Behavior intentionally minimal; Linux-only functionality resides behind build tags elsewhere.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/cgroups/cpu_linux.go`
- Purpose: Reads CPU usage stats from cgroup v2 `cpu.stat`.
- Important symbols/config: `cpuStat`, fields `usage_usec`, `system_usec`; writes to `m.CpuStats.CpuUsage`.
- Dependencies: `readCgroup2MapFile`, `cleanString`, `strconv`, `opencontainers/cgroups`.
- Integration role: `handlers[CPU]` contributor for `CgroupControl.Stat()`.
- Risks: Assumes token presence (`val[0]`) when key exists; no user-mode field extraction (only total and kernel).
- Study notes: Converts microseconds to nanoseconds (`*1000`) to match expected OCI stats units.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/cgroups/memory_linux.go`
- Purpose: Computes memory usage/limit from cgroup v2 files.
- Important symbols/config: `memoryStat`; reads `memory.current`, `memory.stat` key `inactive_file`, and `memory.max`; usage formula mirrors Docker (`current - inactive_file`, floor at 0).
- Dependencies: `readFileAsUint64`, `readFileByKeyAsUint64`, `filepath`, `opencontainers/cgroups`.
- Integration role: `handlers[Memory]` contributor to `CgroupControl.Stat()`.
- Risks: Hard failure if `inactive_file` missing; no additional memory metrics populated (cache/rss breakdown omitted).
- Study notes: `"max"` propagates as `math.MaxUint64` via helpers, representing unlimited limit.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/cgroups/pids_linux.go`
- Purpose: Reads current PID count from `pids.current`.
- Important symbols/config: `pidsStat`; guard for empty `ctr.config.Path`.
- Dependencies: `readFileAsUint64`, `filepath`, `opencontainers/cgroups`.
- Integration role: `handlers[Pids]` contributor to `CgroupControl.Stat()`.
- Risks: Empty path returns nil without stats, which can obscure misconfigured control object.
- Study notes: Only current count is captured; no limit or events are read.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/cgroups/systemd_linux.go`
- Purpose: systemd transient unit lifecycle and resource-to-systemd-property translation.
- Important symbols/config: `systemdCreate`, `systemdDestroyConn`, `resourcesToProps`, `rangeToBits`, `BlkioDev`; properties like `CPUQuotaPerSecUSec`, `CPUWeight`, `MemoryMax`, `MemorySwapMax`, `AllowedCPUs`, `IO*`.
- Dependencies: `coreos/go-systemd/dbus`, `godbus/dbus`, `opencontainers/cgroups`, `math/big`, `slices`, `strconv`, `strings`.
- Integration role: Called by `CgroupControl.CreateSystemdUnit/CreateSystemdUserUnit/DeleteByPathConn` in core controller.
- Risks: Assumes blkio device path type `/dev/block/*`; conversion of cpuset strings is strict and can fail on malformed ranges; `MemorySwapMax` uses unsigned representation of `-1` sentinel (works only if systemd interprets max as infinity).
- Study notes: `systemdCreate` retries twice, first with `Delegate=true`; cpuset conversion reverses byte order to match systemd bitset parsing.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/cgroups/utils_linux.go`
- Purpose: Low-level safe-ish cgroup file IO, blkio helpers, cgroup path discovery, process migration utilities, and root-cgroup self-relocation.
- Important symbols/config: `WriteFile`, `OpenFile`, `ReadFile`, `BlkioFiles`, `SetBlkioThrottle`, `GetOwnCgroup*`, `MoveUnderCgroup*`, `MaybeMoveToSubCgroup`, `TestMode`.
- Dependencies: `x/sys/unix` (`openat2`, fs magic checks), `opencontainers/cgroups`, `logrus`, procfs/sysfs.
- Integration role: Utility layer used by cgroup operations requiring robust file access and process movement.
- Risks: `OpenFile` appears to leave the root dirfd from `unix.Openat2(...cgroupRoot...)` unclosed on success path (fd leak risk); fallback path allows broader filesystem semantics when `openat2` unavailable; `MoveUnderCgroup` defers file close inside loop and may accumulate descriptors; process moves may partially fail and only log debug.
- Study notes: `OpenFile` uses `RESOLVE_BENEATH|RESOLVE_NO_MAGICLINKS` and adds `NO_XDEV|NO_SYMLINKS` on cgroup v2 for path-hardening; `MaybeMoveToSubCgroup` is once-only and relocates `/` cgroup callers into `init` subtree.

