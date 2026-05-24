# Research: sources/base-system/systemd/src/core/meson.build

Source group: `group-008616-ea49bf17f226`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/core/manager.c`
- **Purpose**: Central runtime orchestration for systemd’s core manager (`Manager`): startup/reload/reexec sequencing, unit/job lifecycle, event loop dispatch, signal/notify handling, environment generation, readiness/status reporting, and cleanup/GC.
- **Important symbols/configuration**:
  - Boot/status pacing: `JOBS_IN_PROGRESS_*`, `MANAGER_BUS_BUSY_THRESHOLD`, `MANAGER_BUS_MESSAGE_BUDGET`, `DEFAULT_TASKS_MAX`.
  - Lifecycle entry points: `manager_new()`, `manager_startup()`, `manager_loop()`, `manager_reload()`, `manager_free()`.
  - Event sources and dispatchers: notify/signals/SIGCHLD/timezone/time-change/user-lookup/handoff/pidref/pressure.
  - Job & transaction APIs: `manager_add_job_full()`, `manager_add_job_by_name()`, `manager_propagate_reload()`.
  - Unit loading/cache: `manager_load_unit_prepare()`, `manager_load_unit()`, `manager_unit_cache_should_retry_load()`.
  - Status/log control: show-status toggles, log target/level overrides, READY/STATUS notifications.
- **Dependencies**:
  - Heavy coupling to `sd-event`, `sd-bus`, `sd-netlink`, watchdog, cgroup, unit/job/transaction subsystems, varlink, generator framework, and optional BPF/audit/SELinux/plymouth paths.
  - Uses many per-unit vtable callbacks (`notify_message`, `sigchld_event`, `coldplug`, `catchup`, `timezone_change`, etc.) as extension points.
- **Integration role**:
  - Acts as the “hub” between kernel events/process state and higher-level unit state machines.
  - Bridges external control planes (signals, D-Bus, Varlink, notify sockets) into internal job transactions.
  - Handles reexec/reload continuity via serialization/deserialization and fd redistribution.
- **Risks / sharp edges**:
  - Complex event ordering and priority assumptions (notify vs SIGCHLD vs cgroup vs deferred queues) are correctness-critical.
  - Reload/reexec paths are state-dense; subtle regressions can cause dropped notifications or stale mappings.
  - Multiple IPC channels with credential/fd validation require careful hardening (barriers, SCM creds/pidfd, fd-store mapping).
  - GC/cleanup queue interactions can be fragile if unit/job invariants drift.
- **Study notes**:
  - Trace startup path first: `manager_new()` → `manager_startup()` → `manager_ready()` → `manager_loop()`.
  - Then follow signal/notify handling (`manager_dispatch_signal_fd`, `manager_dispatch_notify_fd`, `manager_dispatch_sigchld`) and queue drain order in `manager_loop()`.
  - For reliability work, focus on reload/reexec serialization boundaries and fd-store restoration/propagation.

### `sources/base-system/systemd/src/core/manager.h`
- **Purpose**: Defines the manager contract: `Manager` state container, enums, defaults, event priorities, and public APIs consumed by the rest of core.
- **Important symbols/configuration**:
  - Global limits: `MANAGER_MAX_NAMES`, IPC filter caps.
  - High-level enums: `ManagerState`, `ManagerObjective`, `ManagerTimestamp`, `WatchdogType`, `ManagerTestRunFlags`.
  - `UnitDefaults` (timeouts, accounting, OOM behavior, pressure thresholds, RLIMITs).
  - `Manager` struct fields covering queues, event sources, buses, cgroup tracking, environments, watchdog/log/status controls, reload accounting, fd-store mapping index.
  - Event priority constants (`EVENT_PRIORITY_*`) define sequencing guarantees across subsystems.
- **Dependencies**:
  - Pulls in unit/job/cgroup/execute/path-lookup/log/show-status/common-signal interfaces.
  - API surface ties directly to D-Bus/Varlink behavior and unit vtable callbacks implemented elsewhere.
- **Integration role**:
  - Serves as the core shared schema and function surface for all manager-related modules (`dbus-manager`, serialization, unit/job handlers, main bootstrap).
  - Encodes architectural invariants (runtime scope, reloading state, finished/running checks).
- **Risks / sharp edges**:
  - `Manager` is very large and cross-cutting; field coupling can make local changes globally risky.
  - Priority constants are easy to perturb accidentally; ordering regressions may be non-obvious.
  - Tri-state and counter-style flags (`first_boot`, `n_reloading`, `may_dispatch_stop_notify_queue`) require careful interpretation.
- **Study notes**:
  - Keep header and `manager.c` aligned when adding/removing fields/APIs.
  - Treat event priorities and queue membership flags as protocol-level behavior, not just implementation detail.

### `sources/base-system/systemd/src/core/meson.build`
- **Purpose**: Build graph for core systemd components: PID1 binary, executor binary, `libcore` static/shared libraries, generated sources, tests, and installation layout.
- **Important symbols/configuration**:
  - Source grouping: `systemd_sources`, `systemd_executor_sources`, `libcore_sources`.
  - Conditional feature wiring: SELinux source inclusion, BPF program inclusion (`BPF_FRAMEWORK`, `HAVE_LSM_INTEGRITY_TYPE`).
  - Codegen targets: gperf-based fragment parsers and `generate-bpf-delegate-configs.py` outputs.
  - Library linkage strategy: `libcore_static` + `libcore` shared wrapper; executor links shared or static based on `link-executor-shared`.
  - Install artifacts/symlinks: configs/policy files, generator dirs, `/sbin/init -> ../lib/systemd/systemd`.
- **Dependencies**:
  - External deps include audit, bpf, cryptsetup, mount, seccomp, selinux, pam (executor), plus shared/base/systemd internal libs.
- **Integration role**:
  - Defines what lands in core runtime and how features are toggled at compile-time.
  - Controls generated code inputs that affect parser/config behavior in runtime.
- **Risks / sharp edges**:
  - Mis-set feature flags can silently alter security/runtime behavior (BPF/SELinux paths).
  - Generated-source pipeline failures (jinja2/gperf/awk/python) can break builds in non-obvious ways.
  - Shared vs static executor linkage changes runtime dependency surface and upgrade behavior.
- **Study notes**:
  - When investigating runtime behavior, confirm corresponding build flags and generated artifacts.
  - For portability/debugging, check the fallback paths around BPF and namespace-related features against this build config.

