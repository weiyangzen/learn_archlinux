# Research: sources/virtualization-containers/qemu/monitor/qmp-cmds-control.c

Source group: `group-036520-fdb309caf83b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/monitor/fds.c`
- **Purpose:** Manages monitor-scoped named FDs and global fdset pools for FD passing (`SCM_RIGHTS`), including add/get/close/query/remove/dup flows used by QMP/HMP.
- **Important symbols/config:** `mon_fd_t`, `MonFdsetFd`, `MonFdset`; global `mon_fdsets` protected by `mon_fdsets_lock`; per-monitor `mon->fds` protected by `mon->mon_lock`; constructor `monitor_fds_init()`.
- **Dependencies:** chardev FD receive (`qemu_chr_fe_get_msgfd`), QAPI types (`AddfdInfo`, `FdsetInfoList`), POSIX/WIN32 conditionals, `qemu_dup_flags`, `fcntl`.
- **Integration role:** Backend for `qmp_getfd`, `qmp_add_fd`, `qmp_remove_fd`, `qmp_query_fdsets`; invoked from monitor event cleanup paths on monitor close.
- **Risks:** Lifetime/ownership is subtle (caller takes ownership in `monitor_get_fd`); close operations intentionally outside lock (good for lock scope, but race-sensitive if assumptions change); fdset ID allocation/order logic is nontrivial and easy to break; platform behavior diverges (`_WIN32` rejects dup-fd flow).
- **Study notes:** Track two ownership domains: user-owned `fds` vs QEMU-owned `dup_fds`; review all call sites that must invoke `monitor_fdset_dup_fd_remove()` after `qemu_close()`.

### `sources/virtualization-containers/qemu/monitor/hmp-cmds.c`
- **Purpose:** Implements many concrete HMP commands and bridges them to QMP or internal helpers.
- **Important symbols/config:** `hmp_cmds[]`, `hmp_info_cmds[]` (generated includes), constructor `sortcmdlist()`; utility helpers like `hmp_split_at_comma()`, `hmp_handle_error()`, CPU selection helpers (`mon_get_cpu*`).
- **Dependencies:** QAPI command layer (`qmp_query_*`, `qmp_cont`, etc.), CPU/memory subsystems (`cpu_dump_state`, `address_space_*`), gdbstub, runstate, optional `CONFIG_*` paths.
- **Integration role:** Primary execution bodies for parsed HMP commands from `hmp.c`; mixes pure HMP formatting with QMP wrappers.
- **Risks:** Very broad command surface touching low-level memory/IO/debug state; command behavior differs by platform/config flags; some functions assume BQL/cpu availability and can fail noisily.
- **Study notes:** Separate commands into categories when studying: control (`stop/cont/quit`), device/media, debug/memory translation, and host-introspection (`gpa2hva`, `vtop`).

### `sources/virtualization-containers/qemu/monitor/hmp.c`
- **Purpose:** HMP front-end engine: command read/parse/dispatch, expression parsing, argument decoding, help/completion, and monitor I/O event handling.
- **Important symbols/config:** parser helpers (`get_str`, `parse_cmdline`, `monitor_parse_arguments`), expression evaluator (`expr_*`, `get_expr`), dispatch (`monitor_parse_command`, `handle_hmp_command`), completion (`monitor_find_completion*`).
- **Dependencies:** `HMPCommand` metadata contract from `monitor-internal.h`, readline, monitor core APIs (`monitor_suspend/resume`, output funcs), CPU register read via gdbstub.
- **Integration role:** Converts raw HMP text into `QDict` arguments and calls command handlers; used by interactive monitor and by QMP passthrough (`human-monitor-command` path in `qmp-cmds.c`).
- **Risks:** Custom parser complexity (optional args/options/types) is error-prone; expression parser uses global static parse state (`pch`, `expr_env`) and longjmp; MAX_ARGS limit means approximate parsing for completion/help.
- **Study notes:** Read in pipeline order: input callback → command lookup → args parse (`args_type` grammar) → coroutine/non-coroutine execution.

### `sources/virtualization-containers/qemu/monitor/meson.build`
- **Purpose:** Build wiring for monitor sources.
- **Important symbols/config:** `qmp_ss.add(...)` for common control-plane files; `system_ss.add(...)` for system-mode monitor files including HMP and fd handling.
- **Dependencies:** Meson source sets `qmp_ss` and `system_ss`.
- **Integration role:** Defines which monitor units compile into QMP-common vs system targets.
- **Risks:** Misplacement here can create link/build-time feature gaps (e.g., missing system-only monitor commands).
- **Study notes:** Useful to map architectural split before code tracing.

### `sources/virtualization-containers/qemu/monitor/monitor-internal.h`
- **Purpose:** Internal monitor data structures and function contracts shared across monitor implementation files.
- **Important symbols/config:** `HMPCommand` schema (args grammar, flags, coroutine, subcommands), `Monitor`, `MonitorHMP`, `MonitorQMP`, global locks/lists (`monitor_lock`, `mon_list`), QMP dispatcher globals.
- **Dependencies:** chardev frontend, QAPI control types/registry, readline, iothread.
- **Integration role:** Central ABI for monitor internals; parsing in `hmp.c` depends directly on `args_type` grammar documented here.
- **Risks:** Threading model is distributed across structs/locks; incorrect lock ordering can deadlock (`monitor_lock` vs per-monitor and QMP queue locks).
- **Study notes:** Treat this header as authoritative for ownership/locking expectations and HMP argument type semantics.

### `sources/virtualization-containers/qemu/monitor/monitor.c`
- **Purpose:** Core monitor runtime: lifecycle/init/cleanup, output buffering/flush, suspend/resume flow control, monitor registry, and QAPI event emission with throttling.
- **Important symbols/config:** global `monitor_lock`; event throttle tables (`monitor_qapi_event_conf`); per-event state hash (`monitor_qapi_event_state`); coroutine-to-monitor map (`coroutine_mon`); constructors/init globals.
- **Dependencies:** timers/clocks, qtest clock switch, chardev frontend, iothread, QAPI event machinery.
- **Integration role:** Shared base for both HMP and QMP monitors; all monitor instances route through this for transport and lifecycle.
- **Risks:** Concurrency-heavy code (global lock + per-monitor lock + coroutine interactions); event throttling key/equality logic must stay in sync with event payload fields; shutdown sequencing with dispatcher/iothread is delicate.
- **Study notes:** Focus on three critical paths: output flush path, suspend/resume backpressure path, and event queue/throttle path.

### `sources/virtualization-containers/qemu/monitor/qemu-config-qmp.c`
- **Purpose:** Implements QMP query for command-line options and parameter metadata.
- **Important symbols/config:** `qmp_query_command_line_options`, `query_option_descs`, drive-specific merge/dedup helpers, machine property introspection (`query_all_machine_properties`).
- **Dependencies:** `QemuOpts` descriptors/groups (`vm_config_groups`, `drive_config_groups`), object property iteration across machine classes.
- **Integration role:** Exposes runtime introspection for management tools needing supported CLI option schemas.
- **Risks:** Dedup logic is manual linked-list mutation; relies on property type string matching (`"bool"`, `"int"`, etc.) which is convention-based.
- **Study notes:** Distinguish static option descriptors (opts tables) from dynamic object properties (machine class scan).

### `sources/virtualization-containers/qemu/monitor/qmp-cmds-control.c`
- **Purpose:** QMP control-plane commands around capabilities negotiation, version/query commands list, and schema introspection filtering.
- **Important symbols/config:** `qmp_qmp_capabilities`, `qmp_caps_accept`, `qmp_query_version`, `qmp_query_commands`, `qmp_query_qmp_schema`, deprecated filtering helpers (`zap_deprecated`).
- **Dependencies:** QMP command tables (`qmp_commands`, cap-negotiation table), introspection qlit/visitors, compatibility policy (`compat_policy.deprecated_output`).
- **Integration role:** Governs transition from greeting/cap-negotiation phase to full command mode; provides self-describing API metadata.
- **Risks:** Capability gating errors can lock clients out; schema filtering mutates generated list and must stay type-safe across QAPI schema evolution.
- **Study notes:** Pair with `qmp.c` greeting/event handling to understand full handshake lifecycle.

### `sources/virtualization-containers/qemu/monitor/qmp-cmds.c`
- **Purpose:** Implements core runtime QMP commands (name/query, stop/cont/quit, add-client, human-monitor-command) and registers command tables.
- **Important symbols/config:** `qmp_stop`, `qmp_cont` runstate checks; `qmp_add_client` protocol dispatch; `qmp_human_monitor_command` temporary HMP monitor; constructor `monitor_init_qmp_commands()`.
- **Dependencies:** runstate/migration/block job systems, monitor FD APIs, optional display backends (VNC/SPICE/DBus), QAPI marshal init.
- **Integration role:** Main command implementation layer tied to runtime VM control; bootstrap of QMP command registry.
- **Risks:** State-sensitive control commands can fail in many runstates; FD ownership handoff in `qmp_add_client` must close on every error path; HMP passthrough path can expose legacy parser behavior via QMP.
- **Study notes:** `qmp_cont` is a good example of cross-subsystem coordination (runstate + block + migration).

### `sources/virtualization-containers/qemu/monitor/qmp.c`
- **Purpose:** QMP transport/dispatcher: parse JSON input, queue requests, handle OOB vs in-band execution, fair dequeue across monitors, emit responses, and manage monitor events.
- **Important symbols/config:** `QMPRequest`, global `qmp_dispatcher_co_busy`, queue length backpressure (`QMP_REQ_QUEUE_LEN_MAX`), `monitor_qmp_dispatcher_co`, `qmp_dispatcher_co_wake`, greeting/cap-reset logic.
- **Dependencies:** JSON parser, coroutine scheduler, monitor list/locks, qmp command dispatch core.
- **Integration role:** Execution hub for all QMP requests; bridges chardev input to command execution and response output with concurrency control.
- **Risks:** High concurrency complexity (atomic busy flag + locks + coroutine scheduling); suspend/resume semantics depend on OOB capability and queue depth; shutdown/closed-event paths must drain queues safely.
- **Study notes:** Follow one in-band request end-to-end: read → enqueue/suspend → dispatcher pop/resume → dispatch → response.

### `sources/virtualization-containers/qemu/monitor/trace-events`
- **Purpose:** Declares tracepoints for HMP command handling, monitor event throttling/suspend, and QMP queue/dispatch/response activity.
- **Important symbols/config:** events like `handle_hmp_command`, `monitor_protocol_event_*`, `monitor_qmp_*`.
- **Dependencies:** QEMU tracing infrastructure (`docs/devel/tracing.rst` syntax).
- **Integration role:** Observability hooks for debugging monitor behavior and queueing/throttling issues.
- **Risks:** Trace coverage is selective; missing probes in critical paths can hinder diagnosing race conditions.
- **Study notes:** Use with `qmp.c` and `monitor.c` to reconstruct concurrency timeline.

### `sources/virtualization-containers/qemu/monitor/trace.h`
- **Purpose:** Thin include bridge to generated trace header.
- **Important symbols/config:** includes `trace/trace-monitor.h`.
- **Dependencies:** trace code generation build pipeline.
- **Integration role:** Provides monitor module access to declared tracepoints.
- **Risks:** Minimal; build breaks if generated trace header is out of sync.
- **Study notes:** Mostly wiring; real semantics are in `trace-events` and callsites.

