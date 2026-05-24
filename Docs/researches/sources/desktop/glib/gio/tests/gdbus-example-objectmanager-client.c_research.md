# Research: sources/desktop/glib/gio/tests/gdbus-example-objectmanager-client.c

Source group: `group-009793-ebc1f50a82c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/tests/gdbus-connection-loss.c`
- **Purpose:** Regression test for connection-loss behavior: in-flight async D-Bus calls must fail with `G_IO_ERROR_CLOSED` when bus disappears (not local timeout).
- **Important symbols/config:** Global `GDBusConnection *c`, `GMainLoop *loop`; `sleep_cb()`, `on_timeout()`; `g_dbus_connection_set_exit_on_close(c, FALSE)`; test path `/gdbus/connection-loss`.
- **Dependencies:** `gio/gio.h`; test harness helpers from `gdbus-tests.h` (`session_bus_up/stop/down`, `ensure_gdbus_testserver_up`).
- **Integration role:** Validates GLib’s client-side error semantics during abrupt bus teardown.
- **Risks:** Timing-sensitive (`g_timeout_add(100ms)`), relies on external helper server startup and deterministic loop wakeups.
- **Study notes:** Compare against timeout tests to understand distinction between transport close vs call timeout.

## `sources/desktop/glib/gio/tests/gdbus-connection-slow.c`
- **Purpose:** Stress tests for slow/ordering-sensitive paths: flush correctness and large fragmented messages.
- **Important symbols/config:** `WAIT_FOR_FLUSH_MSEC`, `test_connection_flush()`, helper executable `gdbus-connection-flush-helper`; large payload constants `LARGE_MESSAGE_STRING_LENGTH` (20 MiB), `LARGE_MESSAGE_TIMEOUT_SECONDS`.
- **Dependencies:** Session bus helpers, subprocess spawn APIs, signal subscription APIs, name watcher APIs.
- **Integration role:** Ensures bus match-rule propagation and payload handling stay reliable under heavy/slow conditions.
- **Risks:** High runtime/memory pressure; race prevention uses explicit bus round-trip (`connection_wait_for_bus()`), still sensitive to slow CI.
- **Study notes:** Good reference for “wait until match rules active before expecting signals.”

## `sources/desktop/glib/gio/tests/gdbus-connection.c`
- **Purpose:** Broad conformance suite for `GDBusConnection` lifecycle, messaging, signals, filters, serial tracking, cancellation, and basic properties.
- **Important symbols/config:** Tests include `/bus-failure`, `/basic`, `/life-cycle`, `/send`, `/signals`, `/signal-match-rules`, `/filter`, `/serials`, `/cancel`; helper structs `FilterData`, `FilterEffects`; private API `_g_bus_get_priv`.
- **Dependencies:** `gio`, internal `gdbusprivate.h`, test helpers in `gdbus-tests.h`, multithreading (`GThread`), async queues.
- **Integration role:** Core behavioral safety net for connection API semantics and regressions (including thread/lock-sensitive checks).
- **Risks:** Many timing and race-sensitive paths; uses global loop and shared bus, so isolation/order matter.
- **Study notes:** This is the primary map of expected `GDBusConnection` behavior in edge conditions.

## `sources/desktop/glib/gio/tests/gdbus-daemon.c`
- **Purpose:** Minimal test daemon executable wrapping internal `GDBusDaemon`.
- **Important symbols/config:** CLI options `--address`, `--config-file` (compat no-op), `--print-address`, `--print-env`; `_g_dbus_daemon_new()`, `_g_dbus_daemon_get_address()`.
- **Dependencies:** `gdbusdaemon.h`, GLib option parsing and main loop.
- **Integration role:** Utility binary for tests expecting a controllable bus-like service process.
- **Risks:** Limited argument validation; process runs indefinitely until externally terminated.
- **Study notes:** Useful as harness plumbing, not as protocol-logic test.

## `sources/desktop/glib/gio/tests/gdbus-error.c`
- **Purpose:** Verifies mapping between D-Bus error names and `GError` domains/codes, including unmapped and custom-registered domains.
- **Important symbols/config:** `check_registered_error()`, `check_unregistered_error()`, `check_transparent_gerror()`, `g_dbus_error_register_error_domain()`, `GDBusErrorEntry test_error_entries[]`.
- **Dependencies:** `gio/gio.h`, `gdbusprivate.h`.
- **Integration role:** Ensures stable error round-tripping across transport boundaries.
- **Risks:** Assumes canonical mappings remain unchanged; custom registration lifecycle correctness is crucial.
- **Study notes:** Strong reference for when to expect `G_IO_ERROR_DBUS_ERROR` fallback vs specific `G_DBUS_ERROR_*`.

## `sources/desktop/glib/gio/tests/gdbus-example-export.c`
- **Purpose:** Example service exporting a custom `GObject` over D-Bus with method/property handlers and `PropertiesChanged` signaling.
- **Important symbols/config:** `MyObject` type (`count`, `name`), introspection XML for `org.myorg.MyObject`, vtable handlers, `send_property_change()`.
- **Dependencies:** `gio`, GObject property system, bus name ownership via `g_bus_own_name`.
- **Integration role:** Demonstrates manual object export pattern without generated code.
- **Risks:** Manually emitting property change signals can drift from actual property state if not kept consistent.
- **Study notes:** Good starter for hand-written vtable-based service implementations.

## `sources/desktop/glib/gio/tests/gdbus-example-objectmanager-client.c`
- **Purpose:** Example client for `GDBusObjectManagerClient` and generated proxy types.
- **Important symbols/config:** `example_object_manager_client_new_for_bus_sync()`, handlers for object add/remove, name-owner changes, interface property changes.
- **Dependencies:** Generated headers `gdbus-object-manager-example/objectmanager-gen.h`.
- **Integration role:** Shows idiomatic object-manager consumption and dynamic topology observation.
- **Risks:** Output-only sample; no reconnect/backoff strategy.
- **Study notes:** Useful for understanding generated `ExampleObject`/`ExampleAnimal` proxy layering.

## `sources/desktop/glib/gio/tests/gdbus-example-objectmanager-server.c`
- **Purpose:** Example object-manager server exporting multiple skeleton objects and interfaces.
- **Important symbols/config:** Global `GDBusObjectManagerServer *manager`; `on_animal_poke()` error paths; exports `/example/Animals/000..009` with optional `Cat` interface on odd indices.
- **Dependencies:** Generated skeletons (`ExampleObjectSkeleton`, `ExampleAnimal`, `ExampleCat`), `g_bus_own_name`.
- **Integration role:** Companion to client example; demonstrates server-side object graph publication.
- **Risks:** Global manager lifetime tied to process loop; simplistic error model.
- **Study notes:** Clear reference for skeleton-based method completion (`example_animal_complete_poke`).

## `sources/desktop/glib/gio/tests/gdbus-example-own-name.c`
- **Purpose:** Minimal CLI example for claiming a bus name.
- **Important symbols/config:** Options `--name`, `--replace`, `--allow-replacement`; callbacks `on_bus_acquired`, `on_name_acquired`, `on_name_lost`.
- **Dependencies:** GLib option parsing, `g_bus_own_name`.
- **Integration role:** Demonstrates ownership flags and lifecycle callbacks.
- **Risks:** No shutdown path besides external termination; no object export in callback.
- **Study notes:** Useful baseline for name arbitration behavior.

## `sources/desktop/glib/gio/tests/gdbus-example-peer.c`
- **Purpose:** Peer-to-peer D-Bus example supporting server/client modes over explicit addresses.
- **Important symbols/config:** Introspection for `org.gtk.GDBus.TestPeerInterface`; auth observer callbacks `allow_mechanism_cb`, `authorize_authenticated_peer_cb`; optional `--allow-anonymous`.
- **Dependencies:** `GDBusServer`, `GDBusConnection` for address-based transport, credentials APIs.
- **Integration role:** Demonstrates non-bus D-Bus transport/auth flows.
- **Risks:** Demo deliberately permissive auth in some paths; production servers should tighten mechanism/authorization.
- **Study notes:** Good guide for credentials-aware server setup and method registration on per-connection basis.

## `sources/desktop/glib/gio/tests/gdbus-example-proxy-subclass.c`
- **Purpose:** Demonstrates subclassing `GDBusProxy` into typed client API (`AccountsUser`).
- **Important symbols/config:** Custom properties (`user-name`, `real-name`, `automatic-login`), custom signal `changed`, overrides `g_signal` and `g_properties_changed`, sync/async method wrappers for `Frobnicate`.
- **Dependencies:** `gio`, parsed introspection XML, async init pattern with `g_async_initable_new_async`.
- **Integration role:** Shows manual alternative to codegen for typed proxy APIs.
- **Risks:** Getter helpers return string pointers derived from temporary `GVariant` lifetimes; in real code this pattern requires care.
- **Study notes:** Valuable for proxy subclass architecture, but inspect memory/lifetime handling critically.

## `sources/desktop/glib/gio/tests/gdbus-example-server.c`
- **Purpose:** Feature-rich sample server for methods, signals, properties, errors, and Unix FD passing.
- **Important symbols/config:** Interface `org.gtk.GDBus.TestInterface`; methods `HelloWorld`, `EmitSignal`, `GimmeStdout`; properties including intentional read/write error cases; periodic `Foo`/`Bar` toggling via timeout.
- **Dependencies:** `gio`, optional Unix FD APIs (`gunixfdlist`, `STDOUT_FILENO`), bus name ownership.
- **Integration role:** Canonical sample service used by several companion client examples/tests.
- **Risks:** Global mutable state (`_global_title`, `swap_a_and_b`); demo error behavior intentionally atypical.
- **Study notes:** Good end-to-end example of manual `PropertiesChanged` emission and custom DBus errors.

## `sources/desktop/glib/gio/tests/gdbus-example-subtree.c`
- **Purpose:** Demonstrates subtree export (`g_dbus_connection_register_subtree`) with dynamic introspection/dispatch.
- **Important symbols/config:** Interfaces Manager/Block/Partition; `subtree_enumerate/introspect/dispatch`; per-node behavior from object-path suffix (`sda`, `sda1`, etc.).
- **Dependencies:** `gio`, introspection XML parsing, subtree vtable API.
- **Integration role:** Shows scalable object hierarchies without explicit per-object registration.
- **Risks:** `block_set_property()` is intentionally unimplemented (`g_assert_not_reached()`); unsuitable as production pattern.
- **Study notes:** Key file for understanding subtree dispatch semantics and node/interface selection.

## `sources/desktop/glib/gio/tests/gdbus-example-unix-fd-client.c`
- **Purpose:** Client sample requesting server stdout file descriptor and writing to it.
- **Important symbols/config:** `get_server_stdout()` via raw `GDBusMessage`, extracts `GUnixFDList` index `0`; name watch on `org.gtk.GDBus.TestServer`.
- **Dependencies:** Unix-specific headers (`unistd.h`, `gio/gunixfdlist.h`), server support from example-server.
- **Integration role:** Companion demo for FD passing (`GimmeStdout` method).
- **Risks:** Assumes FD passing supported and first fd entry valid; exits process in callbacks.
- **Study notes:** Useful low-level example of message-with-reply and FD list extraction.

## `sources/desktop/glib/gio/tests/gdbus-example-watch-name.c`
- **Purpose:** CLI example for watching bus-name ownership changes.
- **Important symbols/config:** Options `--name`, `--system-bus`, `--auto-start`; callbacks print appeared/vanished events.
- **Dependencies:** `g_bus_watch_name`, `GMainLoop`, option parser.
- **Integration role:** Minimal observability utility for service liveness/ownership.
- **Risks:** Purely informational; no event debouncing or richer state tracking.
- **Study notes:** Clean reference for watcher flags and bus selection.

## `sources/desktop/glib/gio/tests/gdbus-example-watch-proxy.c`
- **Purpose:** Watches a remote object through `GDBusProxy`, printing signals and property-change activity.
- **Important symbols/config:** Options for bus/name/path/interface and flags `--no-auto-start`, `--no-properties`; handlers `on_properties_changed`, `on_signal`, `notify::g-name-owner`.
- **Dependencies:** Proxy creation API `g_dbus_proxy_new_for_bus_sync`, `g_variant_print`.
- **Integration role:** Diagnostic client for proxy behavior under owner churn.
- **Risks:** Verbose output and no filtering may overwhelm for chatty interfaces.
- **Study notes:** Useful for understanding inert-vs-active proxy state (`g-name-owner`).

## `sources/desktop/glib/gio/tests/gdbus-exit-on-close.c`
- **Purpose:** Validates `exit-on-close` semantics across explicit true/false/default and local vs remote close initiators.
- **Important symbols/config:** `TestData cases[]`; subprocess-based assertions with `g_test_trap_subprocess`; callbacks `closed_cb`, `close_async_cb`.
- **Dependencies:** `gdbusprivate.h`, `gdbus-tests.h`, session bus lifecycle helpers.
- **Integration role:** Guards process-exit behavior contract when D-Bus connection closes.
- **Risks:** Behavior is race-sensitive by design; uses delayed quit to let implicit process-exit win.
- **Study notes:** Important for applications embedding GLib main loops where unexpected process exit is critical.

## `sources/desktop/glib/gio/tests/gdbus-export.c`
- **Purpose:** Comprehensive export/registration test suite: object registration, subtree registration, introspection correctness, properties dispatch, closure APIs, and unregistration races.
- **Important symbols/config:** Static interface metadata (`foo_interface_info`, `bar_interface_info`, `dyna_interface_info`); helpers `get_nodes_at()`, `has_interface()`, `count_interfaces()`; tests for threaded unregistration race (issue `#2400`).
- **Dependencies:** `gdbus-tests.h`, `gdbusprivate.h`, session bus test harness, threading, async proxy calls.
- **Integration role:** Primary regression coverage for server-side dispatch and hierarchy behavior in `GDBusConnection`.
- **Risks:** Large, timing-heavy, multi-threaded; some expectations differ for closure APIs (`check_remote_errors` toggle); includes known flaky race reproduction logic with skip path.
- **Study notes:** Best source in this set for deep internals of object/subtree registration semantics and introspection-driven validation.

