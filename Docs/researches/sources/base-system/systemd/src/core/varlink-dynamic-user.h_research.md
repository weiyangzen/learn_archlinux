# Research: sources/base-system/systemd/src/core/varlink-dynamic-user.h

Source group: `group-008622-a6b12a1309c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/core/unit.h`
- **Purpose:** Central core-unit contract in PID1: defines `Unit` object layout, lifecycle APIs, dependency machinery, and unit-type vtable interface (`UnitVTable`).
- **Important symbols/config:** `Unit`, `UnitVTable`, `ActivationDetails`/`ActivationDetailsVTable`, `UnitDependencyMask`, queue flags/fields, helper macros (`UNIT_FOREACH_DEPENDENCY*`, `log_unit_*`, `UNIT_HAS_*_CONTEXT`), enums (`OOMPolicy`, `CollectMode`, `KillOperation`, etc.).
- **Dependencies/integration role:** Pulls in manager/job/exec/cgroup/kill/logging types and exposes the primary API surface consumed by all unit type implementations (`service`, `socket`, `mount`, etc.) and control paths (DBus/varlink/job engine/GC).
- **Risks:** Very high coupling; bitfield/mask encoding assumptions (`UnitDependencyInfo` packing, queue bits), macro-heavy iteration/restart logic can hide generation-change bugs and hard-to-debug invalidation issues.
- **Study notes:** Trace `unit_add_dependency*` + `dependency_generation` + `UNIT_FOREACH_DEPENDENCY_SAFE`; then map vtable callbacks to concrete unit type files to understand start/stop/reload orchestration.

## `sources/base-system/systemd/src/core/user.conf.in`
- **Purpose:** Template for per-user manager defaults (`systemd --user`) under `[Manager]`.
- **Important symbols/config:** Compile-time-substituted defaults like `{{DEFAULT_USER_TIMEOUT_SEC}}`, `{{STATUS_UNIT_FORMAT_DEFAULT_STR}}`; commented keys document supported manager-level tuning.
- **Dependencies/integration role:** Parsed by manager config loading; influences defaults later surfaced in manager/runtime APIs.
- **Risks:** Mis-tuned defaults (timeouts, rate limits, resource limits) affect all user units; template substitution values are build-time sensitive.
- **Study notes:** Compare with `systemd-user.conf(5)` and manager default fields used in varlink manager context serialization.

## `sources/base-system/systemd/src/core/varlink-automount.c`
- **Purpose:** Serialize automount unit context/runtime to JSON for varlink.
- **Important symbols/config:** `automount_context_build_json`, `automount_runtime_build_json`; fields like `Where`, `ExtraOptions`, `TimeoutIdleUSec`, runtime `Result`.
- **Dependencies/integration role:** Consumed by varlink unit-description endpoints; mirrors automount state from `Automount` object.
- **Risks:** Schema drift if `Automount` gains fields but serializer is not updated.
- **Study notes:** Cross-check with automount DBus properties for parity.

## `sources/base-system/systemd/src/core/varlink-automount.h`
- **Purpose:** Declarations for automount varlink JSON builders.
- **Important symbols/config:** Two exported builder functions.
- **Dependencies/integration role:** Included by varlink unit aggregation code.
- **Risks:** Minimal; interface mismatch if function signatures change.
- **Study notes:** Track where these builders are registered in unit varlink dispatch.

## `sources/base-system/systemd/src/core/varlink-cgroup.c`
- **Purpose:** Large serializer layer for cgroup **context** (configured policy) and **runtime** (live counters/effective limits).
- **Important symbols/config:** `unit_cgroup_context_build_json`, `unit_cgroup_runtime_build_json`, many helpers (`tasks_max_build_json`, IO/IP/BPF/device/controller builders, effective limit/cpu/memory counter fetchers).
- **Dependencies/integration role:** Bridges `Unit` + `CGroupContext/CGroupRuntime` + cgroup metric getters into varlink schema.
- **Risks:** High complexity and many nullable/fallback paths (`-ENODATA`, `UINT64_MAX`, empty arrays). Naming-based dispatch (`name`→metric enum) must stay aligned with property keys.
- **Study notes:** Focus on context/runtime split principle comment; then verify each callback’s “empty means omitted” behavior.

## `sources/base-system/systemd/src/core/varlink-cgroup.h`
- **Purpose:** Public declarations for cgroup varlink serializers.
- **Important symbols/config:** `unit_cgroup_context_build_json`, `unit_cgroup_runtime_build_json`.
- **Dependencies/integration role:** Shared by varlink unit serialization assembly.
- **Risks:** Low; mainly ABI consistency.
- **Study notes:** Keep header synced when adding new cgroup serialization entrypoints.

## `sources/base-system/systemd/src/core/varlink-common.c`
- **Purpose:** Shared varlink JSON and error-mapping helpers used across multiple unit/manager serializers.
- **Important symbols/config:** bus→varlink error map, `varlink_reply_bus_error`, rlimit/cpuset serializers, exec command + exec status list serializers (including positional alignment with null placeholders).
- **Dependencies/integration role:** Common substrate imported by `varlink-service`, `varlink-mount`, `varlink-manager`, etc.
- **Risks:** Error translation incompleteness can leak generic errno; exec status alignment logic must remain stable for clients expecting index parity.
- **Study notes:** Understand null-vs-empty semantics in builders; these strongly affect client decoding.

## `sources/base-system/systemd/src/core/varlink-common.h`
- **Purpose:** Declarations for shared varlink helpers.
- **Important symbols/config:** JSON builders for rlimits/cpuset/exec commands/status and error reply helpers.
- **Dependencies/integration role:** Central include for varlink feature modules.
- **Risks:** Low; signature drift impacts many files.
- **Study notes:** Use as quick index of reusable varlink builder primitives.

## `sources/base-system/systemd/src/core/varlink-dynamic-user.c`
- **Purpose:** Implements varlink methods for dynamic user/group record lookups.
- **Important symbols/config:** `LookupParameters`, `vl_method_get_user_record`, `vl_method_get_group_record`, `vl_method_get_memberships`; sentinel error usage (`NoRecordFound`), strict `service == io.systemd.DynamicUser`.
- **Dependencies/integration role:** Connects varlink userdb protocol to manager’s `dynamic_users` map and `dynamic_user_lookup_*`.
- **Risks:** Conflicting lookup parameters path returns explicit conflict error; iteration over not-yet-realized users (`-EAGAIN`) can surprise clients.
- **Study notes:** Pay attention to multi-record streaming path (no name/uid filter) and sentinel behavior.

## `sources/base-system/systemd/src/core/varlink-dynamic-user.h`
- **Purpose:** Declarations for dynamic-user varlink methods.
- **Important symbols/config:** Three method handlers.
- **Dependencies/integration role:** Hooked into varlink interface registration.
- **Risks:** Minimal.
- **Study notes:** Pair with method table wiring to see request routing.

## `sources/base-system/systemd/src/core/varlink-execute.c`
- **Purpose:** Comprehensive serializer for `ExecContext` into varlink JSON.
- **Important symbols/config:** `unit_exec_context_build_json` plus many specialized helpers (working dir, image/mount options, capabilities, secure bits, rlimit fallback to manager defaults, sandbox/ns/syscall/env/logging/credentials fields).
- **Dependencies/integration role:** Converts execution policy for any unit type with exec context (not just services) into structured varlink representation.
- **Risks:** Very large surface; easy schema drift and inconsistent omission rules. Some fields derive “effective” values, not raw config, which may differ from DBus expectations.
- **Study notes:** Start by grouping by comment blocks (Paths, Identity, Capabilities, Sandboxing, etc.); compare with `ExecContext` definition to find unmapped fields.

## `sources/base-system/systemd/src/core/varlink-execute.h`
- **Purpose:** Declaration for exec-context varlink serializer.
- **Important symbols/config:** `unit_exec_context_build_json`.
- **Dependencies/integration role:** Imported by varlink unit-description code.
- **Risks:** Low.
- **Study notes:** Keep with `shared-forward.h` include rationale (type visibility).

## `sources/base-system/systemd/src/core/varlink-job.c`
- **Purpose:** Varlink job API implementation: list, cancel, clear-all jobs, plus job JSON serialization.
- **Important symbols/config:** `job_build_json`, `vl_method_list_jobs`, `vl_method_cancel_job`, `vl_method_clear_all_jobs`, `lookup_job_by_parameters`; SELinux + polkit gates.
- **Dependencies/integration role:** Exposes job engine state/control over varlink with permission checks.
- **Risks:** Parameter mismatch (`id` + `unit` pointing to different jobs) intentionally returns no-such-job; streaming list requires `MORE` flag.
- **Study notes:** Follow auth flow order: dispatch → SELinux → polkit → mutate; useful for auditing privileged endpoints.

## `sources/base-system/systemd/src/core/varlink-job.h`
- **Purpose:** Job varlink API declarations and custom error ID constant.
- **Important symbols/config:** `VARLINK_ERROR_JOB_NO_SUCH_JOB`.
- **Dependencies/integration role:** Shared by varlink registry and callers expecting stable error IDs.
- **Risks:** Error ID changes are protocol-breaking.
- **Study notes:** Treat constants as part of external varlink contract.

## `sources/base-system/systemd/src/core/varlink-kill.c`
- **Purpose:** Serialize `KillContext` to varlink JSON.
- **Important symbols/config:** `unit_kill_context_build_json`; includes kill mode/signals (`KillSignal`, `FinalKillSignal`, `WatchdogSignal`, etc.).
- **Dependencies/integration role:** Used when describing unit context for types with kill settings.
- **Risks:** Signal-string conversion dependencies must handle platform signal names consistently.
- **Study notes:** Compare with `kill.[ch]` defaults (`restart_kill_signal(c)` fallback behavior).

## `sources/base-system/systemd/src/core/varlink-kill.h`
- **Purpose:** Declaration for kill-context serializer.
- **Important symbols/config:** `unit_kill_context_build_json`.
- **Dependencies/integration role:** Imported by composite unit serializer.
- **Risks:** Minimal.
- **Study notes:** Simple API shim.

## `sources/base-system/systemd/src/core/varlink-manager.c`
- **Purpose:** Varlink manager-level API: describe manager, reload/reexec, enqueue marked jobs, and power-state objectives.
- **Important symbols/config:** `manager_context_build_json`, `manager_runtime_build_json`, `vl_method_describe_manager`, `vl_method_reload_manager`, `vl_method_reexecute_manager`, `vl_method_enqueue_marked_jobs_manager`, `manager_do_set_objective`.
- **Dependencies/integration role:** Front-door control/status surface for PID1 manager over varlink, with SELinux/polkit/privileged-peer checks.
- **Risks:** Objective-setting methods are security-sensitive; rate-limit checks occur post-auth by design. Enqueue-marked-jobs can partially fail and stream per-unit errors.
- **Study notes:** Track deferred reply behavior for reload (`pending_reload_message_vl`) vs reexec (no immediate reply).

## `sources/base-system/systemd/src/core/varlink-manager.h`
- **Purpose:** Declarations for manager varlink methods and rate-limit error ID.
- **Important symbols/config:** `VARLINK_ERROR_MANAGER_RATE_LIMIT_REACHED`.
- **Dependencies/integration role:** Interface contract for manager varlink service.
- **Risks:** Protocol compatibility if method/error signatures change.
- **Study notes:** Map each declaration to SELinux permission string used in implementation.

## `sources/base-system/systemd/src/core/varlink-metrics.c`
- **Purpose:** Exposes manager/unit metrics via varlink using metric family table.
- **Important symbols/config:** `metric_family_table`, per-family generators (`UnitsTotal`, `UnitActiveState`, `ReloadCount`, etc.), wrappers `vl_method_describe_metrics`/`vl_method_list_metrics`.
- **Dependencies/integration role:** Bridges manager/unit internal counters/timestamps/states into generic metrics framework.
- **Risks:** Alias filtering (`key != unit->id`) is critical to avoid double counting; some counters are recomputed iteratively (cost scales with unit count).
- **Study notes:** Metric names are sorted alphabetically and prefixed by `io.systemd.Manager.`; useful anchor for client integrations.

## `sources/base-system/systemd/src/core/varlink-metrics.h`
- **Purpose:** Metrics varlink declarations and namespace prefix constant.
- **Important symbols/config:** `METRIC_IO_SYSTEMD_MANAGER_PREFIX`.
- **Dependencies/integration role:** Shared by metrics producers/consumers.
- **Risks:** Prefix changes break consumer queries.
- **Study notes:** Treat as schema namespace definition.

## `sources/base-system/systemd/src/core/varlink-mount.c`
- **Purpose:** Serialize mount unit context/runtime.
- **Important symbols/config:** `mount_context_build_json`, `mount_runtime_build_json`; escaped `What/Where/Options`, timeout and exec hooks, runtime result + control pid + UID/GID refs.
- **Dependencies/integration role:** Maps `Mount` internals to varlink unit view.
- **Risks:** Escaping helpers allocate and may fail; context uses transformed values (escaped/fstype getters), not raw fields.
- **Study notes:** Check parity with `.mount` unit directives and mount runtime state transitions.

## `sources/base-system/systemd/src/core/varlink-mount.h`
- **Purpose:** Mount serializer declarations.
- **Important symbols/config:** context/runtime builder prototypes.
- **Dependencies/integration role:** Included by varlink unit aggregator.
- **Risks:** Low.
- **Study notes:** Simple interface-only header.

## `sources/base-system/systemd/src/core/varlink-path.c`
- **Purpose:** Serialize path unit config/runtime.
- **Important symbols/config:** `path_specs_build_json`, `path_context_build_json`, `path_runtime_build_json`; includes watched path specs, trigger unit ID, trigger limit, result.
- **Dependencies/integration role:** Uses `UNIT_TRIGGER` dependency helper to expose linked triggered unit.
- **Risks:** Missing trigger dependency yields omitted `Unit`; clients must handle null.
- **Study notes:** Relationship between path specs and trigger throttling (`TriggerLimit`) is key behavior.

## `sources/base-system/systemd/src/core/varlink-path.h`
- **Purpose:** Path serializer declarations.
- **Important symbols/config:** context/runtime builder prototypes.
- **Dependencies/integration role:** Interface include for varlink unit description code.
- **Risks:** Minimal.
- **Study notes:** No logic; contract only.

## `sources/base-system/systemd/src/core/varlink-scope.c`
- **Purpose:** Serialize scope unit context/runtime.
- **Important symbols/config:** `scope_context_build_json`, `scope_runtime_build_json`; OOM policy, runtime limits, stop timeout, result.
- **Dependencies/integration role:** Exposes scope-specific knobs in unit varlink schema.
- **Risks:** Limited field set; if scope gains new configurable state, serializer may lag.
- **Study notes:** Good compact example of context/runtime separation.

## `sources/base-system/systemd/src/core/varlink-scope.h`
- **Purpose:** Scope serializer declarations.
- **Important symbols/config:** two builder prototypes.
- **Dependencies/integration role:** Imported by varlink unit composition.
- **Risks:** Low.
- **Study notes:** Interface only.

## `sources/base-system/systemd/src/core/varlink-service.c`
- **Purpose:** Serialize service unit context/runtime, including exec pipelines and status.
- **Important symbols/config:** `service_context_build_json`, `service_runtime_build_json`; helpers for exit-status sets, open files, extra FD names, refresh flags; runtime exec status arrays.
- **Dependencies/integration role:** Primary varlink projection for most common unit type (`Service`), reusing common exec serializers.
- **Risks:** Rich schema means high drift risk; runtime command-status arrays rely on positional alignment with command arrays.
- **Study notes:** Distinguish static policy (`Restart`, `Type`, `ExecStart`) from runtime outcomes (`Result`, `StatusErrno`, `Exec*Status`).

## `sources/base-system/systemd/src/core/varlink-service.h`
- **Purpose:** Service serializer declarations.
- **Important symbols/config:** context/runtime prototypes.
- **Dependencies/integration role:** Used by varlink unit API module.
- **Risks:** Minimal.
- **Study notes:** Contract header.

## `sources/base-system/systemd/src/core/varlink-socket.c`
- **Purpose:** Serialize socket unit context/runtime with extensive socket/network options.
- **Important symbols/config:** `socket_listen_build_json`, `socket_context_build_json`, `socket_runtime_build_json`; listen endpoints, protocol/bind/user/mode limits, trigger/poll rate limits, runtime counters/results.
- **Dependencies/integration role:** Converts `Socket` unit configuration + live stats to varlink format.
- **Risks:** Very broad option surface; platform-dependent socket behaviors and defaults may complicate client interpretation.
- **Study notes:** `Listen` entries are normalized to `{type,address}` via `socket_port_to_address()`.

## `sources/base-system/systemd/src/core/varlink-socket.h`
- **Purpose:** Socket serializer declarations.
- **Important symbols/config:** context/runtime prototypes.
- **Dependencies/integration role:** Included where socket varlink data is assembled.
- **Risks:** Low.
- **Study notes:** Interface-only.

## `sources/base-system/systemd/src/core/varlink-swap.c`
- **Purpose:** Serialize swap unit context/runtime.
- **Important symbols/config:** `swap_context_build_json`, `swap_runtime_build_json`; `What`, priority/options, timeout, activate/deactivate exec, runtime result/control PID/UID/GID.
- **Dependencies/integration role:** Exposes swap unit view in varlink APIs.
- **Risks:** Priority/options come from helper getters; behavior depends on parsing/normalization there.
- **Study notes:** Similar shape to mount serializer, but smaller command set.

## `sources/base-system/systemd/src/core/varlink-swap.h`
- **Purpose:** Swap serializer declarations.
- **Important symbols/config:** context/runtime prototypes.
- **Dependencies/integration role:** Used by varlink unit dispatch composition.
- **Risks:** Minimal.
- **Study notes:** Contract only.

## `sources/base-system/systemd/src/core/varlink-timer.c`
- **Purpose:** Serialize timer unit context/runtime, including calendar/monotonic timer specs.
- **Important symbols/config:** `timers_build_json`, `timer_context_build_json`, `timer_runtime_build_json`; timer bases + calendar/usec values, trigger unit, accuracy/randomization flags, next elapse + last trigger timestamps.
- **Dependencies/integration role:** Uses `UNIT_TRIGGER` to expose linked activation target and timer scheduling internals.
- **Risks:** Calendar string conversion failures propagate; mixed base types require clients to branch on fields.
- **Study notes:** The `Timers` array uses heterogeneous objects (`calendar` vs `usec`) keyed by `base`.

## `sources/base-system/systemd/src/core/varlink-timer.h`
- **Purpose:** Timer serializer declarations.
- **Important symbols/config:** context/runtime prototypes.
- **Dependencies/integration role:** Included by varlink unit-level API modules.
- **Risks:** Low.
- **Study notes:** Interface-only header.

