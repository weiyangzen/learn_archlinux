# Research: sources/desktop/glib/gio/gsubprocesslauncher-private.h

Source group: `group-009777-f61e83f30da6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gio/gsocks5proxy.c`
- **Purpose:** Implements a `GProxy` backend for SOCKSv5, including sync (`connect`) and callback-driven async (`connect_async`) handshake/auth/connect flows.
- **Important symbols/config:** SOCKS constants (`SOCKS5_*`), message helpers (`set_nego_msg`, `set_auth_msg`, `set_connect_msg`), parsers (`parse_nego_reply`, `parse_connect_reply`), async state carrier `ConnectAsyncData`.
- **Dependencies:** `GIOStream`/`GInputStream`/`GOutputStream`, `GProxyAddress` for destination+credentials, `GTask` for async orchestration, `GInetAddress` for IP literal encoding.
- **Integration role:** Registered as `"socks5"` implementation on `G_PROXY_EXTENSION_POINT_NAME`; higher-level networking code can route proxy connections through this class.
- **Risks/study notes:** Async read chain has a likely callback mismatch at end of `connect_addr_read_cb` (continues with `connect_reply_read_cb` instead of itself), which can corrupt state progression on partial reads. Authentication coverage is username/password only (no GSSAPI). Error mapping is detailed and user-facing.

### `sources/desktop/glib/gio/gsocks5proxy.h`
- **Purpose:** Internal type declaration and macros for `GSocks5Proxy`.
- **Important symbols/config:** `G_TYPE_SOCKS5_PROXY`, cast/check macros, `_g_socks5_proxy_get_type()`.
- **Dependencies:** `gio/giotypes.h`, GObject type system.
- **Integration role:** Allows module registration and type-safe use from the corresponding C implementation.
- **Risks/study notes:** Header guard end-comment (`__SOCKS5_PROXY_H__`) differs from actual macro name (`__G_SOCKS5_PROXY_H__`), harmless but inconsistent.

### `sources/desktop/glib/gio/gsrvtarget.c`
- **Purpose:** Boxed value type for DNS SRV targets (`hostname`, `port`, `priority`, `weight`) plus RFC2782-style list ordering.
- **Important symbols/config:** `GSrvTarget` struct, constructors/getters, `g_srv_target_list_sort()`, `compare_target()`.
- **Dependencies:** GLib memory/list/random APIs (`g_slice`, `GList`, `g_random_int_range`).
- **Integration role:** Used by resolver/service-discovery paths to represent and order candidate endpoints before connection attempts.
- **Risks/study notes:** Sorting uses randomness for weighted selection, so ordering is intentionally non-deterministic within same priority. Special-cases single target `"."` as service unavailable.

### `sources/desktop/glib/gio/gsrvtarget.h`
- **Purpose:** Public API for `GSrvTarget` boxed type and SRV target list sorting.
- **Important symbols/config:** `g_srv_target_get_type`, create/copy/free/getter APIs, `g_srv_target_list_sort`.
- **Dependencies:** `gio/giotypes.h`, inclusion constrained to `<gio/gio.h>`.
- **Integration role:** Stable API surface consumed by resolver clients and bindings.
- **Risks/study notes:** Caller ownership is explicit (`transfer full`/manual free) and should be followed carefully to avoid leaks.

### `sources/desktop/glib/gio/gsubprocess.c`
- **Purpose:** Core `GSubprocess` implementation: spawn, stdio plumbing, lifecycle/wait APIs, signalling/force-exit, and communicate helpers (bytes + UTF-8 variants).
- **Important symbols/config:** `_GSubprocess` state (`pid`, `status`, pending waits, optional stdio pipes), `initable_init()` spawn path, `g_subprocess_exited()` child-watch callback, `CommunicateState` and `g_subprocess_communicate_internal()`.
- **Dependencies:** `g_spawn_async_with_pipes_and_fds`, `GTask`, `GCancellable`, memory streams; platform splits for UNIX/Windows stream wrappers and process termination.
- **Integration role:** Main high-level process API used by apps/libraries; bridges `GSubprocessLauncher` config to actual process creation.
- **Risks/study notes:** Class init ignores `SIGPIPE` process-wide (documented behavioral side effect). Concurrency is lock-based around `pid/status/pending_waits`; correctness depends on worker-context ordering for race-free wait+signal behavior. UTF-8 validation path has an offset calculation bug pattern (`end - *return_location` after pointer is nulled) worth deeper audit.

### `sources/desktop/glib/gio/gsubprocess.h`
- **Purpose:** Public API contract for `GSubprocess`.
- **Important symbols/config:** constructors (`new/newv`), pipe accessors, wait/check APIs, status inspectors, communicate APIs, UNIX-only `send_signal`.
- **Dependencies:** GIO base types and async result patterns.
- **Integration role:** Primary consumer-facing entrypoint for subprocess management in GIO.
- **Risks/study notes:** API semantics rely heavily on creation flags; misuse (for example calling communicate without `STDIN_PIPE`) is guarded with runtime preconditions.

### `sources/desktop/glib/gio/gsubprocesslauncher-private.h`
- **Purpose:** Private internal struct layout for `GSubprocessLauncher`.
- **Important symbols/config:** stores flags/env/cwd plus UNIX-only fd/path redirection, fd mapping arrays, child setup callback, `closed_fd` state.
- **Dependencies:** `gsubprocesslauncher.h`, GObject, UNIX spawn/fd concepts.
- **Integration role:** Shared internal contract used by launcher and subprocess implementation (`g_subprocess_set_launcher`).
- **Risks/study notes:** Private ABI: tightly coupled to implementation files; not stable for external use.

### `sources/desktop/glib/gio/gsubprocesslauncher.c`
- **Purpose:** Implements advanced subprocess configuration object (`GSubprocessLauncher`) and spawn methods.
- **Important symbols/config:** conflict validation (`verify_disposition`, `verify_flags`), env/cwd mutation APIs, UNIX fd/path redirection, fd transfer (`take_fd`), close lifecycle (`g_subprocess_launcher_close`), spawn bridge to `GSubprocess`.
- **Dependencies:** `GSubprocess`, `GInitable`, UNIX fd ops (`close`, `fcntl`), GLib env helpers.
- **Integration role:** Reusable launch template for spawning multiple similarly-configured subprocesses.
- **Risks/study notes:** Many conflict checks only emit `g_critical` and return without hard failure at callsite; callers may continue with old config unintentionally. `closed_fd` permanently blocks future spawns after close (by design).

### `sources/desktop/glib/gio/gsubprocesslauncher.h`
- **Purpose:** Public API for configuring and spawning subprocesses via launcher objects.
- **Important symbols/config:** creation/spawn APIs, env/cwd/flags setters, UNIX-only fd and child-setup controls, `close()` since 2.68.
- **Dependencies:** GIO core types; conditional UNIX API surface.
- **Integration role:** Higher-control alternative to direct `GSubprocess` constructors.
- **Risks/study notes:** Cross-platform behavior differs; UNIX-only methods require feature guards in portable callers.

### `sources/desktop/glib/gio/gtask.c`
- **Purpose:** Full engine behind `GTask` asynchronous result management, including callback dispatch, cancellation policy, and shared thread-pool execution.
- **Important symbols/config:** `_GTask` fields (context/cancellable/result/task-data), return/propagate APIs, `g_task_return()` dispatch logic, threaded path (`g_task_run_in_thread*`), pool tuning constants (`G_TASK_POOL_SIZE`, wait-time scaling), debug leak tracking (`g_task_print_alive_tasks`).
- **Dependencies:** `GAsyncResult`, `GMainContext`, `GCancellable`, `GThreadPool`, GLib tracing/private worker context.
- **Integration role:** Foundation primitive used across GIO async APIs (including files in this group like SOCKS and subprocess).
- **Risks/study notes:** Semantics are subtle: “returned” vs “completed” timing differs; cancellation may override successful results depending on `check_cancellable`; threaded tasks can complete after cancellation and require careful external-state discipline.

### `sources/desktop/glib/gio/gtask.h`
- **Purpose:** Public API surface for `GTask`.
- **Important symbols/config:** construction, metadata setters/getters, threaded execution APIs, return/propagate variants for multiple result types, cancellation helpers, completion state.
- **Dependencies:** GIO base types and async callback conventions.
- **Integration role:** Standard helper used by library authors implementing async methods in GLib ecosystem.
- **Risks/study notes:** API allows one-shot propagation; repeated `propagate_*` is invalid. Macro wrappers conditionally optimize/static-name tagging for newer GLib version requirements.

### `sources/desktop/glib/gio/gtcpconnection.c`
- **Purpose:** TCP-specific `GSocketConnection` subclass with optional graceful disconnect behavior.
- **Important symbols/config:** private flag `graceful_disconnect`, overridden `close_fn` and `close_async`, property `graceful-disconnect`.
- **Dependencies:** socket receive/shutdown operations, `GTask` for async close flow.
- **Integration role:** Default concrete connection type for TCP sockets registered in socket-connection factory for IPv4/IPv6 stream sockets.
- **Risks/study notes:** Graceful close may block/wait for peer EOF and can increase shutdown latency; cancellation bypasses graceful path for fast close. Error handling preserves first failure but still attempts underlying close.

### `sources/desktop/glib/gio/gtcpconnection.h`
- **Purpose:** Public declaration of `GTcpConnection`.
- **Important symbols/config:** type macros, opaque private pointer, graceful-disconnect setter/getter.
- **Dependencies:** `GSocketConnection` hierarchy.
- **Integration role:** Consumer API for tuning TCP stream closure semantics.
- **Risks/study notes:** Behavior change is only about close semantics, not connection establishment.

### `sources/desktop/glib/gio/gtcpwrapperconnection.c`
- **Purpose:** Adapter type wrapping an arbitrary socket-backed `GIOStream` as a `GSocketConnection` (`GTcpWrapperConnection`).
- **Important symbols/config:** private `base_io_stream`, overrides stream input/output accessors to delegate, constructor `g_tcp_wrapper_connection_new`.
- **Dependencies:** `GTcpConnection` base class, `GIOStream`, `GSocket`.
- **Integration role:** Lets `GSocketClient` return a `GSocketConnection` even when transport stream is layered/wrapped.
- **Risks/study notes:** Constructor strictly enforces IPv4/IPv6 + stream socket assumptions; wrapper lifetime ties to referenced base stream object.

### `sources/desktop/glib/gio/gtcpwrapperconnection.h`
- **Purpose:** Public API/type declarations for `GTcpWrapperConnection`.
- **Important symbols/config:** type macros, constructor, base-stream accessor.
- **Dependencies:** `gtcpconnection.h`.
- **Integration role:** Publicly exposes wrapper for consumers needing access to underlying `GIOStream`.
- **Risks/study notes:** Accessor returns non-owning pointer; callers must manage refs if retaining beyond immediate scope.

