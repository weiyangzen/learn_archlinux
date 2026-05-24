# Research: sources/desktop/glib/gio/tests/gdbus-proxy-well-known-name.c

Source group: `group-009794-e1223a6ec07c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/gio/tests/gdbus-introspection.c`
- **Purpose:** Validates GDBus introspection XML flow: runtime `Introspect` call parsing, parse→generate roundtrip stability, default arg directions, tolerance for extra XML/doc data, and invalid XML error handling.
- **Important symbols/config:** `test_introspection_parser()`, `test_generate()`, `test_default_direction()`, `test_extra_data()`, `test_invalid()`; shared `GMainLoop *loop`; `session_bus_run()` harness.
- **Dependencies:** `gio/gio.h`, GLib test APIs, internal helpers from `gdbus-tests.h` (`session_bus_*`, `_g_assert_property_notify`), DBus constants from `gdbusprivate.h`.
- **Integration role:** Guards parser/serializer behavior that proxy, interface, and property systems rely on for introspection metadata.
- **Risks:** Roundtrip asserts exact XML string equality (sensitive to serializer formatting changes); invalid vectors are narrow and don’t exhaust parser edge cases.
- **Study notes:** Good reference for expected defaults (`signal arg => out`, `method arg => in`) and for how GLib maps introspection nodes to `GDBus*Info` structures.

## FILE: `sources/desktop/glib/gio/tests/gdbus-message.c`
- **Purpose:** Tests core `GDBusMessage` behavior: lock immutability, copy semantics, and `g_dbus_message_bytes_needed()` framing validation.
- **Important symbols/config:** `message_lock()`, `message_copy()`, `message_bytes_needed()`; warning expectations via `g_test_expect_message()`.
- **Dependencies:** `gio/gio.h`, locale setup `setlocale(LC_ALL, "C")`.
- **Integration role:** Protects low-level message invariants used by higher-level connection/proxy code.
- **Risks:** In `message_copy()`, header comparison fetches `copy_val` from `m` again (not `copy`), reducing coverage for copy-header correctness.
- **Study notes:** `bytes_needed` vectors are useful for understanding endian/body/header-length overflow rejection paths.

## FILE: `sources/desktop/glib/gio/tests/gdbus-method-invocation.c`
- **Purpose:** Exercises `g_dbus_method_invocation_return_*()` behavior for valid and intentionally invalid return types, fd-list return handling, explicit D-Bus errors, and connection-close timing.
- **Important symbols/config:** Static `foo_interface_info` with methods/properties; `test_method_invocation_return_method_call()` dispatch; `calls[]` table with `tests_undefined_behaviour`.
- **Dependencies:** `gio/gio.h`, `gio/gunixfdlist.h`, session bus helpers from `gdbus-tests.h`.
- **Integration role:** Verifies runtime validation/warning paths for server-side method handlers and properties interface methods (`Get`, `Set`, `GetAll`).
- **Risks:** Relies on exact warning strings and async ordering; undefined-behavior cases are skipped unless `g_test_undefined()` is enabled.
- **Study notes:** Demonstrates `NO_REPLY_EXPECTED` testing pattern by issuing a callback-less call first, then a tracked async call.

## FILE: `sources/desktop/glib/gio/tests/gdbus-names.c`
- **Purpose:** Comprehensive tests for bus name ownership/watch semantics, callback ordering, replacement rules, cross-context watching, name validation, and object-path escaping.
- **Important symbols/config:** `OwnNameData`, `WatchNameData`, `WatchNameThreadData`; `test_bus_own_name()`, `test_bus_watch_name()`, `watch_with_different_context()`, `test_validate_names()`, `test_escape_object_path()`.
- **Dependencies:** `gio/gio.h`, `gdbus-tests.h` session bus controls and private connection helper `_g_bus_get_priv()`.
- **Integration role:** Validates core bus-name lifecycle APIs (`g_bus_own_name*`, `g_bus_watch_name*`) including closures variants and thread-default-context behavior.
- **Risks:** Highly timing/context sensitive; many loops depend on callback progress and may be flaky under unusual scheduler delays.
- **Study notes:** Includes regression coverage for historical issue `#604` (`bus-unwatch-early`) and good examples of `GMainContext` synchronization with threads.

## FILE: `sources/desktop/glib/gio/tests/gdbus-non-socket.c`
- **Purpose:** Verifies GDBus works over generic non-socket `GIOStream` transports (Unix path via bidi pipe-backed streams).
- **Important symbols/config:** Custom interface `org.gtk.GDBus.Pokee`; `test_non_socket()` with first child (server) + second child (client via `g_test_trap_fork()`).
- **Dependencies:** Unix-only helpers `test-pipe-unix.h`, `test-io-stream.h`; `G_DBUS_CONNECTION_FLAGS_DELAY_MESSAGE_PROCESSING` to avoid registration race.
- **Integration role:** Ensures transport abstraction correctness beyond standard socket connection classes.
- **Risks:** Fork + GLib main-context handling is fragile; uses deprecated trap-fork API and explicit process signaling.
- **Study notes:** Comments document why delayed processing is required (race before object registration).

## FILE: `sources/desktop/glib/gio/tests/gdbus-overflow.c`
- **Purpose:** Tests backpressure/queue behavior when producer emits many signals faster than transport can flush.
- **Important symbols/config:** Unix-only `OVERFLOW_NUM_SIGNALS=5000`, `OVERFLOW_TIMEOUT_SEC=10`; filter `overflow_filter_func()` counts sent/received messages atomically.
- **Dependencies:** `socketpair()`, `GSocketConnection`, `GDBusConnection` filters, shared `GMainLoop`.
- **Integration role:** Guards against losing queued messages when socket buffers fill (`EAGAIN` scenarios).
- **Risks:** Timing-based assertions (500ms checkpoint + timeout window) can be flaky on heavily loaded environments.
- **Study notes:** Confirms both “not all sent yet” mid-test and “all eventually delivered” end-state.

## FILE: `sources/desktop/glib/gio/tests/gdbus-peer-object-manager.c`
- **Purpose:** Tests `GDBusObjectManagerServer`/`Client` over peer-to-peer connections (not message bus).
- **Important symbols/config:** `MockInterface` (`GDBusInterfaceSkeleton` subclass) exposes read-only `Path` and `Number`; `test_object_manager()` runs for base path `"/objects"` and `"/"`.
- **Dependencies:** Unix `socketpair()`, async `g_dbus_connection_new()` completion callbacks, object manager APIs.
- **Integration role:** Verifies object manager discovery and cached property materialization works with `dbus_name = NULL` peer mode.
- **Risks:** Manual/generic property-building code in `mock_interface_get_properties()` duplicates logic that normally lives in framework internals.
- **Study notes:** Good minimal pattern for object-manager export/import without a bus daemon.

## FILE: `sources/desktop/glib/gio/tests/gdbus-peer.c`
- **Purpose:** Large peer-to-peer integration suite: server/client auth, method calls/signals/properties, fd passing (including large payload), credential checks, invalid-flag traps, delayed message processing, nonce-tcp, anonymous tcp, and codegen proxy/skeleton interoperability.
- **Important symbols/config:** `PeerData`, `DmpData`; shared globals (`server`, `service_loop`, `tmp_address`, `test_guid`); interface XML includes `OpenFileWithBigMessage` with `BIG_MESSAGE_ARRAY_SIZE` (1 MiB).
- **Dependencies:** GLib/GIO networking, Unix fd and credentials APIs, generated code from `gdbus-object-manager-example/objectmanager-gen.h`, session/thread coordination with `GMainContext` + `GCond`.
- **Integration role:** End-to-end stress/regression coverage for peer mode and transport/auth permutations (`unix:*`, `nonce-tcp`, `tcp` anonymous).
- **Risks:** Complex global/thread lifecycle and timing (usleep/yield/main-loop coordination) can hide intermittent races; many OS-conditional branches reduce uniform coverage.
- **Study notes:** Contains explicit regression intent references (for example issues `#2074`, `#1620`) and useful patterns for service threads with explicit thread-default contexts.

## FILE: `sources/desktop/glib/gio/tests/gdbus-proxy-threads.c`
- **Purpose:** Regression test for proxy lifecycle races under concurrent create/destroy plus rapid `NameOwnerChanged` churn.
- **Important symbols/config:** `N_THREADS`/`N_THREADS_MAX`, `N_REPEATS`, `N_RAPID_CYCLES`; async RequestName/ReleaseName ping-pong callbacks.
- **Dependencies:** Session bus helpers, multi-threaded proxy creation on shared `GDBusConnection`.
- **Integration role:** Stress-tests thread-safety of `GDBusProxy` signal dispatch and teardown interactions.
- **Risks:** Test intentionally leaves outstanding bus calls; comment notes it does not call `session_bus_down()` due completion-wait complexity.
- **Study notes:** Useful pattern for reproducing race bugs by alternating fast fire-and-forget cycles with occasional synchronized cycles.

## FILE: `sources/desktop/glib/gio/tests/gdbus-proxy-unique-name.c`
- **Purpose:** Verifies proxy behavior when targeting a unique owner name directly (instead of well-known name).
- **Important symbols/config:** `test_proxy_unique_name()` creates initial well-known proxy, extracts unique owner, then creates sync/async proxies against that unique name.
- **Dependencies:** `gdbus-testserver` spawned test service; helpers `_g_assert_property_notify()` and `_g_assert_signal_received()`.
- **Integration role:** Confirms name-owner and property cache semantics remain correct for unique-name addressing and service shutdown.
- **Risks:** Event-driven assertions depend on timely `notify::g-name-owner` and property update propagation.
- **Study notes:** Good comparison case versus well-known-name proxy tests.

## FILE: `sources/desktop/glib/gio/tests/gdbus-proxy-well-known-name.c`
- **Purpose:** Tests well-known-name proxy lifecycle across service absent/present/restart states for sync and async proxy construction.
- **Important symbols/config:** `test_proxy_well_known_name()` uses four proxies (`p`, `p2`, `ap`, `ap2`) to validate consistent cache behavior.
- **Dependencies:** Session bus + spawned `gdbus-testserver`; shared `GMainLoop`.
- **Integration role:** Verifies dynamic owner resolution and property cache repopulation on service restart.
- **Risks:** Relies on signal ordering (`g-name-owner` and properties-changed) and external helper timing.
- **Study notes:** Explicitly checks cache reset to initial property values after service restart.

## FILE: `sources/desktop/glib/gio/tests/gdbus-proxy.c`
- **Purpose:** Broad functional suite for `GDBusProxy`: method calls/timeouts/errors, property cache/update/invalidation, signal delivery ordering, expected-interface validation, async construction, flag behaviors (`DO_NOT_LOAD_PROPERTIES`, `DO_NOT_AUTO_START`, `NO_MATCH_RULE`).
- **Important symbols/config:** `test_methods()`, `test_properties()`, `test_signals()`, `test_expected_interface()`, `test_proxy_with_flags()`; custom expected interface XML (`frob_dbus_interface_xml`) intentionally mismatches some server definitions.
- **Dependencies:** `gdbus-tests.h` helpers; DBus match-rule management via direct `AddMatch`/`RemoveMatch`; Unix-only `kill_test_service()` uses `GetConnectionUnixProcessID`.
- **Integration role:** Central contract test for proxy semantics used across most higher-level consumers.
- **Risks:** Some coverage is gated by `g_test_undefined()` and exact warning text matching; disabled sections (`#if 0`) indicate known historical limitations.
- **Study notes:** Strong reference for subtle ordering: method reply can precede local signal dispatch in same-thread synchronous calls.

## FILE: `sources/desktop/glib/gio/tests/gdbus-sasl.c`
- **Purpose:** Validates server-side SASL/DBus auth handshake handling, especially `AUTH EXTERNAL` variants and malformed identity cases.
- **Important symbols/config:** `handshakes[]` scripted protocol transcripts; `encode_uid()` hex-encodes UID text per protocol; threaded server bootstrap in `ServerInfo`.
- **Dependencies:** Unix socket address (`g_unix_socket_address_new`), manual CRLF line I/O via `GDataInputStream`, credentials support macros (`G_CREDENTIALS_*_SUPPORTED`).
- **Integration role:** Low-level authentication interoperability/regression test independent of high-level proxy/method flows.
- **Risks:** Platform/macro-dependent handshake set; strict regex matching can be brittle if server response formatting changes.
- **Study notes:** Useful executable documentation of acceptable `EXTERNAL` dialogue variants (`AUTH EXTERNAL`, `DATA`, empty authz-id handling).

