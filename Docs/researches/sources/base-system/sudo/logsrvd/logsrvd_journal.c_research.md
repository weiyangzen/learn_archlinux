# Research: sources/base-system/sudo/logsrvd/logsrvd_journal.c

Source group: `group-008306-8c983a338f08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/logsrvd/Makefile.in`
- **Purpose**: Autoconf-generated build/install/test/fuzz/static-analysis orchestration for `logsrvd` components, producing `sudo_logsrvd` and `sudo_sendlog`.
- **Important symbols/config**:
  - Program/object sets: `PROGS`, `LOGSRVD_OBJS`, `SENDLOG_OBJS`.
  - Hardening/sanitizer knobs: `ASAN_*`, `PIE_*`, `HARDENING_*`.
  - Protocol/runtime defines: `_PATH_SUDO_LOGSRVD_CONF`, `LOCALEDIR`.
  - Fuzz/test targets: `fuzz_logsrvd_conf`, `logsrvd_conf_test`, corpus generation and run targets.
- **Dependencies**: Links against internal libs (`libsudo_iolog`, `libsudo_eventlog`, `liblogsrv`, `libprotobuf-c`) and optional TLS (`@LIBTLS@`).
- **Integration role**: Connects this subtree to top-level configure/build system, enables reproducible linting (`cppcheck`, `splint`, `pvs-studio`) and restart-safe test/fuzz workflows.
- **Risks**:
  - Cross-compile guard only partially applied (`check`/`check-fuzzer` skip runtime tests, but build still assumes tool availability).
  - Fuzz corpus zip naming depends on `SHA1SUM` output normalization with `sed`; portability edge cases.
- **Study notes**:
  - Read this first to map module boundaries (`logsrvd*.c`, `sendlog.c`, TLS helpers).
  - `check` behavior differs when `@LIBTLS@` is empty (test input subset changes).

## `sources/base-system/sudo/logsrvd/iolog_writer.c`
- **Purpose**: Builds `eventlog` metadata from protocol info, creates/opens I/O log paths/files, manages UUID persistence, flush/close lifecycle, and supports restart rewriting for compressed logs.
- **Important symbols/config**:
  - Message parsing helpers: `type_matches`, `strlist_copy`, `evlog_new`.
  - Path escape expansion: `path_escapes[]`, `create_iolog_path()`.
  - Core lifecycle: `iolog_init`, `iolog_create`, `iolog_flush_all`, `iolog_close_all`.
  - Restart support: `iolog_rewrite`, `iolog_copy`, `iolog_rename`, `update_elapsed_time`.
- **Dependencies**: `logsrvd_conf_*` path settings, sudo iolog/eventlog APIs, protobuf `InfoMessage`, filesystem syscalls (`openat`, `rename`, `unlinkat`), UUID helpers.
- **Integration role**: Central persistence layer used by local/journal modes; `connection_closure` owns descriptors and timing state updated here.
- **Risks**:
  - `evlog_new` creates UUID twice into same `evlog->uuid_str` (duplicate block), suggesting redundant logic or copy/paste defect.
  - `rungroup` is optional but some path escapes (`runas_group`) assume it; can fail path expansion flows.
  - Rewrite path is complex (temp dir copy + rename) and sensitive to partial failures.
- **Study notes**:
  - Track `closure->iolog_dir_fd` ownership closely; many downstream calls require it valid.
  - Restart correctness hinges on exact timing replay alignment.

## `sources/base-system/sudo/logsrvd/logsrv_util.c`
- **Purpose**: Shared low-level helpers for connection buffering and opening/seeking iolog sets.
- **Important symbols/config**:
  - `expand_buf`: grow/compact receive buffer using power-of-two sizing.
  - `iolog_open_all`: opens available iolog files, timing file mandatory.
  - `iolog_seekto`: replays timing records to resume point.
- **Dependencies**: sudo util math/time helpers, iolog file API and timing parser.
- **Integration role**: Used by restart/journal flows to recover or continue interrupted sessions.
- **Risks**:
  - Resume requires exact timestamp match; any drift leads to restart failure.
  - Missing referenced iolog file during timing replay is treated as hard error.
- **Study notes**:
  - `elapsed_time` is authoritative state carried by callers; helper mutates it in-place.

## `sources/base-system/sudo/logsrvd/logsrv_util.h`
- **Purpose**: Shared constants/structs/prototypes for logsrvd networking/buffering utilities.
- **Important symbols/config**:
  - Default ports: `DEFAULT_PORT` (`30343`), `DEFAULT_PORT_TLS` (`30344`).
  - Message cap: `MESSAGE_SIZE_MAX` (2 MiB).
  - Data structures: `peer_info`, `connection_buffer`, `connection_buffer_list`.
- **Dependencies**: queue macros (`TAILQ_*`), sockaddr constants.
- **Integration role**: Common contract used across server core, relay, local/journal handlers.
- **Risks**:
  - Tight message-size limit can reject oversized protobuf payloads from clients.
- **Study notes**:
  - Keep this header aligned with protocol assumptions in `logsrvd.c` parsing loop.

## `sources/base-system/sudo/logsrvd/logsrvd.c`
- **Purpose**: Main daemon and protocol engine: listener management, per-connection state machine, event-loop callbacks, message decode/dispatch, commit acknowledgements, signal handling, daemonization.
- **Important symbols/config**:
  - State model: `INITIAL/CONNECTING/RUNNING/EXITED/SHUTDOWN/FINISHED`.
  - Callback core: `client_msg_cb`, `server_msg_cb`, `server_commit_cb`, optional `tls_handshake_cb`.
  - Message handlers: `handle_accept/reject/exit/restart/alert/iobuf/winsize/suspend/hello`.
  - Ops controls: `ACK_FREQUENCY`, `SHUTDOWN_TIMEO`, `-R random_drop`.
- **Dependencies**: protobuf-c `ClientMessage`/`ServerMessage`, `cms_*` strategy handlers, config getters, relay queue, TLS/OpenSSL, sudo event framework.
- **Integration role**: Orchestrates all submodules; chooses local vs journal vs relay behavior and drives lifecycle from socket accept to closure cleanup.
- **Risks**:
  - High complexity around TLS WANT_READ/WANT_WRITE redirection and temporary events.
  - Protocol strictness (state + required fields) means clients with slight divergence are disconnected.
  - Resource cleanup spans many objects; ordering bugs can cause leaks or dangling state.
- **Study notes**:
  - Start tracing from `main()` -> `server_setup()` -> `listener_cb()` -> `new_connection()` -> `start_protocol()`.
  - `schedule_error_message()` is key for graceful protocol failure reporting.

## `sources/base-system/sudo/logsrvd/logsrvd.h`
- **Purpose**: Cross-module API/types for logsrvd runtime.
- **Important symbols/config**:
  - `valid_timespec()` guard macro.
  - Core structs: `connection_closure`, `relay_closure`, `client_message_switch`, listener/address lists.
  - Public function surface for config, iolog, queue, relay, local/journal handlers.
- **Dependencies**: generated protobuf header, optional OpenSSL types, tls helper header.
- **Integration role**: Defines ownership boundaries and callback contracts between protocol core and mode-specific storage/relay implementations.
- **Risks**:
  - `connection_closure` is broad and mutable; hard to reason about invariants without disciplined state checks.
- **Study notes**:
  - Use this as the index for call graph navigation across `.c` files.

## `sources/base-system/sudo/logsrvd/logsrvd_conf.c`
- **Purpose**: Full config subsystem for `sudo_logsrvd.conf`: defaults, parsing, validation, TLS/context setup, log backend wiring, and live config replacement.
- **Important symbols/config**:
  - Global config object `logsrvd_config` with `server/relay/iolog/eventlog/syslog/logfile` sections.
  - Parse tables: `logsrvd_config_sections[]` and per-section entry arrays.
  - Defaults include listen behavior, relay dir, iolog mode, syslog priorities, TLS defaults (when files exist).
  - Conversation backends: stderr/syslog/logfile/none via `sudo_warn_set_conversation`.
- **Dependencies**: sudo parse/util APIs, iolog/eventlog libraries, OpenSSL TLS context init, filesystem/syslog.
- **Integration role**: Supplies all runtime policy (`logsrvd_conf_*` getters), called at startup and on SIGHUP reload.
- **Risks**:
  - Partial parse/apply failures can block startup/reload.
  - TLS behavior is conditional and nuanced (server vs relay fallback macros, check-host/peer flags).
  - Runtime reload changes listeners/log sinks; correctness depends on safe handoff.
- **Study notes**:
  - Understand `logsrvd_conf_apply()` ordering; it intentionally updates iolog/eventlog config only after backend setup succeeds.
  - Address containers use refcounted list ownership (`address_list_addref/delref`), relevant for relay/listener reuse.

## `sources/base-system/sudo/logsrvd/logsrvd_journal.c`
- **Purpose**: Store-and-forward journal implementation: create/lock journal files, append framed client messages, finish to outgoing queue, and resume (restart) by seeking to target time.
- **Important symbols/config**:
  - File lifecycle: `journal_create`, `journal_write`, `journal_finish`.
  - Restart flow: `journal_restart` + `journal_seek`.
  - UUID-based filename generation: `journal_mkuuid`.
  - Strategy table: `cms_journal`.
- **Dependencies**: relay directory config, UUID/base64 helpers, file locking, protobuf unpacking, elapsed time updater.
- **Integration role**: Activated when `store_first` mode is enabled; decouples client ingest from relay availability.
- **Risks**:
  - Journal replay requires exact resume timestamp match.
  - Any corruption in length framing or protobuf payload aborts restart.
  - Multiple filesystem steps (create/lock/rename) are failure-sensitive.
- **Study notes**:
  - Journal files are raw stream of `[u32-be length][protobuf bytes]`.
  - Outgoing handoff semantics are coordinated with `logsrvd_queue.c`.

## `sources/base-system/sudo/logsrvd/logsrvd_local.c`
- **Purpose**: Direct local persistence strategy: parse client messages into eventlog + sudo I/O log files, handle restart into existing logs, and record timing/exit metadata.
- **Important symbols/config**:
  - Accept/reject/exit/alert handlers: `store_*_local`.
  - Restart path: `decode_log_id`, `verify_iolog_uuid`, `store_restart_local`.
  - I/O recording: `store_iobuf_local`, `store_winsize_local`, `store_suspend_local`.
  - JSON augmentation on exit: `store_exit_info_json` updates `log.json`.
  - Strategy table: `cms_local`.
- **Dependencies**: eventlog/iolog libs, passprompt filtering, base64/UUID utilities, config getters.
- **Integration role**: Default message switch for non-relay journal mode; canonical path for on-disk log creation and incremental commit tracking.
- **Risks**:
  - Restart security depends on strict log_id decoding and `uuid` verification.
  - `log.json` tail-rewrite logic assumes specific file ending (`\n}\n`), sensitive to format drift.
  - Password filtering correctness affects sensitive data exposure.
- **Study notes**:
  - `closure->elapsed_time` is updated from every timing-bearing message and drives commit points sent by core server.

## `sources/base-system/sudo/logsrvd/logsrvd_queue.c`
- **Purpose**: Retry queue for relaying completed journal files from `relay_dir/outgoing`.
- **Important symbols/config**:
  - Queue node/list: `outgoing_journal`, `outgoing_journal_queue`.
  - Scheduler/event: `outgoing_queue_event`, `logsrvd_queue_enable`.
  - Startup scan: `logsrvd_queue_scan`.
  - Retry callback: `outgoing_queue_cb` (lock/open/create relay-only closure/connect).
- **Dependencies**: relay address config, retry interval config, uuid parsing, event subsystem, connection allocator.
- **Integration role**: Ensures eventual forwarding when relay is temporarily unavailable; ties together journal completion and asynchronous relay attempts.
- **Risks**:
  - Single-item processing per callback can throttle throughput under backlog.
  - Missing files are silently pruned (ENOENT), which is correct but can hide external cleanup races.
- **Study notes**:
  - Queue is in-memory plus filesystem discovery; restart resilience comes from rescanning `outgoing` at boot.

