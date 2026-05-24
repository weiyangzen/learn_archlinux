# Research: sources/base-system/systemd/src/udev/udevadm-control.c

Source group: `group-008869-4a0b764e1a90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/udev/udev-rules.c`
- **Purpose:** Core udev rules engine: parse `.rules` files into internal tokens/lines/files, validate/style-check, and apply matching/assignment actions to `UdevEvent`.
- **Important symbols/configuration:** `UdevRuleOperatorType`, `UdevRuleMatchType`, `UdevRuleTokenType`, `UdevRuleLineType`; structs `UdevRuleToken/UdevRuleLine/UdevRuleFile/UdevRules`; `resolve_name_timing` (`never|late|early`); `RULES_DIRS`.
- **Dependencies:** Heavy coupling to `sd_device`, user/group lookup (`userdb/groupdb`), command execution (`udev_event_spawn`), builtins, sysctl, config-file discovery/stat tracking, and event/log/trace helpers.
- **Integration role:** Entry points `udev_rules_load()`, `udev_rules_parse_file()`, `udev_rules_apply_to_event()`, `udev_rules_apply_static_dev_perms()`, `udev_rules_should_reload()`. This file is the policy interpreter between raw kernel device events and resulting properties/nodes/links/run-queue.
- **Risks:** Rule side effects can execute programs and write sysfs/sysctl; substitution truncation changes behavior; ordering/final-assign (`:=`) semantics are subtle; parent-token matching + `GOTO/LABEL` can create hard-to-debug control flow; test mode vs destructive mode differs for writes.
- **Study notes:** Trace parse flow `parse_line()` → `parse_token()` → `rule_line_add_token()` → `sort_tokens()`; execution flow `udev_rules_apply_to_event()` → `udev_rule_apply_line_to_event()` → `udev_rule_apply_token_to_event()`; focus on `TOKEN_A_*` mutation semantics and cached user/group resolution.

## `sources/base-system/systemd/src/udev/udev-rules.h`
- **Purpose:** Public interface for rules parsing/loading/application and reload checks.
- **Important symbols/configuration:** API exports for parse/load/free/apply/static-perms; cleanup macro `udev_rules_free_and_replace`; string-table lookup declaration for `ResolveNameTiming`.
- **Dependencies:** Depends on forward declarations and `udev-def.h` types.
- **Integration role:** Consumed by worker/event paths and tools that need rule verification/loading.
- **Risks:** Minimal; correctness depends on callers respecting object lifetime and event-mode expectations.
- **Study notes:** Treat as contract surface; implementation details remain in `udev-rules.c`.

## `sources/base-system/systemd/src/udev/udev-spawn.c`
- **Purpose:** Spawn helper for external programs/builtins integration in rule processing (`PROGRAM`, `IMPORT{program}`, `RUN+=` commands).
- **Important symbols/configuration:** `Spawn` state object; event callbacks `on_spawn_io`, `on_spawn_timeout(_warning)`, `on_spawn_exit`; main APIs `udev_event_spawn()` and `udev_event_execute_run()`.
- **Dependencies:** `sd-event`, `pidref`, exec/pin helpers (`pin_callout_binary`, `fexecve_or_execve`), device property environment export, worker timeout config.
- **Integration role:** Called from rules engine and post-rule run-queue executor; enforces timeout budgeting relative to event age.
- **Risks:** Command output truncation and parsing assumptions; non-absolute command rewriting to `UDEVLIBEXECDIR`; timeout race/kill behavior can alter rule outcomes; execution skipped in some test modes.
- **Study notes:** Verify return-value convention (`0` success, `>0` child failure, `<0` framework error); follow how result buffers and truncation flags propagate to `IMPORT`/`PROGRAM` logic.

## `sources/base-system/systemd/src/udev/udev-spawn.h`
- **Purpose:** Spawn API declarations and small shared constants/utilities.
- **Important symbols/configuration:** `READ_END/WRITE_END`, `udev_event_spawn()`, `udev_event_execute_run()`, `udev_warn_timeout()` (warn at ~1/3 timeout).
- **Dependencies:** `udev-forward.h` for core types.
- **Integration role:** Shared by rules/worker code paths invoking command execution.
- **Risks:** None beyond caller misuse of buffer sizing.
- **Study notes:** `udev_warn_timeout()` is part of operator visibility (early warning before hard timeout).

## `sources/base-system/systemd/src/udev/udev-trace.h`
- **Purpose:** SystemTap/DTrace-style instrumentation wrapper for udev device lifecycle events.
- **Important symbols/configuration:** `DEVICE_TRACE_POINT(name, dev, ...)`; conditional compile on `HAVE_SYS_SDT_H`.
- **Dependencies:** `sys/sdt.h`, `sd_device_*` getters, `device_action_to_string`.
- **Integration role:** Injects low-overhead trace probes from rules/spawn/worker/watch paths without affecting behavior when disabled.
- **Risks:** None functionally; probe argument expectations must stay consistent across producers/consumers.
- **Study notes:** Default probe args are action/sysname/syspath/subsystem plus custom extras.

## `sources/base-system/systemd/src/udev/udev-varlink.c`
- **Purpose:** Varlink RPC server/client glue for runtime udevd control (reload, log level, trace, queue control, exit, env updates).
- **Important symbols/configuration:** Socket path `/run/udev/io.systemd.Udev`; method handlers `vl_method_*`; server setup `manager_start_varlink_server()`; client connector `udev_varlink_connect()`.
- **Dependencies:** `sd-varlink`, generated interfaces (`varlink-io.systemd.*`), manager control functions.
- **Integration role:** Modern control plane used by `udevadm control` (with fallback to legacy control socket in caller code).
- **Risks:** Runtime state mutation via RPC; method ordering/priority in event loop affects perceived responsiveness; weak auth model is “root-only socket” rather than per-method checks.
- **Study notes:** Inspect `manager_*` implementations for actual side effects and persistence semantics.

## `sources/base-system/systemd/src/udev/udev-varlink.h`
- **Purpose:** Varlink control-plane API surface.
- **Important symbols/configuration:** `manager_start_varlink_server()`, `udev_varlink_connect()`.
- **Dependencies:** `udev-forward.h`.
- **Integration role:** Imported by daemon startup and `udevadm control`.
- **Risks:** Minimal header-level risk.
- **Study notes:** Main behavior is in `.c`; this is a thin boundary.

## `sources/base-system/systemd/src/udev/udev-watch.c`
- **Purpose:** Inotify watch lifecycle for device nodes, persisted across daemon restarts via `/run/udev/watch` symlink mapping.
- **Important symbols/configuration:** Two-way symlink scheme (`device-id -> wd` and `wd -> device-id`), handlers `on_inotify`, `manager_process_inotify`, restore/dump helpers, worker handshake `udev_watch_begin/end`.
- **Dependencies:** `inotify`, `sd-event`, device-id APIs, manager queue APIs, synthetic change triggering, partition reread helpers.
- **Integration role:** Detects userspace writes/close events on device nodes and synthesizes follow-up change processing; cooperates with manager event queue and worker notifications.
- **Risks:** Symlink-chain consistency/races, stale watch handles, noisy/broken state after crashes, synthetic-event backlog capped (drops oldest UUIDs).
- **Study notes:** Follow clear/add/remove sequence carefully (`udev_watch_clear*`, `manager_add_watch`, `manager_remove_watch`) to understand race mitigation.

## `sources/base-system/systemd/src/udev/udev-watch.h`
- **Purpose:** Watch/inotify API for manager and worker modules.
- **Important symbols/configuration:** init/start inotify, add/remove watch, begin/end watch handshake, dump diagnostics.
- **Dependencies:** forward udev manager/worker types.
- **Integration role:** Cross-module contract between event manager and per-event worker.
- **Risks:** Caller ordering mistakes can leak stale watches.
- **Study notes:** Use in tandem with worker lifecycle (`udev_watch_end` before processing, `udev_watch_begin` after).

## `sources/base-system/systemd/src/udev/udev-worker.c`
- **Purpose:** Per-worker event processing pipeline for incoming device events.
- **Important symbols/configuration:** `UdevWorker` lifecycle (`udev_worker_done`, `udev_worker_main`), block-device lock strategy (`worker_lock_whole_disk`), optional read-only marking, core processing `worker_process_device`.
- **Dependencies:** rules engine, spawn/run execution, monitor/netlink, watch handshake, db updates, sd_notify protocol.
- **Integration role:** Executes the end-to-end flow: lock/guard → rules apply → RUN execution → watch restore → db update → broadcast to listeners → notify manager.
- **Risks:** Lock contention causes requeue (`TRY_AGAIN`); failures still broadcast partially processed events; runtime log level can be modified by rules and must be reset.
- **Study notes:** `udev_get_whole_disk()` exclusion rules (`dm-`, `md`, `drbd`) and `blockdev_read_only` behavior are policy-critical.

## `sources/base-system/systemd/src/udev/udev-worker.h`
- **Purpose:** Worker struct and public entry points/constants.
- **Important symbols/configuration:** `UdevWorker` fields (`event`, `rtnl`, `monitor`, `properties`, `rules`, `config`, `manager_pid`), timeout constants.
- **Dependencies:** config/forward headers.
- **Integration role:** Shared definition used by manager/worker/spawn/rules interactions.
- **Risks:** Struct evolution impacts multiple modules; timeout constants influence kill behavior.
- **Study notes:** `DEFAULT_WORKER_TIMEOUT_USEC` feeds spawn timeout budgeting.

## `sources/base-system/systemd/src/udev/udev.conf`
- **Purpose:** Default udev daemon config template.
- **Important symbols/configuration:** commented keys `udev_log`, `children_max`, `exec_delay`, `event_timeout`, `timeout_signal`, `resolve_names`.
- **Dependencies:** parsed elsewhere (`udev-config` path, not shown here).
- **Integration role:** Operator-tunable runtime behavior for worker count, execution latency, timeouts, and name resolution timing.
- **Risks:** Misconfiguration can stall event processing or change rule semantics (`resolve_names`).
- **Study notes:** Initrd caveat is explicit: config changes may require rebuilding initrd.

## `sources/base-system/systemd/src/udev/udev.pc.in`
- **Purpose:** pkg-config metadata template for `udev`.
- **Important symbols/configuration:** `Name`, `Description`, `Version`, `udev_dir={{UDEVLIBEXECDIR}}`, `udevdir` alias.
- **Dependencies:** build-time template substitution.
- **Integration role:** Consumers discover udev helper directory via pkg-config.
- **Risks:** Wrong path substitution breaks external integrations expecting helpers in `udevdir`.
- **Study notes:** Minimal runtime impact; build/distribution relevance only.

## `sources/base-system/systemd/src/udev/udevadm-cat.c`
- **Purpose:** `udevadm cat` subcommand to show rules files or `udev.conf`.
- **Important symbols/configuration:** args `--root`, `--tldr`, `--config`; `search_rules_files()` + `cat_files_full()`.
- **Dependencies:** option parser/help framework, conf-file utilities.
- **Integration role:** Read-only troubleshooting tool for effective configuration visibility.
- **Risks:** Low; argument combination guard (`--config` with FILEs rejected).
- **Study notes:** Rule files are treated as plain file list (no drop-in semantics for a single rule file).

## `sources/base-system/systemd/src/udev/udevadm-control.c`
- **Purpose:** `udevadm control` command path for runtime daemon control and optional credential ingestion.
- **Important symbols/configuration:** command flags (`--reload`, `--log-level`, queue start/stop, `--trace`, `--revert`, `--env`, `--children-max`, `--ping`, `--exit`, `--timeout`, `--load-credentials`).
- **Dependencies:** varlink client, legacy `udev-ctrl` fallback, credential pickup, json builders.
- **Integration role:** Control-plane client; prefers varlink, falls back when unavailable/disconnected.
- **Risks:** Multiple state-changing commands can be combined in one invocation; behavior differs if running in chroot (no-op); fallback path may have feature differences vs varlink.
- **Study notes:** `arg_has_control_commands()` gates validation; execution order in `send_control_commands()` matters for observable behavior.

## `sources/base-system/systemd/src/udev/udevadm-hwdb.c`
- **Purpose:** Deprecated compatibility wrapper for hwdb update/query.
- **Important symbols/configuration:** `--update`, `--strict`, `--usr`, `--test`, `--root`; deprecation notice to use `systemd-hwdb`.
- **Dependencies:** `hwdb-util` functions (`hwdb_update`, `hwdb_query`, `hwdb_bypass`).
- **Integration role:** Legacy user interface retained for backward compatibility.
- **Risks:** Operational confusion from deprecated path; strict mode can turn parser warnings into failures.
- **Study notes:** Requires either `--update` or `--test`; `--update` may be bypassed depending on environment/policy.

