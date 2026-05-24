# Research: sources/virtualization-containers/conmon/src/seccomp_notify_plugin.h

Source group: `group-028274-8be96750af84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/conmon/src/cgroup.c`
- **Purpose:** Detect container OOM events from cgroup v1/v2 and materialize `oom` marker files in persistent/bundle paths.
- **Important symbols/config:** `setup_oom_handling()`, `process_cgroup_subsystem_path()`, `check_cgroup2_oom()`, globals `oom_event_fd`, `oom_cgroup_fd`, `is_cgroup_v2`, `cgroup2_path`, `CGROUP_ROOT`.
- **Dependencies:** Linux cgroup/procfs (`/proc/<pid>/cgroup`, `memory.events`, `cgroup.event_control`), `eventfd`/`inotify`, GLib fd callbacks, CLI globals (`opt_persist_path`, `opt_bundle_path`).
- **Integration role:** Wired from `conmon.c` after container PID is known; feeds lifecycle/observability by writing `oom` files.
- **Risks:** v2 callback can remove watcher when no new OOM counter delta is seen; subtle lifecycle behavior. v1 path is advisory (kernel PREEMPT_RT disables interface), so OOM signaling can be incomplete.
- **Study notes:** Compare v1 eventfd flow vs v2 `memory.events` polling logic and when `G_SOURCE_REMOVE` is returned.

### `sources/virtualization-containers/conmon/src/cgroup.h`
- **Purpose:** Public OOM/cgroup API surface.
- **Important symbols/config:** externs `oom_cgroup_fd`, `oom_event_fd`; `setup_oom_handling()`, `check_cgroup2_oom()`.
- **Dependencies:** GLib types for callback signatures.
- **Integration role:** Included by main/control paths that need OOM setup or callback linkage.
- **Risks:** Declares `conn_sock_cb()` but implementation is not in provided set (possible stale declaration).
- **Study notes:** Track header/implementation drift.

### `sources/virtualization-containers/conmon/src/cli.c`
- **Purpose:** Define all CLI options, parse/validate args, and initialize runtime/logging-relevant global options.
- **Important symbols/config:** massive `opt_*` globals, `opt_entries[]`, `initialize_cli()`, `process_cli()`.
- **Dependencies:** GLib `GOption`, logging config (`configure_log_drivers`), filesystem/runtime checks (`access`, `getcwd`).
- **Integration role:** Earliest runtime gate before process forking and event loop setup.
- **Risks:** `--api-version` uses `G_OPTION_ARG_NONE` while target is `int`; likely parsing bug/semantic mismatch.
- **Study notes:** Map each option to downstream use sites (`runtime_args`, logging, seccomp, attach behavior).

### `sources/virtualization-containers/conmon/src/cli.h`
- **Purpose:** Expose CLI-derived global runtime configuration.
- **Important symbols/config:** extern `opt_*` values, `opt_entries[]`, `initialize_cli()`, `process_cli()`.
- **Dependencies:** GLib and stdint types.
- **Integration role:** Central shared config contract across modules.
- **Risks:** Large mutable global surface increases coupling and order-dependency.
- **Study notes:** Good candidate for future config struct refactor.

### `sources/virtualization-containers/conmon/src/close_fds.c`
- **Purpose:** Manage FD cleanup strategies (`close inherited known fds`, `close >= N`).
- **Important symbols/config:** constructor `init()`, `close_other_fds()`, `close_all_fds_ge_than()`, `OPEN_FILES_DIR`.
- **Dependencies:** `/proc/self/fd` or `/dev/fd`, `sync_pipe_fd` exemption.
- **Integration role:** Used during shutdown/exit-command paths to prevent descriptor leakage.
- **Risks:** Constructor snapshot is static-time; only closes FDs present then, so later-opened injected FDs are not in that set.
- **Study notes:** Understand why this intentionally targets “injected keepalive” FDs near exit.

### `sources/virtualization-containers/conmon/src/close_fds.h`
- **Purpose:** FD cleanup API.
- **Important symbols/config:** `close_other_fds()`, `close_all_fds_ge_than(int)`.
- **Dependencies:** None beyond C runtime.
- **Integration role:** Used by `conmon.c` and `ctr_exit.c`.
- **Risks:** API is minimal; semantics depend heavily on constructor side effects.
- **Study notes:** Keep paired with `close_fds.c` when auditing leak behavior.

### `sources/virtualization-containers/conmon/src/cmsg.c`
- **Purpose:** Send/receive file descriptors over Unix sockets (SCM_RIGHTS), adapted from runc.
- **Important symbols/config:** `sendfd()`, `recvfd()`, `struct file_t`, `TAG_BUFFER`.
- **Dependencies:** `sendmsg/recvmsg`, ancillary data (`cmsghdr`), strict validation.
- **Integration role:** Critical for console and seccomp listener FD handoff.
- **Risks:** Any malformed ancillary payload causes hard failure path (`fd=-1`); callers must treat it fatal.
- **Study notes:** Review stream-socket requirement to send normal payload alongside SCM_RIGHTS.

### `sources/virtualization-containers/conmon/src/cmsg.h`
- **Purpose:** Header for FD-passing helper.
- **Important symbols/config:** `TAG_BUFFER`, `struct file_t`, `recvfd()`, `sendfd()`.
- **Dependencies:** POSIX types.
- **Integration role:** Shared by console/secomp control plane modules.
- **Risks:** Fixed `TAG_BUFFER` may truncate oversized tags.
- **Study notes:** “TODO MSG_PEEK” indicates incomplete robustness.

### `sources/virtualization-containers/conmon/src/config.h`
- **Purpose:** Central compile-time constants.
- **Important symbols/config:** buffer sizes, default socket path, control message IDs, timeout text.
- **Dependencies:** None.
- **Integration role:** Used across IO, control, and logging modules.
- **Risks:** Tight coupling via macros; changes affect many modules.
- **Study notes:** `WIN_RESIZE_EVENT`/`REOPEN_LOGS_EVENT` govern FIFO protocol.

### `sources/virtualization-containers/conmon/src/conmon.c`
- **Purpose:** Main orchestrator: parse CLI, daemonize/fork, start runtime, wire IO/callbacks, monitor child/container lifecycle, finalize exit state.
- **Important symbols/config:** `main()`, `disconnect_std_streams()`, `attempt_oom_adjust()`, event-loop setup, timeout/exit-file/sync-pipe logic.
- **Dependencies:** Almost every local module; GLib main loop; Unix process/signal primitives.
- **Integration role:** Core control-plane process manager for container runtime execution and attach/logging.
- **Risks:** Complex branching on `opt_exec`/API version/TTY introduces race-sensitive behavior. Seccomp compile-guard block appears inverted (`USE_SECCOMP` branch exits).
- **Study notes:** Build a state timeline: pre-fork sync, runtime child creation, PID reporting, IO loop exit conditions.

### `sources/virtualization-containers/conmon/src/conn_sock.c`
- **Purpose:** Socket infrastructure for attach stdin multiplexing and sd-notify relay.
- **Important symbols/config:** `remote_sock_s`, `local_sock_s`, `setup_attach_socket()`, `setup_notify_socket()`, `remote_sock_cb()`.
- **Dependencies:** Unix sockets, GLib fd watchers, CLI globals (`opt_stdin`, attach path options), symlink/socket path handling.
- **Integration role:** Bridges external clients and container stdin/notify endpoints.
- **Risks:** Path/symlink mechanics are subtle; wrong permissions/path truncation could break attach. Notify filtering intentionally drops non-allowlisted lines.
- **Study notes:** Focus on read-buffer/partial-write flow (`remaining/off/data_ready`) and how writers are rescheduled.

### `sources/virtualization-containers/conmon/src/conn_sock.h`
- **Purpose:** Public types/API for remote/local socket abstraction.
- **Important symbols/config:** socket type macros, `remote_sock_s`, `local_sock_s`, setup/close helpers.
- **Dependencies:** GLib; `config.h`.
- **Integration role:** Used by stdio/control/main modules for attach/notify plumbing.
- **Risks:** Header uses `struct sockaddr_un *` but does not include `<sys/un.h>` directly (relies on transitive includes).
- **Study notes:** Keep macro semantics (`SOCK_IS_STREAM/DGRAM`) aligned with new socket types.

### `sources/virtualization-containers/conmon/src/ctr_exit.c`
- **Purpose:** Signal handling, child reaping, exit-status derivation, timeout behavior, optional exit-command execution.
- **Important symbols/config:** `container_pid`, `create_pid`, `on_sig_exit()`, `check_child_processes()`, `do_exit_command()`, `cleanup_socket_dir_symlink()`.
- **Dependencies:** GLib loop, signal/self-pipe, process control, CLI options.
- **Integration role:** Owns shutdown correctness and callback dispatch for runtime/container PIDs.
- **Risks:** Fallback `kill(pid,0)` probe path may lose exact exit status in non-child scenarios.
- **Study notes:** Self-pipe path is key fix for signal-handler safety with GLib `ppoll`.

### `sources/virtualization-containers/conmon/src/ctr_exit.h`
- **Purpose:** Exit/lifecycle callback API and shared pid-check struct.
- **Important symbols/config:** `pid_check_data`, callbacks, utility declarations.
- **Dependencies:** GLib + signal/PID types.
- **Integration role:** Connects `conmon.c` signal fd sources to lifecycle logic.
- **Risks:** Duplicate declaration of `container_exit_cb()` indicates minor header hygiene issue.
- **Study notes:** Confirm all callbacks’ ownership/lifetime assumptions for `user_data`.

### `sources/virtualization-containers/conmon/src/ctr_logging.c`
- **Purpose:** Container log driver implementation (k8s-file and journald), buffering, reopen/rotate, path security checks.
- **Important symbols/config:** `configure_log_drivers()`, `write_to_logs()`, `write_journald()`, `write_k8s_log()`, rotation helpers (`rotate_k8s_file`, `secure_validate_log_path`).
- **Dependencies:** CLI log options, GLib strings, journald API (conditional), file/lock/syscall primitives.
- **Integration role:** Central stdout/stderr sink from `ctr_stdio`.
- **Risks:** High complexity in secure rotation logic; failure branches can silently drop buffered data on writev errors. Many security checks are best-effort warnings.
- **Study notes:** Separate mental models for “truncate mode” vs “rotate mode”; examine partial-line journald buffering behavior.

### `sources/virtualization-containers/conmon/src/ctr_logging.h`
- **Purpose:** Logging subsystem API.
- **Important symbols/config:** configure/write/reopen/sync/close functions; journald/passthrough query helpers.
- **Dependencies:** `stdpipe_t`.
- **Integration role:** Used by CLI init, stdio streaming, ctrl reopen events, shutdown paths.
- **Risks:** API exposes side-effect-heavy globals without explicit context object.
- **Study notes:** Good anchor for tracing logging call graph.

### `sources/virtualization-containers/conmon/src/ctr_stdio.c`
- **Purpose:** Read container stdout/stderr, forward to logs and remote attach sockets, manage HUP/EOF behavior.
- **Important symbols/config:** `stdio_cb()`, `drain_stdio()`, `read_stdio()`, tty HUP timeout logic.
- **Dependencies:** globals FDs/status, logging subsystem, conn_sock write-back, GLib watchers.
- **Integration role:** Primary data plane for container output.
- **Risks:** Correct loop termination depends on nuanced conditions (`container_status`, fd closure order), especially exec non-tty fast exits.
- **Study notes:** The extra leading byte protocol (`real_buf[0]=pipe`) is required for remote console framing.

### `sources/virtualization-containers/conmon/src/ctr_stdio.h`
- **Purpose:** Public interface for stdio event handling/draining.
- **Important symbols/config:** `stdio_cb()`, `drain_stdio()`.
- **Dependencies:** GLib types.
- **Integration role:** Registered by main process for stdout/stderr fds.
- **Risks:** Minimal abstraction; behavior tightly bound to globals.
- **Study notes:** Pair with `globals.h` when reasoning about fd state transitions.

### `sources/virtualization-containers/conmon/src/ctrl.c`
- **Purpose:** Handle control channels: console FD acceptance, terminal resize FIFO protocol, log reopen event dispatch.
- **Important symbols/config:** `terminal_accept_cb()`, `ctrl_cb()`, `ctrl_winsz_cb()`, `setup_console_fifo()`, `setup_terminal_control_fifo()`.
- **Dependencies:** cmsg FD passing, tty ioctls, GLib, bundle-path FIFOs, config event IDs.
- **Integration role:** Control plane between runtime/parent and conmon for TTY and log management.
- **Risks:** Static control buffer state is shared in `read_from_ctrl_buffer()`, which can be fragile if multiple FDs interleave unexpectedly.
- **Study notes:** Protocol parsing currently `sscanf`-based and range-limited to 0..1000 window dimensions.

### `sources/virtualization-containers/conmon/src/ctrl.h`
- **Purpose:** Control-plane callback/setup declarations.
- **Important symbols/config:** terminal accept, ctrl callbacks, FIFO setup funcs.
- **Dependencies:** GLib callback types.
- **Integration role:** Imported by main.
- **Risks:** None major; straightforward header.
- **Study notes:** Useful map of control entry points.

### `sources/virtualization-containers/conmon/src/globals.c`
- **Purpose:** Define process-wide mutable state variables.
- **Important symbols/config:** status ints, fd globals, `timed_out`, `main_loop`, `self_pipe_w`.
- **Dependencies:** GLib types.
- **Integration role:** Shared state backing for almost all modules.
- **Risks:** Global mutability and cross-module writes complicate reasoning/testability.
- **Study notes:** Track initialization defaults (`-1` or `FALSE`) as sentinel contracts.

### `sources/virtualization-containers/conmon/src/globals.h`
- **Purpose:** Declarations for shared global state.
- **Important symbols/config:** externs for all runtime/io/signal globals.
- **Dependencies:** GLib.
- **Integration role:** Common include for modules that need shared lifecycle/fd data.
- **Risks:** Tight coupling and hidden dependencies.
- **Study notes:** Good checklist when auditing ownership of each fd.

### `sources/virtualization-containers/conmon/src/oom.c`
- **Purpose:** Adjust conmon process OOM score before/after runtime invocation.
- **Important symbols/config:** `attempt_oom_adjust()`, `reset_oom_adjust()`, `old_oom_score`.
- **Dependencies:** Linux `/proc/self/oom_score_adj`.
- **Integration role:** Called in `conmon.c` and `do_exit_command()` to bias OOM killer behavior.
- **Risks:** Best-effort only; parse/write failures are debug-logged and ignored.
- **Study notes:** Confirm intended policy (`-1000` temporary immunity then reset).

### `sources/virtualization-containers/conmon/src/oom.h`
- **Purpose:** OOM score adjustment API.
- **Important symbols/config:** two function declarations.
- **Dependencies:** None.
- **Integration role:** tiny utility boundary.
- **Risks:** None notable.
- **Study notes:** Linux-only effects are hidden in implementation.

### `sources/virtualization-containers/conmon/src/parent_pipe_fd.c`
- **Purpose:** Parse inherited sync pipe fds and send structured JSON responses to parent.
- **Important symbols/config:** `sync_pipe_fd`, `get_pipe_fd_from_env()`, `write_or_close_sync_fd()`, `escape_json_string()`.
- **Dependencies:** CLI mode flags (`opt_api_version`, `opt_exec`), GLib formatting, `write_all`.
- **Integration role:** Parent-child control channel for pid/status/error messages.
- **Risks:** Message key semantics vary by API version and exec mode; compatibility-sensitive.
- **Study notes:** JSON escaping is defensive and includes control-char handling.

### `sources/virtualization-containers/conmon/src/parent_pipe_fd.h`
- **Purpose:** Sync pipe API/extern.
- **Important symbols/config:** `sync_pipe_fd`, getter and writer functions.
- **Dependencies:** None significant.
- **Integration role:** Used throughout main/exit paths.
- **Risks:** Global fd lifecycle must be coordinated (`-1` closed sentinel).
- **Study notes:** Keep this paired with write-close-on-EPIPE semantics.

### `sources/virtualization-containers/conmon/src/runtime_args.c`
- **Purpose:** Build OCI runtime argv from parsed conmon options.
- **Important symbols/config:** `configure_runtime_args()`, `add_argv()`, `end_argv()`, `print_argv()`.
- **Dependencies:** CLI globals, GLib `GPtrArray`.
- **Integration role:** Command assembly for `execv()` in runtime child.
- **Risks:** No deep validation of pass-through options (`--runtime-arg`, `--runtime-opt`); correctness delegated to runtime.
- **Study notes:** Distinguish create/restore/exec branches and where detach flags are added.

### `sources/virtualization-containers/conmon/src/runtime_args.h`
- **Purpose:** Runtime argv builder declaration.
- **Important symbols/config:** `configure_runtime_args(const char *csname)`.
- **Dependencies:** GLib pointer array.
- **Integration role:** Consumed by main before runtime fork.
- **Risks:** Simple header; no major issues.
- **Study notes:** Returned array ownership is caller-managed.

### `sources/virtualization-containers/conmon/src/seccomp_notify.c`
- **Purpose:** Optional seccomp user-notification plugin framework and event handling.
- **Important symbols/config:** `seccomp_accept_cb()`, `seccomp_cb()`, plugin load/event/free functions, callback typedef usage.
- **Dependencies:** Conditional `USE_SECCOMP`, dynamic loading (`dlopen/dlsym`), Linux seccomp ioctls, cmsg FD passing.
- **Integration role:** Extends conmon to broker seccomp notifications to plugins.
- **Risks:** Plugin count pre-scan appears broken (`b` used before `strdup`), likely undercount/logic bug. Dynamic plugin execution is trust-sensitive.
- **Study notes:** Audit compile-time guards with `conmon.c` seccomp branch for consistency.

### `sources/virtualization-containers/conmon/src/seccomp_notify.h`
- **Purpose:** Seccomp notify API declarations (conditional and fallback accept callback).
- **Important symbols/config:** context forward decl, load/event/free APIs, cleanup macro.
- **Dependencies:** plugin header and GLib types.
- **Integration role:** Boundary between main loop and seccomp subsystem.
- **Risks:** Dual-path declarations can drift across `USE_SECCOMP` builds.
- **Study notes:** Verify symbols available in both compile modes.

### `sources/virtualization-containers/conmon/src/seccomp_notify_plugin.h`
- **Purpose:** Plugin ABI contract for seccomp notification handling.
- **Important symbols/config:** `seccomp_notify_conf_s`, handler result enums, callback typedefs.
- **Dependencies:** Linux seccomp structures (conditional).
- **Integration role:** External plugin interface loaded by seccomp module.
- **Risks:** ABI version fixed to `1`; incompatible plugins fail at runtime.
- **Study notes:** Semantics of delayed vs immediate response are central for plugin behavior.

### `sources/virtualization-containers/conmon/src/self_pipe.c`
- **Purpose:** Implement self-pipe wakeup mechanism for signal-safe event loop notification.
- **Important symbols/config:** `self_pipe_init()`, `self_pipe_wake()`, `self_pipe_fini()`, globals `self_pipe_w`.
- **Dependencies:** `pipe2(O_NONBLOCK|O_CLOEXEC)`, GLib fd source registration.
- **Integration role:** Used by signal handlers in `ctr_exit.c` to avoid unsafe `raise()` behavior.
- **Risks:** Wake writes are intentionally lossy when pipe full; relies on “at least one wake pending”.
- **Study notes:** Key reliability fix linked to glibc cancellation/SIGABRT issue.

### `sources/virtualization-containers/conmon/src/self_pipe.h`
- **Purpose:** Public self-pipe helper API with usage guidance.
- **Important symbols/config:** init/wake/fini declarations and contract comments.
- **Dependencies:** GLib types.
- **Integration role:** Used by lifecycle/signal handling path.
- **Risks:** Callback must drain pipe fully or loop can churn.
- **Study notes:** Header comments document intended safe usage pattern.

### `sources/virtualization-containers/conmon/src/utils.c`
- **Purpose:** Logging setup, robust write helper, and platform-specific process/signal primitives.
- **Important symbols/config:** `set_conmon_logs()`, `write_all()`, `set_subreaper()`, `set_pdeathsig()`, `get_signal_descriptor()`, `drop_signal_event()`.
- **Dependencies:** Linux `prctl/signalfd` or FreeBSD `procctl/kqueue`.
- **Integration role:** Foundational utility layer consumed by most modules.
- **Risks:** `write_all()` treats `EAGAIN` as retryable even for nonblocking fds; can spin depending on caller context.
- **Study notes:** Platform abstraction is narrow and explicit; good starting point for portability analysis.

### `sources/virtualization-containers/conmon/src/utils.h`
- **Purpose:** Core shared definitions: logging macros, cleanup helpers, enums, and utility prototypes.
- **Important symbols/config:** `stdpipe_t`, `log_level_t`, `n*`/`p*` exit/warn/info macros, `_cleanup_` helpers.
- **Dependencies:** stdio/syslog/GLib/system headers.
- **Integration role:** Ubiquitous include shaping error handling and logging behavior.
- **Risks:** Macro-heavy API can hide control flow (`exit/_exit`) and side effects; requires careful review during refactors.
- **Study notes:** Distinguish `_pexit*` (`_exit`) from `pexit*` (`exit`) semantics when used in child vs parent paths.

