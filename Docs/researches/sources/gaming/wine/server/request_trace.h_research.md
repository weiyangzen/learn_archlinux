# Research: sources/gaming/wine/server/request_trace.h

Source group: `group-020482-0c3a953d24cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/server/request_trace.h`

- **Purpose:** Auto-generated wineserver protocol trace layer that pretty-prints request/reply payloads to `stderr` for debugging and diagnostics. It is generated from `server/protocol.def` (`tools/make_requests`), not hand-edited.
- **Important symbols/config:** `dump_*_request` / `dump_*_reply` functions for each protocol opcode, `req_dumpers[]`, `reply_dumpers[]`, `req_names[]`, `status_names[]`, and shared vararg state (`cur_data`, `cur_size`).
- **Dependencies:** Depends on protocol struct/type definitions (`struct ..._request/reply`, `REQ_NB_REQUESTS`, `STATUS_*`, Win32/NT error constants), helper dump functions (`dump_varargs_*`, `dump_uint64`, `dump_timeout`, etc.), and formatting via `fprintf`.
- **Integration role:** Central mapping between wire-level request IDs and human-readable traces; enables end-to-end visibility across process/thread, sync, file, registry, windowing, token/security, IPC, IOCP, and D3DKMT paths.
- **Risks:** Because arrays are index-coupled to protocol enums, generator drift would silently mislabel traces; many reply dumpers are `NULL` (no reply payload output); `cur_size`-bounded vararg parsing is safety-critical and easy to misread during debugging.
- **Study notes:** Treat this as protocol observability metadata. For behavior changes, inspect `protocol.def` and server handlers first, then use this file to confirm expected field layouts and status decoding during runtime traces.

---

### `sources/gaming/wine/server/security.h`

- **Purpose:** Server-side security interface header for tokens, SIDs/ACLs/SDs, privilege constants, and helper utilities used across object access checks and impersonation.
- **Important symbols/config:** Global LUID privilege constants (`SeDebugPrivilege`, etc.), canonical SID constants (`world_sid`, `local_system_sid`, ...), token APIs (`token_duplicate`, `token_check_privileges`, `token_get_default_dacl`), and SD/SID/ACE inline helpers (`sid_len`, `equal_sid`, `sd_get_dacl`, `sd_get_sacl`, `set_ace`).
- **Dependencies:** Uses Wine security structs (`sid`, `acl`, `security_descriptor`, `luid_attr`, `token`, `thread`, `object`) and system `uid_t`; relies on memory layout assumptions for packed variable-length SID/ACL/SD data.
- **Integration role:** Shared contract between security implementation and all server modules doing handle/object permission checks, token manipulation, SID translation, and descriptor parsing.
- **Risks:** Inline pointer arithmetic over variable-length security blobs is correctness-sensitive; malformed sizes can cause mis-parse if callers skip `sd_is_valid`/`sid_valid_size`; privilege checks depend on impersonation token presence (`thread_single_check_privilege` returns false if absent).
- **Study notes:** Understand SD layout order (`owner`, `group`, `sacl`, `dacl`) before touching any accessor logic; review callers for validation-before-access discipline.

---

### `sources/gaming/wine/server/semaphore.c`

- **Purpose:** Implements wineserver semaphore objects, including creation/open/query/release handlers and wait/signaling semantics for synchronization.
- **Important symbols/config:** `semaphore_type` (`SEMAPHORE_ALL_ACCESS` + generic mapping), `struct semaphore_sync` (`count`, `max`), `release_semaphore()`, `semaphore_sync_ops`, `semaphore_ops`, handlers `create_semaphore`, `open_semaphore`, `release_semaphore`, `query_semaphore`.
- **Dependencies:** Core server object model (`object_ops`, queues, wakeups), handle subsystem, request dispatcher, NT status codes, and optional in-process sync path (`get_inproc_device_fd`, `create_inproc_semaphore_sync`).
- **Integration role:** Bridges named kernel-style semaphore handles to underlying waitable sync state; participates in generic `signal_object` path and wait queue wake-up mechanism.
- **Risks:** Overflow/limit handling in `release_semaphore()` is critical (`STATUS_SEMAPHORE_LIMIT_EXCEEDED`); code assumes non-inproc sync in some paths via assertions; named-object reopening path must preserve existing state and only initialize on first creation.
- **Study notes:** Key invariant: waiters are only explicitly woken when count transitions from `0` to positive; otherwise count increments without wake. Access gating differs for newly created vs existing named semaphore handle allocation.

---

### `sources/gaming/wine/server/serial.c`

- **Purpose:** Server-side serial port object implementation layered on fd abstraction, including IOCTL handling and async timeout behavior.
- **Important symbols/config:** `struct serial` (`fd`, `wait_q`, `timeouts`, `eventmask`, `pending_write`, `read_timer`), `serial_fd_ops`, IOCTL switch in `serial_ioctl()`, periodic wait-on-mask polling interval `WAIT_ON_MASK_POLL_INTERVAL = -10000` (100ns units).
- **Dependencies:** Unix serial APIs (`termios`, `ioctl`, `poll`), Wine async/fd framework (`async_queue`, `fd_queue_async`, `async_set_timeout`, `fd_async_wake_up`), request handlers `get_serial_info`/`set_serial_info`.
- **Integration role:** Exposes serial device behavior through Wine server file handle model, mapping Windows serial IOCTL semantics and timeout rules onto Unix fd operations.
- **Risks:** `IOCTL_SERIAL_WAIT_ON_MASK` is emulated by recurring timeout wakeups with `STATUS_ALERTED`, not true hardware event detection; only one queued wait-on-mask async allowed; timeout arithmetic depends on request byte count and can affect compatibility edge cases.
- **Study notes:** Separate timeout models are implemented: total read/write timeout via `serial_queue_async`, plus read-interval timeout via `serial_reselect_async`; `pending_write` is a lightweight state bit surfaced through explicit request handlers.

---

### `sources/gaming/wine/server/signal.c`

- **Purpose:** Central wineserver Unix signal integration: convert async signal delivery into safe event-loop callbacks via pipe-backed handler objects.
- **Important symbols/config:** `struct handler` (`fd`, `pipe_write`, `pending`, callback), `create_handler()`, `do_signal()`, per-signal callbacks/handlers (`do_sigchld`, `do_sigterm`, `do_sigint`, `do_sigalrm`, `do_sigio`), watchdog (`start_watchdog`, `stop_watchdog`, `watchdog_triggered`), `init_signals()`.
- **Dependencies:** POSIX signals (`sigaction`, `sigset_t`, `alarm`), poll/fd object integration (`create_anonymous_fd`, `set_fd_events`, `handler_poll_event`), server subsystems invoked by callbacks (`flush_registry`, `shutdown_master_socket`, `do_change_notify`, `sigchld_callback`, `sigio_callback`).
- **Integration role:** Decouples unsafe signal context from server logic by writing a byte to a pipe then handling work in normal fd polling path; also installs policy handlers (core-dump warning path, ignored `SIGXFSZ`).
- **Risks:** Signal coalescing via single `pending` flag can collapse repeated signals before poll drain; failure in handler pipe produces fatal-like degradation (`release_object`); behavior differs by platform features (`HAVE_SIGINFO_T_SI_FD`, Linux pthread cancel signal).
- **Study notes:** This file is about robustness, not business logic. The pipe self-wakeup pattern is the key design for async-signal safety and should be preserved when extending signal handling.

