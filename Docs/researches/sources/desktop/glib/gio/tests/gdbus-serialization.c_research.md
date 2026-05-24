# Research: sources/desktop/glib/gio/tests/gdbus-serialization.c

Source group: `group-009795-619f8d298383`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/tests/gdbus-serialization.c`
- **Purpose:** Regression suite for GDBus message serialization/deserialization correctness, wire compatibility with `libdbus-1`, and robust rejection of malformed D-Bus blobs.
- **Important symbols/config:** `append_gv_to_dbus_iter()`, `append_gv_to_dbus_message()`, `dbus_1_message_print()`, `get_and_check_serialization()`, extensive `test_message_serialize_*` and `test_message_parse_*` cases; enforces locale `"C"` for stable formatting.
- **Dependencies:** GLib/GIO (`GVariant`, `GDBusMessage`, test APIs), `dbus/dbus.h` (`DBusMessage`, demarshal/marshal), platform-gated `DBUS_TYPE_UNIX_FD`.
- **Integration role:** Validates GDBus wire output against `libdbus` parser, round-trips body integrity, and checks protocol validation paths (headers, type signatures, recursion depth, truncation, empty tuple rejection, required headers).
- **Risks:** Tests assert exact error strings and structural text dumps (brittle to message wording changes); deep nesting tests depend on internal recursion limits; manual byte arrays are easy to break when protocol assumptions change.
- **Study notes:** Start with `get_and_check_serialization()` to understand the core invariant; then read malformed-blob tests (non-signature header, deep nesting, truncated) for security-hardening intent.

## `sources/desktop/glib/gio/tests/gdbus-server-auth.c`
- **Purpose:** Exercises GDBus server authentication/authorization behavior across mechanisms (`EXTERNAL`, `ANONYMOUS`, `DBUS_COOKIE_SHA1`), transports (Unix/TCP/abstract), and libdbus interop.
- **Important symbols/config:** `InteropFlags`, mechanism filters (`allow_*_cb`), `authorize_any_authenticated_peer_cb`, `whoami_filter_cb` method responder, main driver `do_test_server_auth()`, plus `test_server_path_in_use()`.
- **Dependencies:** GIO D-Bus server/client APIs, credentials private feature macros (`gcredentialsprivate.h`), optional `HAVE_DBUS1` path using raw libdbus calls, Unix-specific credential assertions.
- **Integration role:** Confirms negotiated auth mechanism behavior and peer credential visibility (uid/pid) for both GDBus and libdbus clients; checks address binding error path (`G_IO_ERROR_ADDRESS_IN_USE`).
- **Risks:** Platform-conditional credential semantics can vary; uses environment mutation (`HOME`) for libdbus keyrings (not thread-safe, noted in comments); async waiting loops can expose race-related flakes.
- **Study notes:** Focus on `assert_expected_uid_pid()` for platform policy and on observer signal wiring in `do_test_server_auth()` for auth decision flow.

## `sources/desktop/glib/gio/tests/gdbus-sessionbus.c`
- **Purpose:** Shared helper to bring up/stop/tear down a singleton `GTestDBus` session bus for tests.
- **Important symbols/config:** `singleton` global, `session_bus_up()/stop()/down()/run()/get_address()`, service dir discovery via `g_test_build_filename(..., "services", ...)`.
- **Dependencies:** GIO test bus APIs, canonical path resolution; uses deprecation-ignore guards for compatibility.
- **Integration role:** Standardizes private bus lifecycle for multiple GDBus test binaries.
- **Risks:** Global singleton means call ordering matters; assertions enforce strict lifecycle.
- **Study notes:** Pair this with `gdbus-sessionbus.h`; many tests rely on `session_bus_run()` instead of `g_test_run()` directly.

## `sources/desktop/glib/gio/tests/gdbus-sessionbus.h`
- **Purpose:** Public test-helper interface for session bus lifecycle.
- **Important symbols/config:** Declarations for `session_bus_up`, `session_bus_stop`, `session_bus_down`, `session_bus_run`, `session_bus_get_address`.
- **Dependencies:** `<gio/gio.h>` and GLib declaration guards (`G_BEGIN_DECLS`/`G_END_DECLS`).
- **Integration role:** Contract used by test files needing private session bus orchestration.
- **Risks:** Minimal; primarily ABI/compile contract.
- **Study notes:** This header is intentionally thin; behavior is defined entirely in `gdbus-sessionbus.c`.

## `sources/desktop/glib/gio/tests/gdbus-subscribe.c`
- **Purpose:** Scenario-driven validation of signal subscription semantics and spoofing resistance for `GDBusConnection` and `GDBusProxy`.
- **Important symbols/config:** `TestPlan`/`TestStep` DSL, sender roles (`TEST_CONN_*`), modes (`SUBSCRIPTION_MODE_CONN/PROXY/PARALLEL`), plans like `plan_limit_by_unique_name`, `plan_limit_to_message_bus`, and immediate-unsubscribe regression.
- **Dependencies:** GIO D-Bus APIs, internal test utilities (`gdbusprivate.h`, `gdbus-tests.h`), session bus helpers, D-Bus constants (`DBUS_SERVICE_DBUS`, `NameOwnerChanged`).
- **Integration role:** Verifies filtering by sender/path/interface/member/arg0; validates behavior for broadcast vs unicast, name ownership changes, multiple overlapping matches, and synchronization via bus round-trips.
- **Risks:** Highly async and timing-sensitive; correctness depends on explicit sequencing (`connection_wait_for_bus()` and per-connection `Finished` signal); some behavior assumes message bus unique-name conventions.
- **Study notes:** Read `fixture_run_plan()` as the execution engine, then one plan at a time; compare expected receive counts (`received_by_conn/proxy`) with captured `ReceivedMessage.step`.

## `sources/desktop/glib/gio/tests/gdbus-test-codegen.c`
- **Purpose:** Comprehensive integration/regression tests for code generated by `gdbus-codegen` (skeletons, proxies, object manager client/server, naming, annotations, deprecations, threading, FD passing).
- **Important symbols/config:** Generated types (`FooiGen*`), handlers (`on_handle_*`), `check_bar_proxy()/check_bat_proxy()/check_authorize_proxy()`, `check_object_manager()`, version guards (`GLIB_VERSION_MIN_REQUIRED`), and `test_unix_fd_list()`.
- **Dependencies:** Generated headers, GLib/GIO D-Bus APIs, private helpers (`gdbusprivate.h`, `gdbus-tests.h`), session bus helper (`session_bus_run()`), Unix APIs (`dup`, `g_close`) for FD passing.
- **Integration role:** End-to-end verifies generated API surface and runtime behavior: method calls, signals, property propagation/coalescing, authorization hooks, object manager signal semantics, thread dispatch flags, introspection parity, and standalone interface-info output.
- **Risks:** Large and stateful; many assertions on exact sequencing and property notifications can be fragile; compile-time version branching means behavior differs by build configuration; thread-based checks can be environment-sensitive.
- **Study notes:** Use test entry points in `main()` to segment scope; `check_object_manager()` is the densest part and effectively a protocol/state-machine test.

## `sources/desktop/glib/gio/tests/gdbus-test-fixture.c`
- **Purpose:** Simple fixture-based test ensuring `GTestDBus` setup/teardown and service activation remain reliable across repeated cycles.
- **Important symbols/config:** `TestFixture` (`GTestDBus*`, `GDBusObjectManager*`), `fixture_setup/teardown`, `test_gtest_dbus` asserting exactly 10 exported objects.
- **Dependencies:** Generated object-manager client (`objectmanager-gen.h`), GTestDBus service-dir setup (`services` build dir), GDBus object manager APIs.
- **Integration role:** Smoke test for in-tree object-manager example service activation and repeatable private bus lifecycle.
- **Risks:** Assumes service exports exactly 10 objects; brittle if example service changes.
- **Study notes:** Good minimal reference for writing isolated D-Bus fixture tests with auto-activation.

## `sources/desktop/glib/gio/tests/gdbus-tests.c`
- **Purpose:** Shared low-level test utilities for asynchronous GDBus assertions and synchronization.
- **Important symbols/config:** `_g_assert_property_notify_run()`, `_g_assert_signal_received_run()`, `connection_wait_for_bus()`, `_g_bus_get_priv()`, `ensure_gdbus_testserver_up()`.
- **Dependencies:** GLib main loop/context/sources, GIO D-Bus sync calls, `gdbusprivate.h`, watcher APIs (`g_bus_watch_name_on_connection`).
- **Integration role:** Provides deterministic wait primitives (notify/signal with timeout), a bus sequence-point helper (`GetId` round-trip), and helper to open private bus connections for tests.
- **Risks:** Timeout-based helpers can fail under very slow CI; assumes message bus in-order processing for sequencing guarantees.
- **Study notes:** This file explains many synchronization patterns used by other tests; `connection_wait_for_bus()` is central to avoiding flaky ordering assumptions.

