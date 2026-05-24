# Research: sources/base-system/dbus/dbus/dbus-transport-protected.h

Source group: `group-001429-ddc6cfd32dae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/dbus/dbus/dbus-sysdeps.h`
- **Purpose:** Central internal portability layer for libc/OS features (sockets, poll/select abstraction, env, filesystem, timing, random, process/user IDs, logging, daemonization, rlimits).
- **Important symbols/config:** `DBusSocket`, `DBusPollable`, `DBusPollFD`, `DBusAtomic`, `dbus_pid_t/dbus_uid_t/dbus_gid_t`, `DBUS_DEFAULT_MESSAGE_UNIX_FDS`, `_DBUS_MAX_SUN_PATH_LENGTH`; heavy compile-time branching on `DBUS_WIN`, `HAVE_POLL`, `BROKEN_POLL`, `HAVE_STDATOMIC_H`.
- **Dependencies/integration:** Included widely by internals; binds higher layers (transport/auth/bus daemon) to platform-specific implementations in sysdeps source files.
- **Risks/study notes:** Poll emulation paths can diverge semantically from native `poll`; many APIs are thin wrappers with platform-specific error behavior. Trace actual behavior in `dbus-sysdeps-*.c` when debugging runtime issues.

## FILE: `sources/base-system/dbus/dbus/dbus-test-tap.c`
- **Purpose:** Implements TAP output helpers for embedded tests with global counters for pass/fail/skip bookkeeping.
- **Important symbols/config:** `_dbus_test_ok/not_ok/skip/diag/fatal/skip_all`, `_dbus_test_done_testing`, `_dbus_test_check_memleaks`; `DBUS_ENABLE_EMBEDDED_TESTS` gates leak instrumentation.
- **Dependencies/integration:** Uses stdio/stdlib and dbus internals (`_dbus_assert`, `dbus_shutdown`, malloc block counter); consumed by embedded test binaries.
- **Risks/study notes:** Global mutable counters are process-global and not thread-safe; output protocol correctness depends on call order (for example `skip_all` asserts no prior tests).

## FILE: `sources/base-system/dbus/dbus/dbus-test-tap.h`
- **Purpose:** Public-in-internal-tree header for TAP helpers and a convenience assertion macro.
- **Important symbols/config:** Exported prototypes with `PRINTF`/`NORETURN` attributes; `_dbus_test_check(a)` macro reports `not ok` with file/line.
- **Dependencies/integration:** Includes `dbus-internals.h`; paired with `dbus-test-tap.c`.
- **Risks/study notes:** Macro only reports failure (does not abort), so tests must still drive final exit via `_dbus_test_done_testing()`.

## FILE: `sources/base-system/dbus/dbus/dbus-test.h`
- **Purpose:** Declares internal test entry points (marshal/keyring/memory/object-tree/etc.).
- **Important symbols/config:** `_dbus_*_test(const char *test_data_dir)` prototypes, mostly `DBUS_PRIVATE_EXPORT`.
- **Dependencies/integration:** Included by internal test runners and support modules.
- **Risks/study notes:** Header comments highlight DLL import/export sensitivity on Windows; avoid over-applying `DBUS_PRIVATE_EXPORT`.

## FILE: `sources/base-system/dbus/dbus/dbus-threads-internal.h`
- **Purpose:** Internal threading abstraction (recursive mutex, condvar mutex, condvars) plus platform hook declarations.
- **Important symbols/config:** Opaque `DBusRMutex`/`DBusCMutex`; `_dbus_platform_*` API; separation between recursive vs condvar-suitable mutexes.
- **Dependencies/integration:** Bridges `dbus-threads.c` logic with backend implementations in platform files.
- **Risks/study notes:** Semantics differ by platform (recursive behavior and condvar compatibility), so deadlock bugs often require checking backend guarantees.

## FILE: `sources/base-system/dbus/dbus/dbus-threads.c`
- **Purpose:** Implements thread initialization and wrappers around mutex/condvar operations, including global lock lifecycle.
- **Important symbols/config:** `thread_init_generation`, `global_locks[_DBUS_N_GLOBAL_LOCKS]`, `dbus_threads_init(_default)`, `_dbus_lock/_dbus_unlock`.
- **Dependencies/integration:** Uses shutdown function registry and platform-specific threading primitives; foundational for connection/global-state safety.
- **Risks/study notes:** Null-mutex no-op behavior when init fails can mask earlier init problems; generation-based reinit after `dbus_shutdown()` is subtle and should be validated in lifecycle tests.

## FILE: `sources/base-system/dbus/dbus/dbus-threads.h`
- **Purpose:** Public thread API definitions and legacy callback types.
- **Important symbols/config:** `DBusThreadFunctions` struct + `DBusThreadFunctionsMask`; many legacy mutex callbacks marked deprecated.
- **Dependencies/integration:** Included via `<dbus/dbus.h>` for API users; now `dbus_threads_init()` behaves like default init.
- **Risks/study notes:** Applications expecting custom thread callback wiring may misunderstand modern behavior (callbacks ignored since 1.6).

## FILE: `sources/base-system/dbus/dbus/dbus-timeout.c`
- **Purpose:** Implements `DBusTimeout` object and `DBusTimeoutList` callback orchestration for main-loop integration.
- **Important symbols/config:** `DBusTimeout` fields (`interval`, `enabled`, `needs_restart`, handler/data refs); list operations (`set_functions`, `add/remove/toggle`).
- **Dependencies/integration:** Used by connection/server timeout callbacks (`dbus_connection_set_timeout_functions` backend).
- **Risks/study notes:** Refcounting is plain integer (not atomic); callback replacement path has rollback logic that is easy to regress; `_dbus_timeout_restart()` is documented for DBusLoop-style usage, not generic app loops.

## FILE: `sources/base-system/dbus/dbus/dbus-timeout.h`
- **Purpose:** Internal timeout declarations complementing public timeout APIs in `dbus-connection.h`.
- **Important symbols/config:** `DBusTimeoutHandler`, `DBusTimeoutList`, restart/disable/restart-state helpers.
- **Dependencies/integration:** Included by internals that manage timeout lifecycle.
- **Risks/study notes:** Correct use requires pairing list callbacks and timeout object refs; ownership conventions are critical.

## FILE: `sources/base-system/dbus/dbus/dbus-transport-protected.h`
- **Purpose:** Defines transport subclass contract and base `DBusTransport` internal state.
- **Important symbols/config:** `DBusTransportVTable` methods (`handle_watch`, `do_iteration`, `get_socket_fd`, etc.), `DBusTransportOpenResult`, credential/auth flags, `DBUS_TRANSPORT_CAN_SEND_UNIX_FD`.
- **Dependencies/integration:** Consumed by transport implementations (`socket`, `unix`, `win`) and core transport manager.
- **Risks/study notes:** Vtable invariants and flag transitions are central correctness points; authentication and disconnect state must stay coherent across subclasses.

## FILE: `sources/base-system/dbus/dbus/dbus-transport-socket.c`
- **Purpose:** Main socket-backed transport implementation handling auth exchange, watch toggling, IO, polling, and message framing.
- **Important symbols/config:** `DBusTransportSocket`, read/write watches, per-iteration byte caps, auth helpers (`do_authentication`, `exchange_credentials`), fd-passing branches under `HAVE_UNIX_FD_PASSING`.
- **Dependencies/integration:** Integrates auth (`dbus-auth`), message loader/connection queues, watch subsystem, sysdeps socket APIs.
- **Risks/study notes:** Complex state machine around auth/read/write/watch can cause subtle stalls/spins; EPIPE/ETOOMANYREFS handling intentionally special-cases behavior; byte caps (2048) affect throughput/latency tuning.

## FILE: `sources/base-system/dbus/dbus/dbus-transport-socket.h`
- **Purpose:** Declares socket transport constructors/openers (TCP, UNIX domain, generic socket FD).
- **Important symbols/config:** `_dbus_transport_new_for_socket`, `_new_for_tcp_socket`, `_open_socket`, `_new_for_domain_socket`, `_open_unix_socket`.
- **Dependencies/integration:** Called from generic transport opener in `dbus-transport.c`.
- **Risks/study notes:** Address parsing/validation happens in implementations; callers rely on strict `DBusTransportOpenResult` semantics.

## FILE: `sources/base-system/dbus/dbus/dbus-transport-unix.c`
- **Purpose:** UNIX-only transport extensions (`unixexec`, optional `launchd` handling).
- **Important symbols/config:** `_dbus_transport_open_unixexec`, `_dbus_transport_open_platform_specific`, `_dbus_transport_new_for_exec`.
- **Dependencies/integration:** Builds on socket transport constructor and sysdeps unix exec/connect helpers.
- **Risks/study notes:** `unixexec` argv extraction from address keys is stringly-typed; launchd path resolution is compile-time gated and error mapping is nuanced.

## FILE: `sources/base-system/dbus/dbus/dbus-transport-unix.h`
- **Purpose:** UNIX transport extension declarations.
- **Important symbols/config:** `_dbus_transport_open_unixexec`.
- **Dependencies/integration:** Pulled by core transport opener on non-Windows builds.
- **Risks/study notes:** Minimal header; behavior lives entirely in `.c`.

## FILE: `sources/base-system/dbus/dbus/dbus-transport-win.c`
- **Purpose:** Windows platform-specific transport opener stub.
- **Important symbols/config:** `_dbus_transport_open_platform_specific()` currently returns `DBUS_TRANSPORT_OPEN_NOT_HANDLED`.
- **Dependencies/integration:** Participates in opener chain from `dbus-transport.c`.
- **Risks/study notes:** No Windows-specific methods implemented here; feature parity relies on generic/socket methods elsewhere.

## FILE: `sources/base-system/dbus/dbus/dbus-transport-win.h`
- **Purpose:** Placeholder header for Windows transport module.
- **Important symbols/config:** No transport-specific declarations beyond include guards and C linkage.
- **Dependencies/integration:** Structural parity with unix counterpart.
- **Risks/study notes:** Empty surface can hide missing platform specialization expectations.

## FILE: `sources/base-system/dbus/dbus/dbus-transport.c`
- **Purpose:** Core transport lifecycle, address opening dispatch, authentication finalization, message queue handoff, and policy hooks.
- **Important symbols/config:** `open_funcs[]` chain, `_dbus_transport_open`, `_dbus_transport_try_to_authenticate`, limits/counters (`max_live_messages_*`), user authorization callbacks.
- **Dependencies/integration:** Central glue between connection, auth, message loader, credentials, and concrete transport vtables.
- **Risks/study notes:** User auth callbacks temporarily drop connection lock (reentrancy risk); high coupling means regressions ripple broadly. Code review hotspot: `auth_via_windows_user_function` uses `transport->unix_user_data` for `windows_user_data` local assignment, which appears inconsistent.

## FILE: `sources/base-system/dbus/dbus/dbus-transport.h`
- **Purpose:** Internal API surface for `DBusTransport` operations and connection-facing controls.
- **Important symbols/config:** Lifecycle/auth methods, watch/iteration methods, max-size/max-fd tunables, identity query APIs, pending-fd callback hooks.
- **Dependencies/integration:** Included by internals (not public API).
- **Risks/study notes:** Large surface area with mixed ownership/error conventions; call ordering expectations are enforced mostly by assertions.

## FILE: `sources/base-system/dbus/dbus/dbus-types.h`
- **Purpose:** Defines core primitive DBus types and value container union.
- **Important symbols/config:** `dbus_bool_t` fixed to 32-bit, `DBus8ByteStruct`, `DBusBasicValue`.
- **Dependencies/integration:** Fundamental include for public API type consistency across platforms/wire format.
- **Risks/study notes:** The 32-bit boolean size is protocol-critical; any ABI drift here is catastrophic.

## FILE: `sources/base-system/dbus/dbus/dbus-userdb-util.c`
- **Purpose:** Unix user/group lookup utilities and console-user checks built on user DB cache layer.
- **Important symbols/config:** `_dbus_is_console_user`, `_dbus_get_user_id(_and_primary_group)`, `_dbus_get_group_id`, `_dbus_groups_from_uid`; optional `systemd/elogind` seat checks.
- **Dependencies/integration:** Uses `dbus-userdb` lock/cache APIs plus sysdeps/stat and optional login-daemon APIs.
- **Risks/study notes:** Several paths collapse distinct failures into generic false/oom; correctness depends on holding/releasing global user DB lock in all paths.

## FILE: `sources/base-system/dbus/dbus/dbus-userdb.c`
- **Purpose:** Implements cached user/group database abstraction and global system DB lifecycle.
- **Important symbols/config:** `DBusUserDatabase` hash tables, ref/unref flows, `init_system_db`, lock helpers, `process_username/homedir` cached globals.
- **Dependencies/integration:** Uses hash tables, sysdeps identity (`_dbus_getuid`), shutdown hooks, credentials parsing.
- **Risks/study notes:** Global mutable state protected by `_DBUS_LOCK(system_users)`; misuse can deadlock or race. `HOME` env fast-path for current user is pragmatic but trust-sensitive.

## FILE: `sources/base-system/dbus/dbus/dbus-userdb.h`
- **Purpose:** Header for user DB APIs, with optional private struct exposure under `DBUS_USERDB_INCLUDES_PRIVATE`.
- **Important symbols/config:** Lookup/lock/getters, console-user and numeric parsing helpers; private structs and hash-table-facing functions gated by macro.
- **Dependencies/integration:** Unix-only (`#error` on Windows), consumed by userdb and related sysdeps/auth code.
- **Risks/study notes:** Dual public/private modes mean include-order and macro discipline matter.

## FILE: `sources/base-system/dbus/dbus/dbus-uuidgen.c`
- **Purpose:** Internal implementation used by `dbus-uuidgen` tool to read/create UUIDs.
- **Important symbols/config:** `_dbus_get_uuid` (from file or machine-id), `_dbus_create_uuid`, helper `return_uuid` (encode GUID to string).
- **Dependencies/integration:** Uses UUID read/generate helpers from libdbus internals and `DBusString`.
- **Risks/study notes:** Non-Windows only; error handling is straightforward but memory allocation failures propagate through multiple helper layers.

## FILE: `sources/base-system/dbus/dbus/dbus-uuidgen.h`
- **Purpose:** Internal declarations for UUID helper functions used by `dbus-uuidgen`.
- **Important symbols/config:** `_dbus_get_uuid`, `_dbus_create_uuid`; guarded against inclusion from public `dbus.h`.
- **Dependencies/integration:** Internal-only header tied to uuidgen implementation.
- **Risks/study notes:** Not ABI-stable by design (commented in `.c`); callers outside intended binary are fragile.

