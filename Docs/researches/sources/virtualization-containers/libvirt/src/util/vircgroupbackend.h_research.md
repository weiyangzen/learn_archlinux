# Research: sources/virtualization-containers/libvirt/src/util/vircgroupbackend.h

Source group: `group-029654-77c82abaaaa8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/util/vircgroup.c`
- **Purpose:** Main cgroup orchestration layer for libvirt: detects host cgroup layout, creates/queries/removes cgroups, moves tasks, and exposes controller operations through backend dispatch.
- **Important symbols/config:**
  - `VIR_ENUM_IMPL(virCgroupController, ...)` maps controller IDs to names.
  - Constructors: `virCgroupNew*`, `virCgroupNewMachine*`, `virCgroupNewPartition`, `virCgroupNewThread`.
  - Dispatch pattern: many APIs call backend ops via `VIR_CGROUP_BACKEND_CALL(...)`.
  - Linux/non-Linux split via `#ifdef __linux__`; non-Linux returns `ENXIO/ENOSYS`.
  - Controller stats constants: `CGROUP_NB_TOTAL_CPU_STAT_PARAM`, `CGROUP_NB_PER_CPU_STAT_PARAM`.
- **Dependencies:** `vircgroupbackend.*`, `vircgrouppriv.h`, GLib (`g_autoptr`, `GVariant`), system files (`/proc/mounts`, `/proc/*/cgroup`, `/proc/cgroups`), systemd DBus helpers (`virGDBus*`, `virSystemd*`), filesystem helpers (`virfile`, `virdir`).
- **Integration role:** Public API implementation used by drivers (QEMU/LXC/etc.) for resource control; delegates cgroup-v1/v2 specifics to backends while keeping shared lifecycle/error handling in one place.
- **Risks/edge cases:**
  - Heavy reliance on parsing procfs text formats; kernel/userspace format differences can break detection.
  - Recursive kill/remove paths are race-prone with process churn.
  - Nested-group behavior (`virCgroupGetNested`) means operations may target child subgroup rather than top object.
  - Machine/systemd setup has multi-path fallback (`systemd` then manual), with partial-failure cleanup complexity.
- **Study notes:** Start from `virCgroupNew()` and `virCgroupNewMachine()` flows, then read kill/remove (`virCgroupKillRecursive*`, `virCgroupRemoveRecursively`) and stats APIs (`virCgroupGetPercpuStats`) for behavior nuances.

### FILE: `sources/virtualization-containers/libvirt/src/util/vircgroup.h`
- **Purpose:** Public cgroup API and constants for the rest of libvirt.
- **Important symbols/config:**
  - Controller enum `VIR_CGROUP_CONTROLLER_*` and thread enum `virCgroupThreadName`.
  - Device ACL flags `VIR_CGROUP_DEVICE_*`.
  - CPU constraint constants (`VIR_CGROUP_CPU_*`, `VIR_CGROUPV2_WEIGHT_*`).
  - Public lifecycle/action APIs: create/detect, add task, set memory/cpu/blkio/cpuset/freezer, kill/remove, ownership, inode.
- **Dependencies:** `virbitmap.h`, `virenum.h`, typed params (`virTypedParameterPtr` usage in prototypes), GLib cleanup macro (`G_DEFINE_AUTOPTR_CLEANUP_FUNC`).
- **Integration role:** Stable interface boundary between libvirt drivers and backend-specific implementation in `vircgroup.c` + backend modules.
- **Risks:** Bitmask controllers are stored in `int`; guarded by `G_STATIC_ASSERT` but future enum growth must preserve this invariant.
- **Study notes:** Use this as API index first; then map each function to `vircgroup.c` implementation and backend callback it eventually dispatches to.

### FILE: `sources/virtualization-containers/libvirt/src/util/vircgroupbackend.c`
- **Purpose:** Backend registry/loader for cgroup implementations.
- **Important symbols/config:**
  - `virCgroupBackends[]` global registry indexed by `virCgroupBackendType`.
  - One-time init (`virOnce`) in `virCgroupBackendGetAll()`.
  - Registration order in `virCgroupBackendOnceInit()`: v2 then v1.
  - `virCgroupBackendForController()` chooses backend that reports controller presence for a group.
- **Dependencies:** `virthread` (`virOnce`), backend modules `vircgroupv2.h`/`vircgroupv1.h`, error reporting.
- **Integration role:** Central plugin-style switchboard; all high-level cgroup APIs depend on this to find an active implementation.
- **Risks:** Duplicate registration guarded, but wrong registration or callback table defects can fail all cgroup operations globally.
- **Study notes:** Small but critical; understand this before reading `VIR_CGROUP_BACKEND_CALL` macro behavior.

### FILE: `sources/virtualization-containers/libvirt/src/util/vircgroupbackend.h`
- **Purpose:** Defines backend ABI: callback types, backend struct, flags, and dispatch macro.
- **Important symbols/config:**
  - `virCgroupBackendFlags` and `virCgroupBackendTaskFlags` control group creation/task move semantics.
  - `struct _virCgroupBackend` contains mandatory lifecycle callbacks plus optional controller-specific callbacks.
  - `VIR_CGROUP_BACKEND_CALL(...)` macro handles lookup, unsupported-op errors, and call forwarding.
- **Dependencies:** `internal.h`, `vircgroup.h`, GLib `GHashTable` in kill callback signatures.
- **Integration role:** Contract between generic cgroup logic (`vircgroup.c`) and version-specific implementations (`vircgroupv1.c`, `vircgroupv2.c`).
- **Risks:** ABI-style struct is broad; missing callback assignment in backend leads to runtime `VIR_ERR_OPERATION_UNSUPPORTED`.
- **Study notes:** Treat this as the “interface spec”; when debugging behavior, verify which callback pointer is expected vs actually populated.

### FILE: `sources/virtualization-containers/libvirt/src/util/vircgrouppriv.h`
- **Purpose:** Internal/private definitions for cgroup core and backends.
- **Important symbols/config:**
  - Inclusion guard restriction (`LIBVIRT_VIRCGROUPPRIV_H_ALLOW`) limits usage to `vircgroup.c` and tests.
  - Internal structs: `virCgroupV1Controller`, `virCgroupV2Controller`, `virCgroup`.
  - `virCgroupGetNested(cgroup)` macro resolves nested subgroup preference.
  - Internal helper prototypes for raw value IO, partition escaping, block-device parsing, recursive removal/kill internals.
- **Dependencies:** `vircgroup.h`, `vircgroupbackend.h`.
- **Integration role:** Shared private data model across orchestration layer and backend code.
- **Risks:** `virCgroup` layout is tightly coupled to backend assumptions; field changes require coordinated updates across multiple C files.
- **Study notes:** Read this immediately before `vircgroup.c` and backend files to decode structure fields and nested semantics.

### FILE: `sources/virtualization-containers/libvirt/src/util/vircgroupv1.c`
- **Purpose:** Full cgroup v1 backend implementation for mount/placement detection, controller operations, stats, and lifecycle.
- **Important symbols/config:**
  - Availability detection via `/proc/cgroups` + `/proc/mounts` (`virCgroupV1Available`).
  - Mount/placement pipeline: `detectMounts`, `detectPlacement`, `validatePlacement`, `pathOfController`.
  - Creation semantics in `virCgroupV1MakeGroup`: skips systemd hierarchy, handles blkio old-kernel mkdir behavior, cpuset inheritance, optional `memory.use_hierarchy`.
  - Controller ops: memory limits/stats, cpu shares/quota/period, cpuacct stats, blkio throttling/weights, devices ACL, freezer, cpuset.
  - Backend registration table `virCgroupV1Backend` wires callbacks to ABI in `vircgroupbackend.h`.
- **Dependencies:** `vircgrouppriv.h`, filesystem/syscalls (`mount`, `mkdir`, `symlink`, `chown`), systemd helpers (`virSystemdMakeScopeName`), parsing helpers (`virStrToLong_*`), `virFileExists`/raw cgroup file IO from core helpers.
- **Integration role:** Legacy-hierarchy implementation used when v1 controllers are mounted/selected; interoperates with generic APIs and optional systemd unit property updates via DBus.
- **Risks/edge cases:**
  - Co-mounted controller handling requires symlink/link-point correctness.
  - Scheduler-specific blkio files (`bfq/cfq`) can make weight operations unsupported.
  - Text parsing of `memory.stat`, `cpuacct.stat`, blkio stats is format-sensitive.
  - Some logic intentionally degrades (e.g., blkio mkdir failure treated as unmounted), which can hide partial capability loss.
- **Study notes:** Follow control flow from `virCgroupV1DetectControllers` and `virCgroupV1MakeGroup`; those two determine most runtime behavior and failure modes.

### FILE: `sources/virtualization-containers/libvirt/src/util/vircgroupv1.h`
- **Purpose:** Minimal header declaring v1 backend registration entrypoint.
- **Important symbols/config:** `virCgroupV1Register(void)`.
- **Dependencies:** none beyond standard include path usage.
- **Integration role:** Consumed by backend registry init (`vircgroupbackend.c`) to install v1 callback table.
- **Risks:** Low; mismatch between declaration and implementation would break backend registration at init.
- **Study notes:** Trivial file; relevant mainly for understanding backend wiring order.

