# Research: sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/systemd/devices.go

Source group: `group-037120-e6c27e828d56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/systemd/common.go`

- **Purpose**
  - Shared systemd/cgroup helper layer for both v1 (`LegacyManager`) and v2 (`UnifiedManager`): unit naming, slice expansion, dbus property construction, unit lifecycle, version/feature gating, CPU/cpuset/device property translation.
- **Important symbols/config**
  - `defCPUQuotaPeriod=100000` (kernel default period).
  - Global caches: `systemdVersion()` via `versionOnce`, `IsRunningSystemd()` via `isRunningSystemdOnce`.
  - `ExpandSlice()` enforces valid `.slice` naming and expands dashed hierarchy to systemd path form.
  - `startUnit()`/`stopUnit()` wrap transient unit calls with 30s status wait, reset-failed behavior, and special handling for `UnitExists`.
  - `addCPUQuota()` converts cgroup quota/period into `CPUQuotaPerSecUSec`, rounds up to 10ms-equivalent granularity, and may mutate quota input.
  - `addCpuset()` gates `AllowedCPUs` / `AllowedMemoryNodes` on systemd `>=244`.
  - `GenerateDeviceProps` is an injectable function pointer; absent unless devices package wires it.
- **Dependencies**
  - `go-systemd/dbus`, `godbus/dbus`, `logrus`, `opencontainers/cgroups`, local `RangeToBits`.
- **Integration role**
  - Central compatibility shim between runc resource model and systemd dbus properties, reused by both cgroup drivers.
- **Risks**
  - Global cached systemd version can go stale across daemon lifetime.
  - Unit start/stop waits can timeout under slow/loaded systemd.
  - Quota rounding mutates requested value to preserve fs/systemd consistency; caller surprise possible.
  - Device handling depends on runtime injection; missing injector yields `ErrDevicesUnsupported` when rules provided.
- **Study notes**
  - Read alongside `v1.go` and `v2.go` call sites (`Apply`, `Set`) to see where properties vs cgroupfs writes diverge.

---

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/systemd/cpuset.go`

- **Purpose**
  - Converts cpuset range strings (e.g. `"1,3-5"`) into little-endian byte masks expected by systemd dbus for `AllowedCPUs`/`AllowedMemoryNodes`.
- **Important symbols/config**
  - `RangeToBits(str)`:
    - Accepts whitespace and empty comma segments.
    - Supports single values and `start-end` ranges.
    - Rejects inverted ranges and empty effective value.
    - Uses `big.Int` bit setting, then reverses `Bytes()` output order.
- **Dependencies**
  - `math/big`, `strconv`, `strings`, `errors`.
- **Integration role**
  - Used by `addCpuset` and v2 unified map translation for cpuset properties.
- **Risks**
  - Large ranges can cause expensive per-bit loops.
  - Strict decimal parsing; malformed tokens fail whole conversion.
- **Study notes**
  - Endianness reversal is critical; without it, systemd applies wrong CPU/node mask.

---

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/systemd/dbus.go`

- **Purpose**
  - Manages shared systemd dbus connection lifecycle with lazy init, root/rootless mode consistency, reconnect-on-closed, and EAGAIN backoff.
- **Important symbols/config**
  - Global state: `dbusC`, `dbusMu`, `dbusInited`, `dbusRootless`.
  - `newDbusConnManager(rootless)` enforces single mode (panic on mixed root/rootless).
  - `getConnection()` lazily creates and caches connection; includes rootless hint in error text.
  - `newConnection()` retries up to 7 times on `unix.EAGAIN` with exponential backoff + jitter.
  - `retryOnDisconnect()` retries operation when `dbus.ErrClosed`.
- **Dependencies**
  - `go-systemd/dbus`, `godbus/dbus`, `x/sys/unix`, `math/rand/v2`.
  - Rootless path depends on local `newUserSystemdDbus()` in `user.go`.
- **Integration role**
  - Underpins all dbus interactions in `common.go`, `v1.go`, and `v2.go`.
- **Risks**
  - Package-global singleton introduces cross-manager coupling.
  - Panic path if process attempts both root and rootless managers in one runtime.
  - Retry loop on closed connections has no explicit cap (relies on reconnect success).
- **Study notes**
  - Review concurrent call paths to ensure expectations around shared singleton are acceptable in embedding runtimes.

---

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/systemd/devices.go`

- **Purpose**
  - Decides whether to freeze/thaw container around `SetUnitProperties` to avoid disruptive transient device access failures from systemd rule updates.
- **Important symbols/config**
  - `(*LegacyManager).freezeBeforeSet(unitName, r)`:
    - Special-cases `SkipDevices` and optionally `SkipFreezeOnSet`.
    - Inspects current unit `DevicePolicy`/`DeviceAllow`; if defaults (`auto` + empty list), skip freeze.
    - Preserves existing frozen state and desired target freezer state (`r.Freezer`).
- **Dependencies**
  - `reflect`, `godbus/dbus`, local `getUnitTypeProperty`, `LegacyManager.GetFreezerState`.
- **Integration role**
  - Called in v1 `Set()` before dbus property update.
- **Risks**
  - Property reads are best-effort; failures silently fall back to freezing.
  - Reflect-based empty-slice check depends on dbus value shape.
- **Study notes**
  - This is a behavioral workaround for systemd device-rule application semantics, not a generic freezer policy.

---

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/systemd/user.go`

- **Purpose**
  - Implements rootless/user-instance systemd dbus connection setup plus environment/UID detection helpers.
- **Important symbols/config**
  - `newUserSystemdDbus()`:
    - Detects session bus address and UID, then manually `Dial` + `AuthExternal(uid)` + `Hello`.
  - `DetectUID()`:
    - Uses `os.Getuid()` unless in user namespace, then parses `busctl --user status` `OwnerUID=...`.
  - `DetectUserDbusSessionBusAddress()`:
    - Prefers `DBUS_SESSION_BUS_ADDRESS`; fallback `unix:path=$XDG_RUNTIME_DIR/bus`.
- **Dependencies**
  - `go-systemd/dbus`, `godbus/dbus`, `moby/sys/userns`, `os/exec`.
- **Integration role**
  - Used by dbus manager in rootless mode (`dbus.go`).
- **Risks**
  - Hard dependency on `busctl` availability in userns path.
  - Environment-dependent failures are common; error text includes package install/re-login guidance.
- **Study notes**
  - Rootless failures often originate here; validate env vars and user session services first during debugging.

---

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/systemd/v1.go`

- **Purpose**
  - Cgroup v1 systemd-backed manager (`LegacyManager`) combining transient unit control with direct cgroupfs operations for full controller coverage.
- **Important symbols/config**
  - `NewLegacyManager()` rejects rootless and unified-v2 settings.
  - `legacySubsystems` lists v1 controllers and name groups managed.
  - `genV1ResourcesProperties()` maps selected resources to systemd properties (memory, shares, quota, blkio, pids, cpuset, devices).
  - `Apply()` creates scope/slice unit with accounting/delegation/default-dependencies flags, then joins cgroups.
  - `joinCgroups()`:
    - lets systemd handle `name=systemd`,
    - special cpuset `ApplyDir`,
    - manual mkdir + `cgroup.procs` writes for others.
  - `Set()` freezes when needed, sets unit properties, thaws, then applies all subsystem `Set` via fs controllers.
- **Dependencies**
  - `opencontainers/cgroups`, `opencontainers/cgroups/fs`, systemd dbus helpers in this package.
- **Integration role**
  - Primary v1 manager implementation used when systemd cgroup driver selected.
- **Risks**
  - Dual-write model (systemd + cgroupfs) can diverge in edge cases.
  - Freeze/thaw failures may block updates (except missing freezer subsystem path).
  - `initPaths()` requires `devices` mountpoint; missing devices hierarchy is fatal.
- **Study notes**
  - Compare with `v2.go` to understand why v1 still writes many controllers directly.

---

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/systemd/v2.go`

- **Purpose**
  - Cgroup v2 unified systemd manager (`UnifiedManager`) with dbus property mapping plus fs2 manager for kernel file application/stat/freeze lifecycle.
- **Important symbols/config**
  - `cpuIdleSupportedVersion=252`; cpu.idle mapped indirectly by `CPUWeight=0`.
  - `unifiedResToSystemdProps()` best-effort translation of `Resources.Unified` keys (`cpu.max`, `cpu.weight`, cpuset, memory.*, `pids.max`, etc.); unknown keys logged and left for fs2.
  - `genV2ResourcesProperties()`:
    - pre-checks memory usage safety (`fs2.CheckMemoryUsage`),
    - maps standard resources and unified map,
    - handles swap conversion and CPUIdle/CPUWeight conflict.
  - `initPath()` builds secure cgroup path using expanded slice + unit name + `securejoin`.
  - `Apply()` starts systemd unit, ensures cgroup path, optional `OwnerUID` chown on directory + delegate files.
  - `Set()` applies dbus properties then `fsMgr.Set(r)` for full kernel-state sync.
- **Dependencies**
  - `opencontainers/cgroups`, `opencontainers/cgroups/fs2`, `go-systemd/dbus`, `filepath-securejoin`, local dbus/common helpers.
- **Integration role**
  - Primary v2 manager implementation; handles rootful and rootless with different slice/control-group derivation.
- **Risks**
  - Property translation is partial by design; behavior depends on fs2 follow-up.
  - CPUIdle and CPUWeight are mutually constrained; one may be ignored with warning.
  - Rootless path/chown logic depends on runtime ownership and delegate-file availability.
- **Study notes**
  - Key pattern: systemd properties are an optimization/compat layer; fs2 remains source of truth for unsupported/unknown unified knobs.

