# Research: sources/base-system/systemd/src/systemctl/systemctl-service-watchdogs.c

Source group: `group-008842-404d76554788`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/systemctl/fuzz-systemctl-parse-argv.c`
- **Purpose:** LibFuzzer harness for `systemctl` argument parser/dispatcher.
- **Important symbols/config:** `LLVMFuzzerTestOneInput`, `_alias_(verb_noop)` stubs for many verbs, `arg_pager_flags = PAGER_DISABLE`, size guards (`16 KiB`, `argv <= 1024`), global reset `arg_transport = BUS_TRANSPORT_LOCAL`.
- **Dependencies:** `strv_parse_nulstr`, `systemctl_dispatch_parse_argv`, bus cleanup (`release_busses`), SELinux cleanup, `static_destruct`.
- **Integration role:** Reuses real `systemctl` parser path while isolating side effects (`stdout` redirected unless `SYSTEMD_FUZZ_OUTPUT`).
- **Risks:** Global state leakage across fuzz iterations if new globals are added without reset; heavy parser paths can still timeout if new quadratic behavior appears.
- **Study notes:** Good example of fuzzing a CLI with process-level state cleanup.

## FILE: `sources/base-system/systemd/src/systemctl/meson.build`
- **Purpose:** Build graph for `systemctl` and its argv fuzzer.
- **Important symbols/config:** `systemctl_sources`, `systemctl_extract_sources`, `link-systemctl-shared` option switching static vs shared link targets, `fuzz_template` using object `systemctl`.
- **Dependencies:** Links compression cflags deps (`lz4`, `xz`, `zstd`), symlink install aliases (`halt`, `poweroff`, `reboot`, `shutdown`).
- **Integration role:** Defines which compilation units are part of main executable vs extracted objects.
- **Risks:** Source list drift can silently exclude new verb implementations from binary/fuzz target.
- **Study notes:** Fuzz target intentionally links against same core object set to maximize parser fidelity.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-add-dependency.c`
- **Purpose:** Implements `add-wants` / `add-requires`.
- **Important symbols/config:** `verb_add_dependency`, `unit_name_mangle_with_suffix(...".target")`, `mangle_names`, `dep` mapping by verb, conditional reload via `arg_no_reload`.
- **Dependencies:** Client-side install API (`unit_file_add_dependency`) and D-Bus manager method `AddDependencyUnitFiles`.
- **Integration role:** Bridges CLI semantics to install backend (offline/root/global or live manager).
- **Risks:** Behavior splits by `install_client_side()`; differences between local filesystem edits and manager-side changes are a maintenance hotspot.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-add-dependency.h`
- **Purpose:** Public declaration of `verb_add_dependency`.
- **Important symbols/config:** Single verb prototype with shared-forward types.
- **Dependencies:** Included by dispatcher or registration units.
- **Integration role:** Keeps verb wiring decoupled from implementation file.
- **Risks:** Minimal; interface drift if signature changes.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-cancel-job.c`
- **Purpose:** Implements `cancel` for job IDs.
- **Important symbols/config:** Fallback to `verb_trivial_method` when no args; parses IDs with `safe_atou32`; loops with `RET_GATHER`.
- **Dependencies:** D-Bus `CancelJob` on `bus_systemd_mgr`.
- **Integration role:** CLI validation + per-ID best-effort cancellation.
- **Risks:** First parse error aborts whole command; mixed success returns aggregated negative status.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-cancel-job.h`
- **Purpose:** Declaration for `verb_cancel`.
- **Integration role:** Header-level exposure for dispatch table.
- **Risks:** None beyond prototype consistency.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-clean-or-freeze.c`
- **Purpose:** Implements `clean`, `freeze`, `thaw`.
- **Important symbols/config:** Default `arg_clean_what` (`cache`,`runtime`,`fdstore`), optional waiter (`arg_no_block`), method dispatch by `argv[0]`.
- **Dependencies:** `expand_unit_names`, `bus_wait_for_units_*`, manager methods `CleanUnit`/`FreezeUnit`/`ThawUnit`.
- **Integration role:** Multi-unit action with optional completion waiting and reference tracking (`RefUnit`).
- **Risks:** Mixed success handling is subtle (`ret` keeps first failure); wait path adds extra manager refs and error branches.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-clean-or-freeze.h`
- **Purpose:** Declaration for `verb_clean_or_freeze`.
- **Integration role:** Verb linkage.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-compat-halt.c`
- **Purpose:** Legacy `halt`/`poweroff`/`reboot` compatibility frontend.
- **Important symbols/config:** `halt_parse_argv`, `halt_main`, hidden compat options (`-n`, `-i`, `-h`), `arg_force` semantics.
- **Dependencies:** Logind helpers (`logind_reboot`, inhibitor checks), low-level fallback `halt_now`, utmp/wtmp logic.
- **Integration role:** Preserves SysV-style CLI while routing to modern systemctl/logind paths.
- **Risks:** Dual-path behavior (logind first, fallback later) can create edge-case differences; compat interface intentionally constrained.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-compat-halt.h`
- **Purpose:** Declares `halt_parse_argv`, `halt_main`.
- **Integration role:** Entry points used by main dispatch.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-compat-shutdown.c`
- **Purpose:** Legacy `shutdown` argument parser.
- **Important symbols/config:** `parse_shutdown_time_spec` (supports `now`, `+minutes`, `HH:MM` with DST-safe rescheduling), action flags (`-H/-P/-r/-c/--show`), wall message capture.
- **Dependencies:** time utilities (`localtime_or_gmtime_usec`, `mktime_or_timegm_usec`), action globals.
- **Integration role:** Produces normalized global state (`arg_action`, `arg_when`, `arg_wall`) consumed elsewhere.
- **Risks:** Time parsing around DST transitions is complex; parser semantics rely on global mutable args.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-compat-shutdown.h`
- **Purpose:** Declaration for `shutdown_parse_argv`.
- **Integration role:** Shared parse entry for compatibility binary mode.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-daemon-reload.c`
- **Purpose:** Implements daemon reload/reexec verbs and helper.
- **Important symbols/config:** `daemon_reload(action, graceful)`, method mapping (`Reload`/`Reexecute`), long timeout `DAEMON_RELOAD_TIMEOUT_SEC`, reexec special-case disconnect handling.
- **Dependencies:** D-Bus manager calls, bus error formatting.
- **Integration role:** Reused by many verbs after unit file mutations.
- **Risks:** Return-value contract (`1` on success) differs from many verbs (`0`), so callers must normalize carefully.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-daemon-reload.h`
- **Purpose:** Declarations for reload helper + verb.
- **Integration role:** Common helper API across systemctl modules.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-edit.c`
- **Purpose:** Implements `cat` and `edit` unit file workflows.
- **Important symbols/config:** `verb_cat`, `verb_edit`, path discovery helpers (`unit_find_paths`, `find_paths_to_edit`), drop-in naming (`arg_drop_in`, `.d/override.conf`), `arg_full` vs drop-in edit logic.
- **Dependencies:** Lookup paths, editor/install helpers (`do_edit_files_and_install`), bus name expansion, optional daemon reload.
- **Integration role:** Main UX path for interactive/unit-file editing, both live and client-side modes.
- **Risks:** Many mode combinations (`--stdin`, `--full`, `--force`, runtime/global/root) with distinct behavior; careful around alias/template-instance propagation.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-edit.h`
- **Purpose:** Declarations for `verb_cat` and `verb_edit`.
- **Integration role:** Verb export.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-enable.c`
- **Purpose:** Implements `enable/disable/reenable/link/preset/mask/unmask/revert` plus `--now`.
- **Important symbols/config:** Path/name normalization helpers; dynamic D-Bus method selection; carries-install-info warnings; scope checks for `--now`.
- **Dependencies:** Install APIs (client-side), manager D-Bus methods (server-side), `verb_start` for follow-up start/stop.
- **Integration role:** Central unit-file state mutator with both offline and live-manager backends.
- **Risks:** Very high branching complexity; behavior differs by runtime scope, install mode, template handling, and `--now`; easy regression surface.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-enable.h`
- **Purpose:** Declaration for `verb_enable`.
- **Integration role:** Dispatcher binding.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-is-active.c`
- **Purpose:** Implements `is-active` and `is-failed`.
- **Important symbols/config:** Shared checker `check_unit_generic`, LSB exit code mapping, special no-arg `is-failed` manager `SystemState` path.
- **Dependencies:** Unit expansion/state APIs over D-Bus.
- **Integration role:** Status-query verbs with script-friendly exit semantics.
- **Risks:** Exit-code interpretation is subtle; “not-found” handling intentionally differs from simple failure.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-is-active.h`
- **Purpose:** Declarations for `verb_is_active`, `verb_is_failed`.
- **Integration role:** Verb export.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-is-enabled.c`
- **Purpose:** Implements `is-enabled` with optional `--full` installation target display.
- **Important symbols/config:** Client-side vs bus-mode checks, enabled-state set includes `static/alias/indirect/generated`, not-found tracking.
- **Dependencies:** Install APIs (`unit_file_get_state`, dry-run disable for links), D-Bus (`GetUnitFileState`, `GetUnitFileLinks`).
- **Integration role:** Script-facing enablement introspection.
- **Risks:** Semantic choice of “enabled-like” states can surprise users; two code paths must stay consistent.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-is-enabled.h`
- **Purpose:** Declaration for `verb_is_enabled`.
- **Integration role:** Dispatch linkage.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-is-system-running.c`
- **Purpose:** Implements `is-system-running` with optional wait.
- **Important symbols/config:** Offline detection (`arg_root`, chroot, not booted), `arg_wait` signal match on `StartupFinished`, event loop fallback.
- **Dependencies:** sd-bus + sd-event integration, manager `SystemState` property.
- **Integration role:** High-level readiness probe for system boot state.
- **Risks:** Async wait path adds stateful complexity; fallback to “unknown” on signal/property failures.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-is-system-running.h`
- **Purpose:** Declaration for `verb_is_system_running`.
- **Integration role:** Verb export.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-kill.c`
- **Purpose:** Implements `kill` verb for units/subgroups/queued signals.
- **Important symbols/config:** Mutual exclusion of `--kill-subgroup` and `--kill-value`, `kill_whom` derivation, optional wait (`arg_wait`).
- **Dependencies:** Manager methods `KillUnit`, `KillUnitSubgroup`, `QueueSignalUnit`; unit waiter helpers.
- **Integration role:** Runtime process-signal control on units.
- **Risks:** Mixed per-unit failure aggregation; semantics depend on job mode (`fail` suffix).

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-kill.h`
- **Purpose:** Declaration for `verb_kill`.
- **Integration role:** Verb registration.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-list-dependencies.c`
- **Purpose:** Implements tree/plain dependency listing.
- **Important symbols/config:** Recursive walker `list_dependencies_one`, cycle marker `"..."`, sort preferring non-target before target, tree truncation unless `arg_full`.
- **Dependencies:** Unit dependency/state queries, pager, terminal glyph/color helpers.
- **Integration role:** Human-facing dependency inspection.
- **Risks:** Recursive traversal and cycle handling rely on mutable visited list; filtering by `--type/--state` forces `--plain` behavior.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-list-dependencies.h`
- **Purpose:** Declaration for `verb_list_dependencies`.
- **Integration role:** Dispatcher exposure.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-list-jobs.c`
- **Purpose:** Implements `list-jobs`.
- **Important symbols/config:** `job_info` struct, optional dependency details (`arg_jobs_after`/`arg_jobs_before`), fnmatch filtering.
- **Dependencies:** Manager `ListJobs`, `GetJobAfter`, `GetJobBefore`; table formatting.
- **Integration role:** Displays queued/running jobs with optional graph hints.
- **Risks:** Additional per-job calls for before/after can be costly on large job sets.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-list-jobs.h`
- **Purpose:** Declaration for `verb_list_jobs`.
- **Integration role:** Verb export.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-list-machines.c`
- **Purpose:** Implements `list-machines`.
- **Important symbols/config:** `machine_info_property_map`, host + container collection, per-machine property fetch (`bus_map_all_properties`), sorted host-first.
- **Dependencies:** `sd_get_machine_names`, `sd_bus_open_system_machine`, table output.
- **Integration role:** Cross-machine/systemd manager summary view.
- **Risks:** Per-container bus connections can fail/partial-fill fields; privilege affects completeness.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-list-machines.h`
- **Purpose:** Declares machine listing API and `struct machine_info`.
- **Important symbols/config:** Struct fields for state/version/failed/jobs and property map export.
- **Integration role:** Shared schema for list-machines implementation.
- **Risks:** Struct/map offset coupling must stay synchronized.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-list-unit-files.c`
- **Purpose:** Implements `list-unit-files`.
- **Important symbols/config:** Output filtering by patterns/types/states; server fallback from `ListUnitFilesByPatterns` to legacy `ListUnitFiles`; preset color/status rendering.
- **Dependencies:** Install API (client-side list), manager D-Bus listing, table utilities.
- **Integration role:** Enumerates installed unit file definitions and enablement/preset status.
- **Risks:** Legacy fallback filtering is client-side and can diverge from server-side behavior.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-list-unit-files.h`
- **Purpose:** Declaration for `verb_list_unit_files`.
- **Integration role:** Dispatch API.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-list-units.c`
- **Purpose:** Implements `list-units` and specialized lists: sockets/timers/automounts/paths.
- **Important symbols/config:** Recursive collection across containers (`arg_recursive`), multiple info structs (`SocketInfo`, `TimerInfo`, `AutomountInfo`, `PathInfo`), `calc_next_elapse`.
- **Dependencies:** Core unit list API, numerous D-Bus property reads, table formatter, sorting.
- **Integration role:** Major read-only introspection surface for active runtime units and activation metadata.
- **Risks:** Large/complex file with many data paths; mixed local+container contexts and many per-unit bus calls can affect performance and consistency.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-list-units.h`
- **Purpose:** Declares list verbs and `calc_next_elapse`.
- **Integration role:** Shared API for dispatcher/tests.
- **Risks:** `calc_next_elapse` semantics are time-sensitive and should remain tested if reused elsewhere.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-log-setting.c`
- **Purpose:** Implements log-level/target control verbs for manager and services.
- **Important symbols/config:** `verb_log_setting`, `verb_service_log_setting`, `service_name_to_dbus` via `BusName=` lookup, user hint on missing LogControl1 interface.
- **Dependencies:** Common helper `verb_log_control_common`, D-Bus property retrieval on service unit objects.
- **Integration role:** Connects user commands to `org.freedesktop.LogControl1` interface endpoints.
- **Risks:** Service flow depends on correct `BusName=` and daemon interface support; errors can look like policy/config issues.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-log-setting.h`
- **Purpose:** Declarations for log-setting verbs.
- **Integration role:** Verb API.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-logind.c`
- **Purpose:** Logind-facing operations for reboot/sleep/shutdown scheduling, inhibitors, boot-loader setup options.
- **Important symbols/config:** Feature-gated by `ENABLE_LOGIND`; `logind_reboot` flag composition (`SD_LOGIND_*`), inhibitor checks, schedule/show/cancel shutdown methods.
- **Dependencies:** login1 D-Bus manager, session APIs (`sd_get_sessions`), environment/path checks, global action/options.
- **Integration role:** Privileged action broker and compatibility layer used by main/compat verbs.
- **Risks:** Many policy-dependent branches (polkit, inhibitors, method availability fallbacks); behavior varies by runtime environment and compile options.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-logind.h`
- **Purpose:** Declarations for logind helper surface.
- **Integration role:** Shared contract for main and compat command paths.
- **Risks:** Broad API; changes ripple widely.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-main.c`
- **Purpose:** Top-level `systemctl` program entry logic.
- **Important symbols/config:** `run()`, calls `systemctl_dispatch_parse_argv`, action switch (`ACTION_SYSTEMCTL` vs compat actions), optional image mounting into `arg_root`.
- **Dependencies:** global logging setup, journal browse setup, chroot/proc checks, `halt_main`, logind helpers.
- **Integration role:** Orchestrates parse → environment checks → action dispatch → global bus cleanup.
- **Risks:** Central control flow depends heavily on global `arg_*` state consistency.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-mount.c`
- **Purpose:** Implements `bind` and `mount-image` verbs.
- **Important symbols/config:** `BindMountUnit`, `MountImageUnit`; optional partition options parsing (`partition:mountopts`) with GPT partition designator validation.
- **Dependencies:** manager D-Bus methods, unit name mangling, option parser helper `extract_many_words`.
- **Integration role:** CLI wrapper for dynamic mount unit operations.
- **Risks:** Option string parsing edge cases; mount-image container argument encoding must stay aligned with manager API.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-mount.h`
- **Purpose:** Declarations for mount-related verbs.
- **Integration role:** Dispatch integration.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-preset-all.c`
- **Purpose:** Implements `preset-all`.
- **Important symbols/config:** Optional bypass `SYSTEMD_PRESET`; dual backend (client-side install API vs manager `PresetAllUnitFiles`); optional daemon reload.
- **Dependencies:** install changes dumping, D-Bus call path.
- **Integration role:** Bulk preset application for unit files.
- **Risks:** Partial failures intentionally tolerated in reporting; operator may miss per-unit errors if quiet.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-preset-all.h`
- **Purpose:** Declaration for `verb_preset_all`.
- **Integration role:** Verb export.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-reset-failed.c`
- **Purpose:** Implements `reset-failed`.
- **Important symbols/config:** Trivial-method shortcut when no args; per-unit `ResetFailedUnit`.
- **Dependencies:** bus acquisition, unit name expansion.
- **Integration role:** Clears failed state globally or per expanded unit set.
- **Risks:** Per-unit loop returns first failure while continuing, so partial success possible.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-reset-failed.h`
- **Purpose:** Declaration for `verb_reset_failed`.
- **Integration role:** Dispatch interface.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-service-watchdogs.c`
- **Purpose:** Getter/setter for manager `ServiceWatchdogs` property.
- **Important symbols/config:** argc-based mode (`get` on no arg, `set` on one arg), `parse_boolean`.
- **Dependencies:** D-Bus property get/set helpers.
- **Integration role:** Simple runtime manager knob exposed via CLI.
- **Risks:** Minimal; argument count assumptions strict.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-service-watchdogs.h`
- **Purpose:** Declaration for `verb_service_watchdogs`.
- **Integration role:** Verb export.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-set-default.c`
- **Purpose:** Implements `get-default` and `set-default`.
- **Important symbols/config:** default target retrieval (`determine_default`), warning about kernel cmdline overrides (`systemd.unit`/runlevel), set path uses install API or manager call.
- **Dependencies:** proc cmdline parsing, unit name mangling, daemon reload.
- **Integration role:** Manages system default target with diagnostics on effective override behavior.
- **Risks:** Cmdline parsing helper appears to duplicate key into output (`free_and_strdup_warn(ret, key)`), worth verifying intent for displayed override string.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-set-default.h`
- **Purpose:** Declarations for default-target verbs.
- **Integration role:** Verb dispatch API.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-set-environment.c`
- **Purpose:** Implements `show-environment`, `set-environment`, `unset-environment`, `import-environment`.
- **Important symbols/config:** JSON transform for env array output, shell-safe printing, deprecated import-without-args path importing full `environ` with cleanup callback.
- **Dependencies:** manager `Environment` property and `SetEnvironment`/`UnsetEnvironment` calls; env validation helpers.
- **Integration role:** Manager environment manipulation and inspection.
- **Risks:** Imports may include control characters (explicitly allowed with notice); broad import path can leak unexpected env vars.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-set-environment.h`
- **Purpose:** Declarations for environment verbs.
- **Integration role:** Dispatcher exposure.
- **Risks:** Low.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-set-property.c`
- **Purpose:** Implements `set-property` for units.
- **Important symbols/config:** `set_property_one` builds `SetUnitProperties` call with `(sv)` assignments; unit type derived from name to validate property parsing.
- **Dependencies:** `bus_append_unit_property_assignment_many`, expanded unit names via `expand_unit_names`.
- **Integration role:** Runtime unit property mutation interface.
- **Risks:** Property assignment parser/type coupling is critical; malformed assignments fail per-unit and aggregated via `RET_GATHER`.

## FILE: `sources/base-system/systemd/src/systemctl/systemctl-set-property.h`
- **Purpose:** Declaration for `verb_set_property`.
- **Integration role:** Verb export for dispatcher.
- **Risks:** Low.

