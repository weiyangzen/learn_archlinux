# Research: sources/base-system/lvm2/daemons/lvmlockd/lvmlockd-client.h

Source group: `group-003789-630ff11a6eb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/daemons/lvmlockd/.gitignore`
- Purpose: Ignore locally built daemon/client binaries in this directory.
- Important symbols/configuration: `lvmlockctl`, `lvmlockd`.
- Dependencies: None.
- Integration role: Keeps generated executables out of source control for daemon subproject builds.
- Risks: Minimal; if binary names change, ignore list can become stale.
- Study notes: Confirms this directory builds two top-level executables matching `Makefile.in` targets.

## `sources/base-system/lvm2/daemons/lvmlockd/Makefile.in`
- Purpose: Build/install rules for `lvmlockd` daemon and `lvmlockctl` CLI.
- Important symbols/configuration: `SOURCES`, `SOURCES2`, `TARGETS`; feature gates `@BUILD_LOCKDSANLOCK@`, `@BUILD_LOCKDDLM@`, `@BUILD_LOCKDIDM@`; optional `@SD_NOTIFY_SUPPORT@`.
- Dependencies: `libdaemonserver.a`, `DAEMON_LIBS`, pthreads, optional `libsanlockclient`, `dlm/dlmcontrol`, Seagate IDM libs, optional systemd notify libs.
- Integration role: Wires backend-specific source files and libs based on configure-time options; installs both binaries to `$(sbindir)`.
- Risks: Conditional link logic is complex (notably DLM uses `-ldlm_lt` explicitly); misconfigured feature flags can compile partial functionality or cause link/runtime mismatches.
- Study notes: `install_lvm2` aggregates both install targets; `lvmlockctl` is always built, backend code is conditionally compiled into `lvmlockd`.

## `sources/base-system/lvm2/daemons/lvmlockd/lvmlockctl.c`
- Purpose: Administrative/diagnostic CLI for communicating with `lvmlockd` (quit, info/dump, global-lock enable/disable, stop-all, kill/drop VG, test remote lock injection).
- Important symbols/configuration: option globals (`quit`, `info`, `dump`, `kill_vg`, `drop_vg`, etc.); `szscanf()` safe parser for daemon dump lines; `_lvmlockd_send()` / `_lvmlockd_result()` request/reply helpers; `DUMP_SOCKET_NAME` datagram side-channel.
- Dependencies: `tools/tool.h`, `lvmlockd-client.h`, libdaemon request/reply APIs, UNIX sockets, syslog, process control (`fork/exec/wait`) for kill command execution.
- Integration role: User-facing operational interface; formats raw `info=` records from daemon into readable lockspace/resource/client/action summaries; orchestrates emergency kill flow (`kill_vg` then local kill command then `drop_vg`).
- Risks: Manual command parsing/execution path (`_run_command_pipe`) is security-sensitive; many global mutable flags; relies on daemon-provided dump size/data consistency; kill/drop operations are intentionally dangerous if used incorrectly.
- Study notes: `--set-remote-lv-lock` is explicitly test-only behavior path; kill flow reads `global/lvmlockctl_kill_command` and enforces absolute path.

## `sources/base-system/lvm2/daemons/lvmlockd/lvmlockd-client.h`
- Purpose: Client-side connection wrapper and shared error/flag constants for lvmlockd protocol users.
- Important symbols/configuration: `LVMLOCKD_SOCKET`, `LVMLOCKD_ADOPT_FILE`; inline `lvmlockd_open()`/`lvmlockd_close()`; daemon result codes (`ENOLS`, `ESTARTING`, `EVGKILLED`, etc.); lock-args bit flags (`LOCKARGS_*`).
- Dependencies: `libdaemon/client/daemon-client.h`; `DEFAULT_RUN_DIR`.
- Integration role: Shared contract between tools/library code and daemon regarding socket location, protocol open parameters, and semantic result/option constants.
- Risks: Error-code namespace is daemon-specific and must stay synchronized across caller/daemon; flag misuse can cause subtle behavior differences (timeout/persist/caw semantics).
- Study notes: `protocol_version = 1` is hardcoded in open wrapper, so compatibility changes need explicit version handling.

## `sources/base-system/lvm2/daemons/lvmlockd/lvmlockd-core.c`
- Purpose: Main `lvmlockd` daemon implementation: accepts client requests, manages lockspaces/resources/locks, dispatches lock manager operations (DLM/sanlock/IDM), handles adoption, dump/log facilities, and fencing workflow.
- Important symbols/configuration: thread model (`main_loop`, `client_thread`, `worker_thread`, per-lockspace thread); global state (`lockspaces`, `client_list`, pollfd table); op/rt/mode mapping (`str_to_op_rt`, `str_to_mode`, `str_to_lm`); lock lifecycle functions (`res_lock`, `res_convert`, `res_unlock`, `res_process`); adoption (`read_adopt_file`, `adopt_locks`); helper process for fencing (`setup_helper`, `process_fence_result`); daemon CLI options (`--gl-type`, `--adopt`, `--host-id`, `--syslog-priority`, etc.).
- Dependencies: libdaemon client/server/io, device-mapper APIs (`dm_task_*`), pthreads/poll/syslog, optional systemd notify, backend lock-manager glue functions (`lm_*_dlm/sanlock/idm`) declared via internal headers.
- Integration role: Concurrency hub between LVM commands and lock managers; enforces protocol semantics, queueing, retries, mode conversion, cleanup on client exit, emergency kill/drop state, and metadata-version invalidation signaling points.
- Risks: Very high complexity with shared mutable state across multiple mutex/cond domains; subtle races possible around stop/free/restart and pollfd ignore/resume; manual buffer/line formatting paths for dumps and adopt file parsing; correctness depends on strict invariants for transient vs persistent lock behavior and retry/error code semantics.
- Study notes: Key mental model is action routing pipeline (`client recv -> action -> lockspace/worker -> result -> client`); `res_process()` is core decision engine; adoption and fencing paths are critical for crash recovery and failed-host progress.

