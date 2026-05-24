# Research: sources/multimedia/wireplumber/tests/common/base-test-fixture.h

Source group: `group-026391-fa1ad36042af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/tests/common/base-test-fixture.h`

**Purpose**
- Defines a reusable WirePlumber test fixture that boots an in-process PipeWire test server, creates one or two `WpCore` instances, manages a dedicated GLib main loop/context, and provides consistent setup/teardown behavior for async tests.

**Important symbols / configuration**
- `WpBaseTestFlags`
- `WP_BASE_TEST_FLAG_CLIENT_CORE`: also create a second “client” core.
- `WP_BASE_TEST_FLAG_DONT_CONNECT`: skip automatic `WP_CORE_FEATURE_CONNECTED` activation.
- `WpBaseTestFixture`: holds `WpTestServer`, loop/context, timeout source, `core`, optional `client_core`, optional `conf_file`.
- Safety callbacks:
- `timeout_callback`: fails test after 8s watchdog and quits loop.
- `disconnected_callback`: fails test if either core disconnects unexpectedly.
- Async helpers:
- `on_core_connected`, `test_core_done_cb`, `test_object_activate_finish_cb`.
- Utility helpers:
- `test_ensure_object_manager_is_installed` waits for OM installation.
- `test_is_spa_lib_installed` probes SPA factory availability using test server context.

**Dependencies**
- Internal headers: `test-server.h`, `test-log.h`.
- WirePlumber API: `wp/wp.h` (`WpCore`, `WpObject`, `WpObjectManager`, `WpConf`, async activation/sync).
- GLib/GObject main loop and test/assert APIs.
- PipeWire SPA handle load/unload APIs (via server context).

**Integration role**
- Core harness used by unit/integration tests to standardize lifecycle:
1. Start isolated PipeWire server.
2. Create thread-default `GMainContext`.
3. Connect WirePlumber cores to that server.
4. Run async operations deterministically via `g_main_loop_run`.
5. Flush pending operations (`wp_core_sync`) before disconnect and destroy.

**Risks / edge cases**
- Global 8s timeout can be flaky on slow CI.
- Teardown depends on connection state; failures before expected sync/disconnect may cascade.
- `conf_file` override changes runtime behavior; missing/invalid file hard-fails setup.
- Shared loop quit points (`on_core_connected`, sync callbacks) assume one in-flight awaited operation at a time.

**Study notes**
- Good reference for GLib async test patterns with explicit loop pumping.
- Demonstrates disciplined cleanup order: sync → disconnect → drain context → free resources.
- `WP_BASE_TEST_FLAG_DONT_CONNECT` is useful when testing pre-connection behavior/state transitions.

---

## `sources/multimedia/wireplumber/tests/common/test-log.h`

**Purpose**
- Declares a local WirePlumber log topic for tests.

**Important symbols / configuration**
- `WP_DEFINE_LOCAL_LOG_TOPIC("tests")`: binds logging in these test helpers to a `"tests"` topic.

**Dependencies**
- `wp/wp.h` macro/log framework.

**Integration role**
- Enables consistent logging from test utilities and fixtures (`wp_critical`, etc.) with a test-specific topic namespace.

**Risks / edge cases**
- Minimal; mostly compile-time macro wiring.
- Behavior depends on WirePlumber log configuration at runtime.

**Study notes**
- Keep included where test-side `wp_*` logging macros are used to preserve topic tagging.

---

## `sources/multimedia/wireplumber/tests/common/test-server.h`

**Purpose**
- Provides a lightweight in-process PipeWire server abstraction for tests (`WpTestServer`) with setup/teardown and lock helpers.

**Important symbols / configuration**
- `WpTestServer` fields:
- `name`: unique core name (`wp-test-server-<pid>-<rand>`).
- `thread_loop`: PipeWire thread loop.
- `context`: PipeWire context bound to that loop.
- `wp_test_server_setup`:
- Creates properties with `PW_KEY_CORE_DAEMON=1`, `PW_KEY_CORE_NAME=<name>`.
- Creates context and loads `libpipewire-module-access`.
- Starts thread loop.
- `wp_test_server_teardown`:
- Stops loop, destroys context/loop, frees name.
- Locker helpers:
- `wp_test_server_locker_new/free` wrap `pw_thread_loop_lock/unlock`.
- `G_DEFINE_AUTOPTR_CLEANUP_FUNC` enables RAII-style lock release.

**Dependencies**
- PipeWire headers/APIs (`pipewire.h`, `impl.h`, context/module/thread loop).
- GLib (`gchar`, allocation helpers, autoptr cleanup macro).
- POSIX `getpid()` and random (`g_random_int`).

**Integration role**
- Supplies isolated server endpoint used by `base-test-fixture.h` via `PW_KEY_REMOTE_NAME`.
- Supports safe server-thread critical sections through locker autoptr in tests that need direct context access.

**Risks / edge cases**
- `pw_context_load_module(...access...)` return value is not checked; module load failures may surface later.
- Randomized name collision is unlikely but theoretically possible.
- Thread loop start/stop failures are not explicitly asserted here.

**Study notes**
- Clean minimal pattern for embedding PipeWire server in tests.
- Autoptr locker pattern is useful for avoiding leaked locks in early-return/error paths.

