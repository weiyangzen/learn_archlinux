# Research: sources/base-system/systemd/src/udev/udev-manager-ctrl.c

Source group: `group-008868-80f0a019dee5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/udev/udev-config.c`
- **Purpose:** Central config ingestion/merge logic for `systemd-udevd` from `udev.conf`, CLI, kernel cmdline, and runtime control state.
- **Important symbols/config:** `UDEV_CONFIG_INIT`, merge macros (`MERGE_NON_NEGATIVE`, `MERGE_NON_ZERO`, `MERGE_BOOL`), precedence (`udev.conf` < CLI < kernel < control), defaults for `timeout`, `children_max`, `timeout_signal`, `resolve_name_timing`.
- **Dependencies:** config parser, proc-cmdline parsing, logging, serialization helpers, hashmap env store, manager/worker control.
- **Integration role:** Feeds `Manager.config`, handles runtime updates (`manager_set_*`), decides reload impact (`manager_needs_reload`), persists control overrides across restart via fdstore serialization.
- **Risks:** Multiple parsing paths can diverge; `trace` force-upgrades log level to debug; aggressive worker kill on some config changes; environment updates may restart workers frequently.
- **Study notes:** Follow `manager_load()` → `manager_merge_config()` → `manager_adjust_config()`, and compare with `manager_reload_config()`/`manager_revert_config()` behavior.

### `sources/base-system/systemd/src/udev/udev-config.h`
- **Purpose:** Public config struct/API for udev manager config lifecycle.
- **Important symbols/config:** `UdevConfig` fields (`log_level`, `children_max`, timeouts, `trace`, `blockdev_read_only`), `UDEV_CONFIG_INIT`, exported runtime mutators and (de)serialization APIs.
- **Dependencies:** `udev-def.h` for enum types and reload flags.
- **Integration role:** Shared contract between manager, control-plane handlers, and worker setup.
- **Risks:** Sentinel-based defaults (`-1`, invalid enum) require careful merge semantics.
- **Study notes:** Pair with merge logic in `udev-config.c` to understand “unset vs explicit zero/nonzero”.

### `sources/base-system/systemd/src/udev/udev-ctrl.c`
- **Purpose:** Legacy Unix socket control channel (`/run/udev/control`) implementation for command messages to udevd.
- **Important symbols/config:** `UDEV_CTRL_MAGIC`, wire struct `UdevCtrlMessageWire`, event handlers for accept/recv, root credential checks, `_UDEV_CTRL_END_MESSAGES` sync marker.
- **Dependencies:** `sd-event`, Unix sockets, credentials (`SCM_CREDENTIALS`), iovec/cmsg helpers.
- **Integration role:** Server side in manager (`udev_ctrl_start` callback), client side in tooling via `udev_ctrl_send`/`wait`.
- **Risks:** Fixed-size payload (`buf[256]`) truncation risk; protocol version string is sent but not validated on receive; single-connection listen/disable path is subtle.
- **Study notes:** Trace lifecycle: `udev_ctrl_start()` → accept handler → connection handler → callback into manager control dispatch.

### `sources/base-system/systemd/src/udev/udev-ctrl.h`
- **Purpose:** Control message protocol/API declarations.
- **Important symbols/config:** `UdevCtrlMessageType` enum (`SET_LOG_LEVEL`, `RELOAD`, `EXIT`, etc.), `UdevCtrlMessageValue` union, convenience send wrappers.
- **Dependencies:** forward types + `INT_TO_PTR` value passing convention.
- **Integration role:** Shared interface for manager control server and clients.
- **Risks:** Integer payloads tunneled via pointer casts require consistent conventions.
- **Study notes:** Cross-check enum handling completeness in `udev-manager-ctrl.c`.

### `sources/base-system/systemd/src/udev/udev-def.h`
- **Purpose:** Core udev-wide enums and constants.
- **Important symbols/config:** buffer size macros, `EventMode`, `ResolveNameTiming`, `UdevBuiltinCommand`, `UdevReloadFlags` bitmask layout.
- **Dependencies:** build-time feature macros (`HAVE_BLKID`, `HAVE_KMOD`, etc.) alter enum/bit positions.
- **Integration role:** Type glue across config, rules, event execution, reload behavior.
- **Risks:** Conditional enum members can affect bit assignments; consumers must compile with matching feature set.
- **Study notes:** Understand `UdevReloadFlags` mapping to builtin indices and manager reload decisions.

### `sources/base-system/systemd/src/udev/udev-dump.c`
- **Purpose:** Event state/introspection output in text or JSON.
- **Important symbols/config:** `dump_event_json()`, `dump_event()`, cache helpers (`event_cache_written_sysattr/sysctl`), rich fields for node/network/properties/tags/run queue.
- **Dependencies:** `sd-device`, JSON variant APIs, user/group name lookup, hashmaps/ordered hashmaps.
- **Integration role:** Diagnostics for udev test/debug flows and potentially tooling output.
- **Risks:** Large property/tag/run lists may be expensive; output reflects mutable event state and may differ by timing.
- **Study notes:** Compare JSON keys vs text headings to understand intended external observability surface.

### `sources/base-system/systemd/src/udev/udev-dump.h`
- **Purpose:** Public API for event dump/cache write-tracking hooks.
- **Important symbols/config:** `event_cache_written_sysattr`, `event_cache_written_sysctl`, `dump_event`.
- **Dependencies:** `UdevEvent` forward declarations.
- **Integration role:** Called by rule actions that mutate sysfs/sysctl to preserve “what changed” for output.
- **Risks:** None major; simple API layer.
- **Study notes:** Locate callers of cache functions to map mutation provenance.

### `sources/base-system/systemd/src/udev/udev-error.c`
- **Purpose:** Standardized worker-failure annotation and rebroadcast path.
- **Important symbols/config:** property setters (`UDEV_WORKER_FAILED`, errno/signal/exit fields), `device_broadcast_on_error()`.
- **Dependencies:** device property/db/tag APIs, monitor send.
- **Integration role:** Used when worker exits abnormally or processing fails so listeners observe failure metadata.
- **Risks:** Re-broadcast path depends on monitor availability; db/tag cleanup before broadcast changes listener-visible state.
- **Study notes:** Follow from manager worker exit handling in `udev-manager.c`.

### `sources/base-system/systemd/src/udev/udev-error.h`
- **Purpose:** Header for error/property annotation helpers.
- **Important symbols/config:** four exported helper prototypes.
- **Dependencies:** forward udev types.
- **Integration role:** Shared utility between manager and possibly worker-side code.
- **Risks:** Minimal.
- **Study notes:** Check for consistent property naming consumers in rules/tests.

### `sources/base-system/systemd/src/udev/udev-event.c`
- **Purpose:** Per-device event object lifecycle and rule execution pipeline.
- **Important symbols/config:** `UdevEvent` alloc/free, network rename flow (`rename_netif`, `assign_altnames`), `update_devnode`, remove-path handling, `ID_RENAMING`/`ID_PROCESSING` semantics.
- **Dependencies:** sd-device, netlink rename ops, rule engine, node management, db/tag operations.
- **Integration role:** Core worker-side processing path from incoming device event to rule application and state persistence.
- **Risks:** Rename path is complex with revert logic; races around DB visibility are mitigated but still timing-sensitive; destructive vs non-destructive mode branching affects side effects.
- **Study notes:** Read `udev_event_execute_rules()` top-to-bottom, then inspect each helper to understand transaction-like rollback behavior.

### `sources/base-system/systemd/src/udev/udev-event.h`
- **Purpose:** `UdevEvent` structure and primary execution API.
- **Important symbols/config:** mutable fields used by rules (`name`, `altnames`, ownership/mode finals, run/seclabel lists, trace flags), `EVENT_MODE_DESTRUCTIVE()` predicate.
- **Dependencies:** `udev-def.h` enums and forward refs.
- **Integration role:** Data carrier between worker, rules engine, dump, node update.
- **Risks:** Many mutable flags; ordering of rule application and finalization matters.
- **Study notes:** Map each field to writer/reader functions across rules, dump, and event execution.

### `sources/base-system/systemd/src/udev/udev-format.c`
- **Purpose:** Rule format substitution engine (`$env{}`, `%k`, `%c{}` etc.) and validator.
- **Important symbols/config:** substitution map, `get_subst_type()`, `udev_event_subst_format()`, `udev_event_apply_format()`, strict checker `udev_check_format()`, subsystem resolver `udev_resolve_subsys_kernel()`.
- **Dependencies:** sd-device property/sysattr access, string utilities, parse helpers.
- **Integration role:** Expands rule tokens for names, links, RUN commands, property-derived values.
- **Risks:** Substitution truncation handling is explicit but callers must honor it; strict vs non-strict parsing behavior differs; `%c{N+}` parsing complexity can cause subtle rule mistakes.
- **Study notes:** Focus on `FORMAT_SUBST_ATTR/ENV/RESULT` edge cases and whitespace replacement behavior.

### `sources/base-system/systemd/src/udev/udev-format.h`
- **Purpose:** Public interface for format expansion/validation and subsystem-kernel resolver.
- **Important symbols/config:** `UDEV_ALLOWED_CHARS_INPUT`, `udev_event_apply_format`, `udev_check_format`.
- **Dependencies:** `UdevEvent` forward type.
- **Integration role:** Used by rule parser/executor when validating and materializing rule strings.
- **Risks:** Allowed character policy affects sanitization outcome.
- **Study notes:** Keep aligned with replacement behavior in `udev_replace_chars()` call sites.

### `sources/base-system/systemd/src/udev/udev-forward.h`
- **Purpose:** Central forward declarations for udev-internal types.
- **Important symbols/config:** opaque types (`UdevCtrl`, `UdevEvent`, `Manager`, `UdevRules`, etc.).
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Reduces include coupling across many udev modules.
- **Risks:** Minimal; declaration drift if struct names change.
- **Study notes:** Useful map of major udev object model.

### `sources/base-system/systemd/src/udev/udev-manager-ctrl.c`
- **Purpose:** Manager-side dispatcher for control socket messages.
- **Important symbols/config:** `on_ctrl_msg()` switch mapping each `UdevCtrlMessageType` to manager actions; init/start helpers.
- **Dependencies:** manager APIs from config and lifecycle modules, `sd_event` priorities.
- **Integration role:** Bridges incoming control protocol to live daemon mutation (`reload`, queue stop/start, env injection, exit).
- **Risks:** Invalid payloads are ignored with debug logs; `SET_ENV` depends on strict assignment validation.
- **Study notes:** Compare message effects with config reload flags to understand when workers are killed.

### `sources/base-system/systemd/src/udev/udev-manager-ctrl.h`
- **Purpose:** Minimal public declarations for manager control init/start.
- **Important symbols/config:** `manager_init_ctrl`, `manager_start_ctrl`.
- **Dependencies:** manager forward type.
- **Integration role:** Called during manager startup and FD activation path.
- **Risks:** Minimal.
- **Study notes:** Entry points are used in `manager_main()` startup sequence.

### `sources/base-system/systemd/src/udev/udev-manager.c`
- **Purpose:** Main udev daemon orchestration: event queueing, worker lifecycle, reload/exit, serialization, signal/event-loop integration.
- **Important symbols/config:** internal `Event` and `Worker` state machines, queue/blocker logic (`devpath_conflict`, `event_find_blocker`), locked-device requeueing, worker timeout/kill timers, FD activation/deserialization, `on_post` control loop.
- **Dependencies:** sd-event, sd-device monitor, control socket, varlink, cgroup utils, notify, rules/builtin/watch/spawn subsystems.
- **Integration role:** Core runtime engine coordinating kernel uevents, worker processes, and dynamic config/control.
- **Risks:** High concurrency complexity; ordering/priorities are critical; queue reordering for seqnum anomalies is subtle; locked-device retry/timeout policy can delay or drop events; many shutdown paths with partial cleanup.
- **Study notes:** Best reading order: `manager_main()` startup → event intake (`on_uevent`/`event_queue_insert`) → scheduling (`event_queue_start`) → worker completion (`on_worker_notify`/`on_worker_exit`) → `on_post` steady-state.

### `sources/base-system/systemd/src/udev/udev-manager.h`
- **Purpose:** Manager struct and cross-module manager API declarations; defines event-source priorities.
- **Important symbols/config:** priority constants (`EVENT_PRIORITY_*`), `Manager` fields for config layers, worker/maps, monitors, serialization state, queue flags.
- **Dependencies:** `sd-event`, list/hashmap/prioq-related types, `UdevConfig`.
- **Integration role:** Shared backbone object for all manager-adjacent modules.
- **Risks:** Priority contract is semantic and easy to break; comments document required ordering invariants.
- **Study notes:** Treat priority macros as protocol, not just tuning knobs.

### `sources/base-system/systemd/src/udev/udev-node.c`
- **Purpose:** Device node symlink and permission management, including conflict resolution via per-link stack directories.
- **Important symbols/config:** link stack in `/run/udev/links/` with lock files, priority arbitration (`stack_directory_find_prioritized_devnode`), `udev_node_update/remove`, permission application incl. SELinux/SMACK labels.
- **Dependencies:** sd-device, filesystem/locking helpers, MAC label utilities, hashing (`siphash`) for escaped link stack names.
- **Integration role:** Ensures stable `/dev` links and correct ownership/mode/labels during add/remove/change events and static node setup.
- **Risks:** Heavy filesystem race handling; symlink target validation is best-effort; priority changes can reassign ownership; label application failures may degrade security posture.
- **Study notes:** Understand `link_update()` branches for `add` vs `remove`; this is key to robust devlink conflict behavior.

### `sources/base-system/systemd/src/udev/udev-node.h`
- **Purpose:** Public APIs for node permission and symlink lifecycle.
- **Important symbols/config:** `udev_node_apply_permissions`, `static_node_apply_permissions`, `udev_node_update/remove`, `udev_node_escape_path`.
- **Dependencies:** forward types + POSIX mode/uid/gid types.
- **Integration role:** Called from event execution and static perms application.
- **Risks:** Callers must supply correct `dev_old` clone for update reconciliation.
- **Study notes:** Pair with `udev-event.c:update_devnode()` and static perms code path in rules loading.

