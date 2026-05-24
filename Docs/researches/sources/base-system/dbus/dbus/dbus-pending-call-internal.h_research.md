# Research: sources/base-system/dbus/dbus/dbus-pending-call-internal.h

Source group: `group-001425-e3c8c9dbdc42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/dbus/dbus/dbus-object-tree.c`
- Purpose: Implements `DBusObjectTree`, the internal object-path registry/dispatcher used by `DBusConnection`.
- Important symbols/config: `DBusObjectTree`, `DBusObjectSubtree`, `find_subtree_recurse()`, `_dbus_object_tree_register()`, `_dbus_object_tree_unregister_and_unlock()`, `_dbus_object_tree_dispatch_and_unlock()`, `_dbus_decompose_path()`, `DBUS_ENABLE_EMBEDDED_TESTS`.
- Dependencies: Connection internals/locking, `DBusObjectPathVTable` callbacks, DBus list/string/hash utilities, protocol constants (default introspection XML).
- Integration role: Central path routing layer between incoming messages and object handlers; supports exact-path handlers and fallback handlers; provides default `Introspect` reply when no handler consumes.
- Risks: Explicit race note (`FIXME`) around unregister in another thread during callback window; callback invocation happens unlocked (reentrancy-sensitive); correctness relies on sorted child arrays + binary search + careful memmove cleanup.
- Study notes: Unregister logic is careful and recursive (`attempt_child_removal`) to prune only unregistered leaf nodes; embedded tests are extensive and document expected matching/removal semantics well.

### FILE: `sources/base-system/dbus/dbus/dbus-object-tree.h`
- Purpose: Internal API surface for object-tree lifecycle, registration, dispatch, listing, and path decomposition.
- Important symbols/config: `DBusObjectTree` opaque type; unlocked vs `_and_unlock` naming contract.
- Dependencies: Public `dbus-connection.h` types (`DBusConnection`, `DBusMessage`, `DBusObjectPathVTable`, `DBusError`).
- Integration role: Header consumed by connection internals to manipulate object path handlers safely.
- Risks: Mixed lock-state APIs require strict caller discipline.
- Study notes: `_dbus_decompose_path()` is exposed here because multiple internals need path vector form.

### FILE: `sources/base-system/dbus/dbus/dbus-pending-call-internal.h`
- Purpose: Internal control API for pending method-call replies/timeouts.
- Important symbols/config: completion split (`_start_completion_unlocked`/`_finish_completion`), timeout management helpers, `_new_unlocked`, `_ref_unlocked`, `_unref_and_unlock`.
- Dependencies: Connection/message/list/timeout internals.
- Integration role: Used by connection/dispatch code to track outstanding method calls and synthesize timeout errors.
- Risks: API is lock-state-sensitive; misuse can deadlock or violate completion sequencing.
- Study notes: Naming consistently encodes lock expectations.

### FILE: `sources/base-system/dbus/dbus/dbus-pending-call.c`
- Purpose: Full implementation of `DBusPendingCall` internals + public API.
- Important symbols/config: `struct DBusPendingCall` fields (`completed`, `timeout_added`, `reply_serial`, `timeout_link`), global slot allocator, `notify_user_data_slot`.
- Dependencies: Connection lock, message internals, timeout subsystem, data-slot allocator, list utilities.
- Integration role: Bridges async method send/reply path: creation, timeout wiring, completion notification, cancellation, user-data storage.
- Risks: Strict pairing requirement for start/finish completion; user callbacks invoked after lock transitions; lifetime depends on both app refs and connection-held refs.
- Study notes: Timeout path queues a synthesized `DBUS_ERROR_NO_REPLY` message via `timeout_link`; `dbus_pending_call_steal_reply()` transfers ownership exactly once.

### FILE: `sources/base-system/dbus/dbus/dbus-pending-call.h`
- Purpose: Public API for pending replies.
- Important symbols/config: `DBUS_TIMEOUT_INFINITE`, `DBUS_TIMEOUT_USE_DEFAULT`, notify/cancel/block/data-slot APIs, inline `dbus_clear_pending_call()`.
- Dependencies: Public DBus types/macros.
- Integration role: App-facing asynchronous reply handle.
- Risks: Caller must manage refs and only steal reply after completion.
- Study notes: Header guard enforces inclusion via `<dbus/dbus.h>` for ABI hygiene.

### FILE: `sources/base-system/dbus/dbus/dbus-pipe-unix.c`
- Purpose: Unix backend for internal `DBusPipe` write/close.
- Important symbols/config: `_dbus_pipe_write()`, `_dbus_pipe_close()`.
- Dependencies: `_dbus_write`, `_dbus_close`, errno→DBusError mapping.
- Integration role: Platform-specific implementation behind shared pipe abstraction.
- Risks: Error message always uses generic `DBUS_ERROR_FAILED` here (less specific than some other paths).
- Study notes: On successful close, pipe is invalidated (`fd = -1`).

### FILE: `sources/base-system/dbus/dbus/dbus-pipe-win.c`
- Purpose: Windows backend for internal `DBusPipe`.
- Important symbols/config: Uses `_write`, `_close`, `_dbus_error_from_system_errno()`.
- Dependencies: Windows CRT + DBus errno helpers.
- Integration role: Mirrors Unix file with Windows-specific syscalls/error mapping.
- Risks: Same partial-write/error handling caveats as CRT `_write`.
- Study notes: Uses more specific DBus error names from system errno than Unix variant.

### FILE: `sources/base-system/dbus/dbus/dbus-pipe.c`
- Purpose: Cross-platform `DBusPipe` helpers (init/validity/invalidate/stdout marker).
- Important symbols/config: `_dbus_pipe_init`, `_dbus_pipe_init_stdout`, `_dbus_pipe_is_valid`, `_dbus_pipe_is_stdout_or_stderr`, `_dbus_pipe_invalidate`.
- Dependencies: `dbus-pipe.h`.
- Integration role: Small utility layer used by platform write/close backends and callers.
- Risks: Minimal; correctness depends on callers respecting invalid state.
- Study notes: `stdout/stderr` detection is fd-based (`1`/`2`).

### FILE: `sources/base-system/dbus/dbus/dbus-pipe.h`
- Purpose: Internal pipe abstraction declaration.
- Important symbols/config: `struct DBusPipe { int fd; }`, private-exported helpers.
- Dependencies: DBus string/error/sysdeps types.
- Integration role: Shared contract for pipe operations independent of OS implementation.
- Risks: Very thin abstraction; no ownership metadata beyond raw fd.
- Study notes: Separate compile units provide `_write`/`_close` behavior per platform.

### FILE: `sources/base-system/dbus/dbus/dbus-pollable-set-epoll.c`
- Purpose: Linux `epoll` implementation of generic `DBusPollableSet`.
- Important symbols/config: `_dbus_pollable_set_epoll_new()`, add/remove/enable/disable/poll vtable funcs, `EPOLLET` disable strategy, `DBUS_HAVE_LINUX_EPOLL`.
- Dependencies: Linux `epoll`, `fcntl`, DBus watch flag constants.
- Integration role: Preferred scalable polling backend selected by `_dbus_pollable_set_new()`.
- Risks: Disable semantics are subtle (edge-trigger workaround to avoid busy-loop on HUP/ERR); enable is “must not fail” but logs warnings on kernel errors.
- Study notes: Translates DBus watch flags<->epoll events cleanly; keeps stack buffer (`N_STACK_DESCRIPTORS`) for no-heap poll result transfer.

### FILE: `sources/base-system/dbus/dbus/dbus-pollable-set-poll.c`
- Purpose: `poll(2)`-based fallback implementation of `DBusPollableSet`.
- Important symbols/config: dynamic `DBusPollFD` array with `n_fds/n_reserved/n_allocated`, realloc growth/shrink policy.
- Dependencies: DBus sysdeps `_dbus_poll`, DBus watch/poll flag constants.
- Integration role: Portable backend when epoll is unavailable/fails.
- Risks: Manual array bookkeeping is easy to break; dropped events beyond `max_events` rely on level-triggered re-reporting next loop.
- Study notes: Separates “reserved” vs currently enabled descriptors to make enable/disable non-failing after add.

### FILE: `sources/base-system/dbus/dbus/dbus-pollable-set.c`
- Purpose: Backend selector/factory for pollable sets.
- Important symbols/config: `_dbus_pollable_set_new(size_hint)`.
- Dependencies: compile-time `DBUS_HAVE_LINUX_EPOLL`.
- Integration role: Chooses epoll first, then poll fallback.
- Risks: None significant; simple fallback chain.
- Study notes: Keeps caller API backend-agnostic.

### FILE: `sources/base-system/dbus/dbus/dbus-pollable-set.h`
- Purpose: Internal polymorphic interface for polling fd/socket/handle sets.
- Important symbols/config: `DBusPollableSetClass` vtable, inline wrappers (`_add/_remove/_enable/_disable/_poll`), `DBusPollableEvent`.
- Dependencies: DBus core/sysdeps pollable type definitions.
- Integration role: Common abstraction consumed by event-loop-like internals.
- Risks: No runtime safety beyond class pointer assertions in concrete backends.
- Study notes: Concrete classes exposed as externs for backend implementations.

### FILE: `sources/base-system/dbus/dbus/dbus-protocol.h`
- Purpose: Canonical D-Bus protocol constants (wire types, limits, message/header fields, error names, introspection constants).
- Important symbols/config: Type codes (`DBUS_TYPE_*`), message types, header flags/fields, size limits (`DBUS_MAXIMUM_*`), error namespace strings, introspection DTD constants.
- Dependencies: None by design (header intentionally standalone).
- Integration role: Shared contract used by libdbus internals and external consumers implementing protocol-aware code.
- Risks: ABI/protocol stability critical; comments warn about order-sensitive error definitions for dbus-glib conversion.
- Study notes: Distinguishes confusing timeout errors (`DBUS_ERROR_TIMEOUT` vs `DBUS_ERROR_TIMED_OUT`) explicitly.

### FILE: `sources/base-system/dbus/dbus/dbus-resources.c`
- Purpose: Resource accounting (`DBusCounter`) for memory and Unix FD usage with threshold notifications.
- Important symbols/config: `DBusCounter` fields (`size_value`, `unix_fd_value`, guards, `notify_pending`, mutex), `_adjust_*`, `_notify`, `_set_notify`.
- Dependencies: recursive mutex (`DBusRMutex`), internals alloc/macro layer.
- Integration role: Used by connection/message paths to enforce or react to resource limits.
- Risks: Caller must invoke `_dbus_counter_notify()` after releasing relevant locks; otherwise callbacks can be delayed/missed.
- Study notes: Notification triggers on crossing threshold in either direction; optional peak stats under `DBUS_ENABLE_STATS`.

### FILE: `sources/base-system/dbus/dbus/dbus-resources.h`
- Purpose: Internal/public-ish declarations for `DBusCounter`.
- Important symbols/config: constructor/ref/unref, adjust/get/notify APIs, optional peak getters.
- Dependencies: macros, errors, connection types.
- Integration role: Interface layer for resource-limit consumers.
- Risks: Some APIs exported for embedded tests; lock/callback discipline still required by callers.
- Study notes: Clear split between adjusting counters and separately dispatching notifications.

### FILE: `sources/base-system/dbus/dbus/dbus-server-debug-pipe.c`
- Purpose: In-process debug transport/server used in embedded tests (`debug-pipe:` address family).
- Important symbols/config: `DBusServerDebugPipe`, global `server_pipe_hash`, `_dbus_server_debug_pipe_new`, `_dbus_transport_debug_pipe_new`, listen/open helpers.
- Dependencies: hash table registry, socketpair transport, server/connection internals.
- Integration role: Enables test-only server/client connections without external sockets.
- Risks: Explicitly not thread-safe (`server_pipe_hash` global); only compiled under `DBUS_ENABLE_EMBEDDED_TESTS`.
- Study notes: Connection callback handling mirrors real server path, including self-ref paranoia and close-if-only-one-ref behavior.

### FILE: `sources/base-system/dbus/dbus/dbus-server-debug-pipe.h`
- Purpose: Declarations for debug-pipe server/transport constructors and address handlers.
- Important symbols/config: listen/open result-returning helpers.
- Dependencies: server/transport protected headers.
- Integration role: Hooks debug-pipe into generic address parsing/open/listen flow in test builds.
- Risks: Should remain test-only; not meant for production transports.
- Study notes: API shape parallels other transport-specific modules.

### FILE: `sources/base-system/dbus/dbus/dbus-server-launchd.c`
- Purpose: macOS launchd-based server bootstrap (`launchd:` handling).
- Important symbols/config: `_dbus_server_new_for_launchd()`, uses `LAUNCH_KEY_CHECKIN`, `LAUNCH_JOBKEY_SOCKETS`.
- Dependencies: launchd API (`launch.h`), Unix socket server constructor, env var lookup.
- Integration role: Consumes launchd-provided listening socket and wraps it as DBus server.
- Risks: Complex error paths and resource ownership; snippet shows suspicious control-flow/bracing around `launchd_fd < 0` and `DISPLAY` propagation block (appears unreachable/possibly malformed).
- Study notes: Address string is reconstructed from launchd env socket path (`unix:path=...`), not from fd introspection.

### FILE: `sources/base-system/dbus/dbus/dbus-server-launchd.h`
- Purpose: Declaration for launchd server constructor.
- Important symbols/config: `_dbus_server_new_for_launchd()`.
- Dependencies: server protected internals.
- Integration role: Called from platform-specific listen dispatcher on Unix/macOS.
- Risks: Availability gated by build-time launchd support.
- Study notes: MIT-licensed unlike most adjacent AFL/GPL dual-licensed files.

### FILE: `sources/base-system/dbus/dbus/dbus-server-protected.h`
- Purpose: Core internal base-class contract for `DBusServer` implementations.
- Important symbols/config: `DBusServerVTable`, `struct DBusServer` fields, watch/timeout management APIs, listen-result enum, lock macros (`SERVER_LOCK/UNLOCK` + debug checks).
- Dependencies: threading, watches/timeouts, dataslots, resources, address parsing.
- Integration role: Foundation for socket/debug/launchd/etc server subclasses.
- Risks: Locking discipline is critical; many fields/callbacks accessed under server mutex with debug-only assertions.
- Study notes: Provides ref-tracing hooks and multiple listen backends via shared result enum.

### FILE: `sources/base-system/dbus/dbus/dbus-server-socket.c`
- Purpose: Main socket-based server implementation (TCP, Unix domain, nonce-tcp wrappers).
- Important symbols/config: `DBusServerSocket`, `socket_handle_watch()`, `handle_new_client_fd_and_unlock()`, `_dbus_server_new_for_socket()`, `_dbus_server_new_for_tcp_socket()`, `_dbus_server_new_for_domain_socket()`, `_dbus_server_listen_socket()`.
- Dependencies: watch loop, transport-socket, connection internals, nonce file support, socket sysdeps.
- Integration role: Primary production server accept path and address-method handlers (`tcp`, `nonce-tcp`, `unix` variants).
- Risks: Heavy lock/unlock + callback boundaries; partial-construction cleanup paths are complex; unlinking filesystem socket on disconnect must match ownership.
- Study notes: Supports `unix:runtime=yes` via `XDG_RUNTIME_DIR`, random `unix:dir/tmpdir` sockets, and address reconstruction for multi-fd listeners.

### FILE: `sources/base-system/dbus/dbus/dbus-server-socket.h`
- Purpose: Declarations for socket server constructors and socket address listener.
- Important symbols/config: constructors for generic socket, TCP, domain socket; filename ownership helper.
- Dependencies: server protected internals + nonce support.
- Integration role: Interface used by Unix/Windows platform-specific dispatchers.
- Risks: Ownership-transfer semantics (`_own_filename`) are ad hoc and caller-sensitive.
- Study notes: `_dbus_server_new_for_tcp_socket` marked private export for cross-module use.

### FILE: `sources/base-system/dbus/dbus/dbus-server-unix.c`
- Purpose: Unix platform-specific server-listen dispatcher.
- Important symbols/config: `_dbus_server_listen_platform_specific()` handling `systemd` and optionally `launchd`.
- Dependencies: systemd socket activation helper, launchd module, socket server constructor.
- Integration role: Complements generic socket/unix listeners with platform activation mechanisms.
- Risks: Must carefully close all inherited FDs on failure.
- Study notes: Builds combined address string from multiple systemd sockets before constructing server.

### FILE: `sources/base-system/dbus/dbus/dbus-server-win.c`
- Purpose: Windows platform-specific server-listen dispatcher.
- Important symbols/config: `_dbus_server_listen_platform_specific()` handling `autolaunch`.
- Dependencies: daemon address publish/unpublish helpers, TCP socket server constructor.
- Integration role: Implements session-bus autolaunch behavior on Windows via localhost TCP.
- Risks: Correct publication/unpublication of session bus address is essential to avoid stale handles/state.
- Study notes: Returns `DBUS_SERVER_LISTEN_ADDRESS_ALREADY_USED` if scope already published.

### FILE: `sources/base-system/dbus/dbus/dbus-server-win.h`
- Purpose: Placeholder internal header for Windows server module.
- Important symbols/config: Includes internals/protected server headers; currently no extra declarations.
- Dependencies: core server internals.
- Integration role: Keeps platform module structure symmetric with Unix side.
- Risks: Minimal; mostly organizational.
- Study notes: “add definitions here” comment suggests intended extension point.

