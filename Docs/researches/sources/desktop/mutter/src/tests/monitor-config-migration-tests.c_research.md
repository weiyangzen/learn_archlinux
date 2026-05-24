# Research: sources/desktop/mutter/src/tests/monitor-config-migration-tests.c

Source group: `group-011652-eff00edc3fef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/meta-ref-test-utils.h`
- **Purpose:** Shared reftest utility API for image-based verification in tests.
- **Important symbols/config:** `MetaReftestFlag` (`NONE`, `UPDATE_REF`, `ENSURE_REF`), `MetaRefTestAdaptor` callback type, `meta_ref_test_verify(...)`.
- **Dependencies/integration:** Uses `cairo_surface_t` and GLib types; consumed by higher-level view reftest helpers.
- **Risks/study notes:** Flag semantics are central: `UPDATE_REF` mutates reference artifacts, `ENSURE_REF` only ensures missing refs.

## `sources/desktop/mutter/src/tests/meta-ref-test.c`
- **Purpose:** Captures rendered `ClutterStageView` output into Cairo surfaces and routes it to generic reftest verification; parses env-driven reference-update policy.
- **Important symbols/config:** `capture_view*`, `on_after_paint`, `meta_ref_test_verify_view(_undamaged)`, `meta_ref_test_determine_ref_test_flag()`. Env vars: `MUTTER_REF_TEST_UPDATE`, `MUTTER_REF_TEST_ENSURE_ONLY`; docs note `MESA_LOADER_DRIVER_OVERRIDE=swrast`.
- **Dependencies/integration:** Deeply tied to compositor/backend stack (`MetaBackend`, `MetaStage`, `MetaCompositor`, `ClutterStageView`, Cogl readback) and `meta_ref_test_verify()` from utils.
- **Risks:** Busy-looping main loop waits can hang if signals don’t fire; readback relies on view scale/rounding correctness; update mode asserts software rendering to avoid nondeterministic refs.
- **Study notes:** Distinguish “damaged” vs “undamaged” capture paths; understand update-rule matching via regex against `g_test_get_path()`.

## `sources/desktop/mutter/src/tests/meta-ref-test.h`
- **Purpose:** Public test-facing API for view reftest verification and update-flag resolution.
- **Important symbols/config:** `meta_ref_test_verify_view`, `meta_ref_test_verify_view_undamaged`, `meta_ref_test_determine_ref_test_flag`.
- **Dependencies/integration:** Includes Clutter view types and shared flag definitions from `meta-ref-test-utils.h`.
- **Risks/study notes:** API consumers must pass stable test names/sequence numbers to keep reference image naming deterministic.

## `sources/desktop/mutter/src/tests/meta-sensors-proxy-mock.c`
- **Purpose:** Controls a mocked `iio-sensors-proxy` over D-Bus for orientation/accelerometer tests.
- **Important symbols/config:** Singleton `meta_sensors_proxy_mock_get()`, property setters, `meta_sensors_proxy_mock_set_orientation()`, `meta_sensors_proxy_mock_wait_accelerometer_claimed()`.
- **Dependencies/integration:** System bus, Mutter mock manager service `org.gnome.Mutter.TestDBusMocksManager`, mocked service `net.hadess.SensorProxy` via `org.freedesktop.DBus.Mock`.
- **Risks:** Synchronous/looped async waits can block forever on mock/service misconfiguration; global singleton has shared-state coupling across tests.
- **Study notes:** Lifecycle is automatic: start template on first get, stop template on proxy cleanup via `g_object_set_data_full`.

## `sources/desktop/mutter/src/tests/meta-sensors-proxy-mock.h`
- **Purpose:** Header for the sensor-proxy mock helper.
- **Important symbols/config:** `typedef GDBusProxy MetaSensorsProxyMock`, autoptr cleanup macro, exported get/set/wait helpers.
- **Dependencies/integration:** Depends on `MetaOrientation`.
- **Risks/study notes:** API intentionally low-level (`set_property` accepts arbitrary `GVariant`) so callers must provide correct schema/types.

## `sources/desktop/mutter/src/tests/meta-test-monitor.c`
- **Purpose:** Small GObject wrapper around a test-created `MetaVirtualMonitor`.
- **Important symbols/config:** `MetaTestMonitor`, `meta_test_monitor_new(...)`, `meta_test_monitor_destroy(...)`.
- **Dependencies/integration:** Uses backend monitor manager virtual monitor creation, then schedules monitor reload via idle callback.
- **Risks:** Reload is deferred (`g_idle_add_once`), so tests may need synchronization before asserting topology.
- **Study notes:** Serial IDs are auto-generated (`0x10000+`) to avoid collisions in repeated test setups.

## `sources/desktop/mutter/src/tests/meta-test-shell.c`
- **Purpose:** Test plugin implementing shell/compositor effects (map/minimize/destroy/workspace switch/tile preview/background handling) with controllable behavior.
- **Important symbols/config:** `MetaTestShell` (`MetaPlugin` subclass), animation duration table, option property `"show-stage"`, `meta_test_shell_disable_animations`, `meta_test_shell_set_background_color`.
- **Dependencies/integration:** Hooks into `MetaPluginClass` virtual methods; operates on compositor window actors/stage, monitor-manager signals, overlay key handling.
- **Risks:** Complex actor reparenting during workspace-switch effects can leak/break ordering if interrupted; multiple async timelines/idle callbacks increase race sensitivity.
- **Study notes:** Actor-private qdata tracks original parent and active timelines; `kill_*` paths are important for deterministic teardown in tests.

## `sources/desktop/mutter/src/tests/meta-test-shell.h`
- **Purpose:** Public declaration of the test shell plugin type and tuning helpers.
- **Important symbols/config:** `META_TYPE_TEST_SHELL`, `meta_test_shell_set_background_color`, `meta_test_shell_disable_animations`.
- **Dependencies/integration:** Extends `MetaPlugin`.
- **Risks/study notes:** Minimal API intentionally exposes only deterministic test controls (color and animation disable).

## `sources/desktop/mutter/src/tests/meta-test-utils-private.h`
- **Purpose:** Private extension header for internal test utility initialization.
- **Important symbols/config:** `meta_ensure_test_client_path(argc, argv)`.
- **Dependencies/integration:** Included by `meta-test-utils.c`.
- **Risks/study notes:** Must be called early so client subprocess launching resolves executable path correctly.

## `sources/desktop/mutter/src/tests/meta-test-utils.c`
- **Purpose:** Core shared test harness utilities: test-client process IPC, X11 async waiter, monitor helpers, paint/update waits, subprocess command watchers, cursor/effect synchronization.
- **Important symbols/config:** `MetaTestClient`, `MetaAsyncWaiter`, command helpers (`meta_test_client_do*`, `wait`, `run`, `quit`), monitor helpers (`meta_set_custom_monitor_config_full`, `meta_create_test_monitor`), rendering waits (`meta_wait_for_presented/update/paint`), process watchers.
- **Dependencies/integration:** Broad coupling across backend/native/X11/Wayland/compositor modules; spawns `mutter-test-client`; uses XSync alarms for X11 synchronization.
- **Risks:** Many wait loops run main context until condition flips, risking deadlock if signals/events never arrive; process management depends on cleanup hook at backend shutdown.
- **Study notes:** Two synchronization strategies coexist: Wayland `sync` command vs X11 counter/alarm waiter; understand both for cross-backend test reliability.

## `sources/desktop/mutter/src/tests/meta-test-utils.h`
- **Purpose:** Public API surface for shared test utilities declared in `meta-test-utils.c`.
- **Important symbols/config:** Error domain `META_TEST_CLIENT_ERROR`, `MetaClientError` enum, `META_TEST_LOG_CALL` macro, full utility function declarations.
- **Dependencies/integration:** Pulls in X11 sync types, backend and window types.
- **Risks/study notes:** Wide API; callers should choose the narrowest helper (e.g., `meta_wait_for_presented` vs generic loops) to reduce flaky waits.

## `sources/desktop/mutter/src/tests/meta-thread-impl-test.c`
- **Purpose:** Minimal concrete `MetaThreadImpl` subclass used in thread-framework tests.
- **Important symbols/config:** `MetaThreadImplTest` type registration only; no overrides.
- **Dependencies/integration:** Paired with `MetaThreadTest` class registration.
- **Risks/study notes:** Serves as scaffolding; behavior comes from base class unless tests extend it elsewhere.

## `sources/desktop/mutter/src/tests/meta-thread-impl-test.h`
- **Purpose:** Header for test thread-impl type and assertion helpers.
- **Important symbols/config:** `META_TYPE_THREAD_IMPL_TEST`, `meta_assert_true_in_thread_impl`, `meta_assert_false_in_thread_impl`.
- **Dependencies/integration:** Uses `meta_thread_is_in_impl_task(thread)` from thread subsystem.
- **Risks/study notes:** Assertion macros are intended for checking execution context boundaries in threaded tests.

## `sources/desktop/mutter/src/tests/meta-thread-test.c`
- **Purpose:** Minimal `MetaThread` subclass for tests that binds to `MetaThreadImplTest`.
- **Important symbols/config:** `meta_thread_class_register_impl_type(thread_class, META_TYPE_THREAD_IMPL_TEST)`.
- **Dependencies/integration:** Uses private thread class API to install implementation type.
- **Risks/study notes:** If impl registration changes upstream, this test type may silently stop exercising intended path.

## `sources/desktop/mutter/src/tests/meta-thread-test.h`
- **Purpose:** Public declaration for `MetaThreadTest` type.
- **Important symbols/config:** `META_TYPE_THREAD_TEST` and final type declaration.
- **Dependencies/integration:** Extends `MetaThread`.
- **Risks/study notes:** Header-only scaffold; real test value is in type wiring in `.c`.

## `sources/desktop/mutter/src/tests/meta-wayland-test-driver.c`
- **Purpose:** Implements a custom Wayland test protocol global to coordinate compositor-test client synchronization and control.
- **Important symbols/config:** `MetaWaylandTestDriver`, protocol handlers (`sync_actor_destroy`, `sync_effects_completed`, `sync_window_shown`, `sync_point`, `verify_view`, `move_to`, `tile`), properties hash table, `sync-point` GSignal.
- **Dependencies/integration:** Depends on generated `test-driver-server-protocol.h`, Wayland server APIs, compositor/window-actor internals, and reftest verification.
- **Risks:** Resource lifetime management is delicate (callbacks/resources/signals); synchronous waits via main-loop iteration can stall on missed events; assumes at least one stage view.
- **Study notes:** `verify_view` bridges Wayland protocol to reftest capture; property broadcasting on bind supports per-client configuration propagation.

## `sources/desktop/mutter/src/tests/meta-wayland-test-driver.h`
- **Purpose:** Public API for creating and controlling the Wayland test driver.
- **Important symbols/config:** constructor, sync event emit/wait, property setters, terminate broadcast.
- **Dependencies/integration:** Uses `MetaWaylandCompositor`.
- **Risks/study notes:** `wait_for_sync_point` blocks until exact sequence observed; callers must coordinate sequence numbering carefully.

## `sources/desktop/mutter/src/tests/meta-wayland-test-runner.c`
- **Purpose:** Standardized entrypoint for Wayland test binaries: context creation, driver setup, monitor setup, and test execution.
- **Important symbols/config:** Globals `test_context`, `test_driver`; `meta_run_wayland_tests(...)`; privileged (`VKMS`) vs unprivileged (`HEADLESS`) path via `MUTTER_PRIVILEGED_TEST`.
- **Dependencies/integration:** Integrates context-test framework, monitor manager, optional KMS device property export (`gpu-path`) and virtual monitor fallback.
- **Risks:** Global state can couple tests; monitor reload timing may affect early assertions if tests run before setup settles.
- **Study notes:** Hooks `before-tests`/`after-tests` are the lifecycle contract; this file centralizes environment parity across Wayland test suites.

## `sources/desktop/mutter/src/tests/meta-wayland-test-runner.h`
- **Purpose:** Header for Wayland test runner globals and main helper.
- **Important symbols/config:** `extern MetaContext *test_context`, `extern MetaWaylandTestDriver *test_driver`, `meta_run_wayland_tests`.
- **Dependencies/integration:** Shared by test cases needing global test context/driver.
- **Risks/study notes:** Globals simplify test code but reduce isolation; avoid retaining cross-test mutable state.

## `sources/desktop/mutter/src/tests/meta-wayland-test-utils.c`
- **Purpose:** Lightweight helpers to launch Wayland test clients and locate their windows.
- **Important symbols/config:** `MetaWaylandTestClient`, `meta_wayland_test_client_new(_with_args)`, `meta_wayland_test_client_finish`, `meta_find_client_window`, `meta_wait_for_client_window`.
- **Dependencies/integration:** Uses Wayland display name from compositor; spawns clients from `wayland-test-clients/`.
- **Risks:** Wait loops depend on client exit/window appearance; absent window titles or crashed client lead to indefinite wait or `g_error`.
- **Study notes:** `finish()` is blocking and also frees object; ownership semantics are “consume-on-finish”.

## `sources/desktop/mutter/src/tests/meta-wayland-test-utils.h`
- **Purpose:** Public declarations for Wayland test-client helper API.
- **Important symbols/config:** Opaque `MetaWaylandTestClient` and creation/finish/window lookup functions.
- **Dependencies/integration:** Tied to `MetaContext`.
- **Risks/study notes:** Varargs constructor is NULL-terminated; misuse can corrupt argument parsing.

## `sources/desktop/mutter/src/tests/monitor-abstraction-tests.c`
- **Purpose:** Regression suite validating monitor/logical-monitor object rebuild/reuse/disposal behavior across hotplug and config-switch scenarios.
- **Important symbols/config:** Tests like `rebuild_normal/tiled/detiled/moved/disconnect-one/disable/preferred-mode/changed-connector/mirror/reuse-logical`; heavy use of `MonitorTestCaseSetup`.
- **Dependencies/integration:** Uses monitor test harness (`meta_create_monitor_test_setup`, `meta_emulate_hotplug`, `meta_add_monitor_test`) and internal monitor manager APIs.
- **Risks:** Relies on pointer identity/weak-pointer disposal expectations; async config-switch paths use iteration loops that may be timing-sensitive.
- **Study notes:** Key design contract under test: when monitor objects should be reused vs replaced, and whether logical monitor reuse is preserved through topology changes.

## `sources/desktop/mutter/src/tests/monitor-backlight-client.c`
- **Purpose:** External test client validating D-Bus DisplayConfig backlight APIs (new and legacy).
- **Important symbols/config:** `test_set_backlight`, `test_legacy_backlight`, `notify::backlight` handling, deprecated `change_backlight` path check.
- **Dependencies/integration:** Uses generated `MetaDBusDisplayConfig` proxy on session bus service `org.gnome.Mutter.DisplayConfig`.
- **Risks:** Assumes output ordering/shape (`outputs` child 0) and specific min/max values from fixture; fragile if fixture changes.
- **Study notes:** Verifies normalization/denormalization semantics by asserting concrete value math (`20%` maps to `38` for min=10,max=150).

## `sources/desktop/mutter/src/tests/monitor-backlight-tests.c`
- **Purpose:** Main backlight suite covering monitor backlight discovery, D-Bus API roundtrip (via subprocess client), sysfs-backed behavior, and logind mock integration.
- **Important symbols/config:** `initial_test_case_setup`, `sysfs_test_case_setup`, tests `sanity/api/sysfs_sanity/sysfs_set`; helper D-Bus mock calls (`CreateBacklight`, `DestroyBacklight`, `GetBacklight`).
- **Dependencies/integration:** Uses monitor test harness, backend backlight internals, spawned `monitor-backlight-client`, and login1 mock via `org.freedesktop.DBus.Mock`.
- **Risks:** Multiple external dependencies (session service + system mock + subprocess) increase flake surface; hotplug/test setup reset correctness is critical.
- **Study notes:** Important distinction between connector-native backlight fields and `sysfs_backlight` path backed by mocked logind.

## `sources/desktop/mutter/src/tests/monitor-color-tests.c`
- **Purpose:** Validates mapping from output HDR/colorspace capability bits to exposed monitor color modes.
- **Important symbols/config:** `supported_color_spaces`, `supported_hdr_eotfs` in fixture; asserts `META_COLOR_MODE_DEFAULT` and optional `META_COLOR_MODE_BT2100`.
- **Dependencies/integration:** Uses monitor test harness and monitor capability query API.
- **Risks:** Capability-bit interpretation is backend policy-sensitive; test assumes current mapping logic remains stable.
- **Study notes:** Compact coverage but high signal for mode derivation logic regressions.

## `sources/desktop/mutter/src/tests/monitor-config-migration-tests.c`
- **Purpose:** Verifies migration from old monitor config XML to new canonical output for complex layouts.
- **Important symbols/config:** Cases `migrated/rotated` and `migrated/horizontal-strip`; `meta_monitor_config_store_set_custom(old, migrated_out, ...)`; compares generated XML with expected files.
- **Dependencies/integration:** Uses monitor config store/manager internals plus monitor test harness assertions.
- **Risks:** File-content equality makes tests sensitive to serialization-order/formatting changes; temp-file cleanup failure is fatal.
- **Study notes:** These are migration golden tests: expected fixture XML is the contract, not just runtime topology.

## `sources/desktop/mutter/src/tests/monitor-config-policy-tests.c`
- **Purpose:** Tests monitor policy behavior when only system config is allowed/available.
- **Important symbols/config:** Single case `/backends/monitor/policy/system-only`; resets config store, emulates hotplug, checks fallback to expected low-resolution mode/layout.
- **Dependencies/integration:** Monitor config store + monitor test harness.
- **Risks:** Policy test is narrow (single-output); broader policy interactions (multi-output, user overrides) are not covered here.
- **Study notes:** Confirms policy path can override preferred mode and still produce coherent logical monitor/screen geometry.

