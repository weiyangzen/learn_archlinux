# Research: sources/base-system/systemd/src/core/dbus-automount.h

Source group: `group-008605-02353be166c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/core/cgroup.c`

**Purpose**
- Core implementation of systemd unit cgroup lifecycle: calculate controller masks, create/realize/prune cgroups, apply resource settings, attach PIDs, track events, and expose accounting.
- Bridges declarative unit `CGroupContext` to kernel state (`cgroupfs`, BPF hooks, xattrs, netfilter sets, inotify/event loop).

**Important Symbols / Configuration**
- Mask orchestration: `unit_get_target_mask()`, `unit_get_enable_mask()`, `unit_get_members_mask()`, `unit_get_delegate_mask()`.
- Realization pipeline: `unit_realize_cgroup_now_disable()` (depth-first disable), `unit_realize_cgroup_now_enable()` (breadth-first enable), `unit_update_cgroup()`.
- Apply functions per controller: CPU (`cpu.weight`, `cpu.max`, `cpu.idle`), cpuset, IO (`io.weight/io.max/io.latency`), memory (`memory.*`), pids (`pids.max`), BPF pseudo-controllers.
- Runtime tracking: `CGroupRuntime` fields for masks, cgroup path/id, watches, accounting baselines/caches, BPF attachments.
- Event handling: inotify on `cgroup.events` and `memory.events`, deferred queues for cgroup-empty and OOM processing.
- Serialization: `cgroup_runtime_serialize()` / `cgroup_runtime_deserialize_one()` persists realized state and accounting across reexec/reload.

**Dependencies**
- Heavy use of internal cgroup helpers (`cg_*`), BPF modules (`bpf_*`), nft/netlink helpers, procfs/system metrics, sd-event/sd-bus.
- Relies on manager/unit abstractions (`Manager`, `Unit`, slice dependency traversal).

**Integration Role**
- Central control-plane for resource management in core manager.
- Feeds D-Bus-visible accounting/limit behavior and cooperates with startup/shutdown state transitions.
- Enables optional policy layers: IP firewall/accounting, device ACL via BPF, socket bind/interface restrictions, managed OOM annotations via xattrs.

**Risks / Edge Cases**
- Kernel feature variance handled as best-effort (many `ENOENT/EOPNOTSUPP/EROFS` downgrades); behavior may silently degrade.
- User-manager PID moves may fail directly and fallback to bus-mediated attach.
- Root-cgroup semantics are special (some files absent; sysctl fallback for pids).
- Serialization/deserialization mismatches can skew cached metrics if fields change.
- Complex ordering rules (enable vs disable direction) are correctness-critical for hierarchy consistency.

**Study Notes**
- Start from mask computation (`unit_get_*_mask`) before reading apply logic.
- Then trace `unit_realize_cgroup()` → `unit_update_cgroup()` → `cgroup_context_apply()` for end-to-end flow.
- Keep cgroup v1/v2/BPF mask distinctions explicit; many conditions depend on that split.

---

### FILE: `sources/base-system/systemd/src/core/cgroup.h`

**Purpose**
- Public core header defining cgroup data models and API contracts used across manager/unit code.

**Important Symbols / Configuration**
- Config model: `CGroupContext` (mostly static unit settings).
- Runtime model: `CGroupRuntime` (dynamic realized state, watchers, accounting caches, BPF handles).
- Key enums: `CGroupDevicePolicy`, `CGroupDevicePermissions`, `CPUSetPartition`, `CGroupPressureWatch`, accounting metric enums, `CGroupLimitType`, `FreezerAction`.
- Helper semantics:
  - `cgroup_tasks_max_isset()` / `cgroup_tasks_max_resolve()`
  - `cgroup_context_want_pressure()` (AUTO ties pressure watching to relevant accounting config)
  - `cgroup_context_has_device_policy()`.

**Dependencies**
- Depends on forward declarations (`core-forward.h`) and utility types (`CGroupMask`, `CPUSet`, `NFTSetContext`, `Set`, `FDSet`, `BPFProgram`).

**Integration Role**
- Defines the cross-module ABI for cgroup control, accounting queries, realization/invalidation, serialization, and freezer operations.

**Risks / Edge Cases**
- Bitfields and defaults in `CGroupContext`/`CGroupRuntime` must stay synchronized with init/serialize logic in `cgroup.c`.
- Enum/string-table mappings require maintenance whenever enum values expand.

**Study Notes**
- Read alongside `cgroup_context_init()` and serialization code to understand default-value assumptions and persistence behavior.

---

### FILE: `sources/base-system/systemd/src/core/clock-warp.c`

**Purpose**
- Handles early boot/system-manager clock correction mechanics:
  - seals legacy `settimeofday()` “timewarp” behavior,
  - adjusts realtime clock to a minimum epoch (or back within a valid range if allowed).

**Important Symbols / Configuration**
- `clock_reset_timewarp()`: dummy `settimeofday(NULL, &tz)` call.
- `clock_apply_epoch(bool allow_backwards)`:
  - reads mtimes from `TIMESYNCD_CLOCK_FILE` and `EPOCH_CLOCK_FILE`,
  - compares with built-in `TIME_EPOCH`,
  - applies `clock_settime(CLOCK_REALTIME, ...)` when now is too old (or too far ahead when backwards allowed),
  - logs with `SD_MESSAGE_TIME_BUMP_STR`.

**Dependencies**
- Uses `clock-util.h`, `time-util.h`, `sd-messages.h`, filesystem `stat`.

**Integration Role**
- Ensures system time starts from sane baseline even before/without full NTP sync.

**Risks / Edge Cases**
- If timestamp files are missing/corrupt or mtimes zeroed, behavior falls back to built-in epoch or skips.
- Backward adjustment only possible when `allow_backwards` is true and valid-range checks trigger.

**Study Notes**
- Follow precedence of epoch sources: built-in epoch vs timesyncd file vs epoch file.

---

### FILE: `sources/base-system/systemd/src/core/clock-warp.h`

**Purpose**
- Small interface header exposing clock-warp entry points.

**Important Symbols**
- `clock_reset_timewarp()`
- `clock_apply_epoch(bool allow_backwards)`

**Integration Role**
- Included by manager startup code paths that perform early time initialization.

**Risks / Study Notes**
- Minimal header; behavior lives entirely in implementation.

---

### FILE: `sources/base-system/systemd/src/core/core-forward.h`

**Purpose**
- Central forward-declaration hub for core types/enums to reduce include coupling.

**Important Symbols**
- Forward typedefs for major core objects (`Manager`, `Unit`, `Service`, `Socket`, `CGroup*`, etc.).
- Exports shared forward headers and `unit-def.h` via IWYU pragmas.

**Dependencies**
- Depends on lightweight forward headers (`conf-parser-forward.h`, `shared-forward.h`).

**Integration Role**
- Breaks cyclic include chains and keeps compile units lighter.

**Risks / Study Notes**
- Must remain consistent with real type names; stale forward declarations can produce subtle compile issues.

---

### FILE: `sources/base-system/systemd/src/core/crash-handler.c`

**Purpose**
- PID 1 crash-path handling for fatal signals: optional core dump, crash shell, console switch, then freeze/reboot/poweroff/exit.

**Important Symbols / Configuration**
- `install_crash_handler()` installs handler on `SIGNALS_CRASH_HANDLER` with `SA_SIGINFO|SA_NODEFER`.
- `crash(...)` signal handler:
  - avoids allocator-heavy behavior,
  - optional core-dump child via `raw_clone(SIGCHLD)` + re-raise signal,
  - structured emergency logging (`sd-messages` IDs),
  - optional crash shell (`/bin/sh`) on console.
- `freeze_or_exit_or_reboot()`:
  - in containers: exits with `EXIT_EXCEPTION`,
  - otherwise follows `arg_crash_action` (`freeze`, `reboot`, `poweroff`).

**Dependencies**
- Uses low-level signal/process/terminal/reboot utilities, global runtime args from `main.h`, virtualization detection.

**Integration Role**
- Last-resort failure strategy for system manager reliability and diagnosability.

**Risks / Edge Cases**
- Signal-handler context is fragile; non-async-signal-safe operations are dangerous (code explicitly warns).
- Crash shell and reboot paths can fail; code logs and falls back to freeze.

**Study Notes**
- Distinguish container vs host behavior and role of `arg_dump_core`, `arg_crash_shell`, `arg_crash_chvt`, `arg_crash_action`.

---

### FILE: `sources/base-system/systemd/src/core/crash-handler.h`

**Purpose**
- Declares crash-action enum, lookup table API, and crash handler entry points.

**Important Symbols**
- `CrashAction` enum (`CRASH_FREEZE`, `CRASH_REBOOT`, `CRASH_POWEROFF`)
- `freeze_or_exit_or_reboot()`
- `install_crash_handler()`

**Integration Role**
- Shared contract between argument parsing/config and crash-handler implementation.

---

### FILE: `sources/base-system/systemd/src/core/dbus-automount.c`

**Purpose**
- D-Bus property exposure and transient-property mutation logic for automount units.

**Important Symbols / Configuration**
- `bus_automount_vtable` exports properties:
  - `Where`, `ExtraOptions`, `DirectoryMode`, `Result`, `TimeoutIdleUSec`.
- `bus_automount_set_property()`:
  - only handles transient unit stub stage,
  - delegates to typed helpers (`bus_set_transient_path/string/usec_fix_0/mode_t`).
- `property_get_result` enum getter via `BUS_DEFINE_PROPERTY_GET_ENUM`.

**Dependencies**
- `automount.h`, bus property helper modules, sd-bus vtable API.

**Integration Role**
- Part of unit D-Bus API surface for dynamic automount configuration (not static file parsing path).

**Risks / Edge Cases**
- Non-transient or already-loaded units won’t be modified here.
- Property handling is explicit whitelist; unknown properties silently return 0 (no-op).

**Study Notes**
- Pair with automount unit load/state code to see when `UNIT_STUB` transient writes are accepted.

---

### FILE: `sources/base-system/systemd/src/core/dbus-automount.h`

**Purpose**
- Header for automount D-Bus vtable and property setter entry point.

**Important Symbols**
- `extern const sd_bus_vtable bus_automount_vtable[];`
- `bus_automount_set_property(...)`

**Integration Role**
- Connects automount unit type registration with D-Bus dispatch layer.

