# Research: sources/desktop/mutter/src/tests/native-kms-force-kernel-thread-sanity.c

Source group: `group-011654-ba228320fd24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/monitor-orientation-tests.c`
- **Purpose:** End-to-end monitor orientation behavior tests (sensor input, touch-mode gating, stored config interaction, panel transform, lid/hotplug edge cases).
- **Important symbols/config:** `check_monitor_configuration_per_orientation()` recomputes expected logical transform/layout and screen extents; `MetaSensorsProxyAutoResetMock` cleanup waits until orientation resets to `META_ORIENTATION_UNDEFINED`; many tests use `MONITOR_TEST_FLAG_NO_STORED` vs `MONITOR_TEST_FLAG_NONE` and custom config `lid-scale.xml`.
- **Dependencies:** `meta-sensors-proxy-mock`, `meta-backend-test` virtual input devices, monitor test harness in `monitor-tests-common.*`, monitor config manager/orientation manager internals.
- **Integration role:** Verifies policy rules like “orientation managed only with builtin + touch + accelerometer”, initial-orientation workaround behavior, and that orientation changes preserve config key lineage (`current` vs `previous` configs).
- **Risks/study notes:** Heavy async loops (`g_main_context_iteration`) and signal counters can be timing-sensitive; tests mutate shared expected structs repeatedly; key place to study regressions around lid close/reopen + hotplug + orientation sequence handling.

### `sources/desktop/mutter/src/tests/monitor-scale-tests.c`
- **Purpose:** Validates supported scale factors per mode (integer/fractional) and default scale selection heuristics for various physical display profiles.
- **Important symbols/config:** `meta_check_monitor_scales(..., META_MONITOR_SCALES_CONSTRAINT_NO_FRAC|NONE)`, dynamic-scale output flag, `meta_monitor_manager_test_set_layout_mode()` switching physical vs logical layout.
- **Dependencies:** Monitor test harness, `meta-logical-monitor-private.h` internals (`manager->logical_monitors` access), monitor manager test helpers.
- **Integration role:** Locks expected scale lists for many resolutions and checks auto-scale decisions used by desktop defaults.
- **Risks/study notes:** Uses private struct field access (`manager->logical_monitors->data`) and contains explicit crash note comment; broad expectation tables can break if scale heuristics intentionally change.

### `sources/desktop/mutter/src/tests/monitor-storage-tests.c`
- **Purpose:** Unit tests config-manager current/previous history behavior, including parent-child configs and bounded history size.
- **Important symbols/config:** `meta_monitor_config_manager_set_current/get_current/get_previous/pop_previous/clear_history`, parent links via `meta_monitors_config_set_parent_config`, expected history max size hardcoded as `3`.
- **Dependencies:** `meta-monitor-config-store.h` and monitor manager’s embedded `config_manager`.
- **Integration role:** Guards semantics of monitor config history stack used for fallback/rollback logic.
- **Risks/study notes:** Comment says keep max size in sync with `CONFIG_HISTORY_MAX_SIZE`; direct knowledge coupling to internal history policy.

### `sources/desktop/mutter/src/tests/monitor-store-unit-tests.c`
- **Purpose:** Validates XML monitor config store parsing/persistence into `MetaMonitorsConfig` objects, including policy handling and warnings.
- **Important symbols/config:** Custom expectation structs for monitor/mode/logical layout; `create_config_key_from_expect()` sorting monitor specs; `check_monitor_store_configuration()` deep field assertions (transform/scale/flags/bpc/rgb/rate mode).
- **Dependencies:** Backend/private monitor config manager/store APIs, test utility loaders (`meta_set_custom_monitor_config*`), GLib expected log assertions.
- **Integration role:** Canonical parser/serialization regression suite for user/system monitor config files and policy schema.
- **Risks/study notes:** Uses many private structs and strict float equality in some fields; warning-text matching is brittle to log message wording changes.

### `sources/desktop/mutter/src/tests/monitor-store-unit-tests.h`
- **Purpose:** Header exposing `init_monitor_store_tests()`.
- **Important symbols/config:** Single public declaration.
- **Dependencies:** Included by the aggregate test runner.
- **Integration role:** Registration boundary for monitor store test set.
- **Risks/study notes:** Minimal; only API surface stability concern.

### `sources/desktop/mutter/src/tests/monitor-tests-common.c`
- **Purpose:** Shared harness for monitor tests: context setup, hotplug emulation, cross-client state validation (Wayland/X11), test registration wrapper.
- **Important symbols/config:** Global `test_context`; baseline `initial_test_case`; `meta_monitor_test_main()` sets `XDG_CONFIG_DIRS`/`XDG_CONFIG_HOME` to test fixtures; `meta_add_monitor_test()` installs per-test setup resetting config manager state/history.
- **Dependencies:** Test context framework, Wayland/Xwayland internals, X11 display internals, monitor manager test backend, async waiter utilities.
- **Integration role:** Core infrastructure that makes monitor tests deterministic and verifies compositor/client-visible state coherence.
- **Risks/study notes:** Global mutable state and cross-process client synchronization increase flakiness risk; `g_usleep` in hotplug path is heuristic.

### `sources/desktop/mutter/src/tests/monitor-tests-common.h`
- **Purpose:** Public harness header for monitor tests.
- **Important symbols/config:** Extern globals (`test_context`, clients, `initial_test_case`) and helpers (`meta_emulate_hotplug`, `meta_monitor_test_main`, `meta_add_monitor_test`).
- **Dependencies:** `meta-context` and monitor test utils.
- **Integration role:** Shared contract used by monitor test binaries.
- **Risks/study notes:** Exposed globals couple test modules tightly.

### `sources/desktop/mutter/src/tests/monitor-transform-tests.c`
- **Purpose:** Algebraic correctness tests for monitor transform composition/inversion.
- **Important symbols/config:** `mtk_monitor_transform_transform()` and `mtk_monitor_transform_invert()` verified via explicit cases plus exhaustive transform-pair invariants.
- **Dependencies:** `mtk` transform utilities.
- **Integration role:** Mathematical guardrail for rotation/flip logic used by monitor/orientation code paths.
- **Risks/study notes:** Strong invariant checks; failures likely indicate real transform regression.

### `sources/desktop/mutter/src/tests/monitor-transform-tests.h`
- **Purpose:** Header exposing `init_monitor_transform_tests()`.
- **Important symbols/config:** One declaration.
- **Dependencies:** Aggregate test registration.
- **Integration role:** Entry point for transform unit tests.
- **Risks/study notes:** None significant.

### `sources/desktop/mutter/src/tests/monitor-util-tests.c`
- **Purpose:** Tests monitor utility helpers: mode “similar size” classification and parsing mode strings with optional refresh.
- **Important symbols/config:** `meta_monitor_mode_spec_has_similar_size()`, `meta_parse_monitor_mode()`, fallback refresh behavior and invalid-input rejection.
- **Dependencies:** `meta-monitor-private.h`, GLib test framework.
- **Integration role:** Validates utility functions used by monitor mode matching/CLI or config parsing paths.
- **Risks/study notes:** Covers representative but finite syntax cases; parser behavior changes require test table updates.

### `sources/desktop/mutter/src/tests/mutter-installed-dbus-session.py.in`
- **Purpose:** Installed-test launcher wrapper that runs tests under mocked D-Bus environment.
- **Important symbols/config:** Optional `--compile-schemas`; sets `GSETTINGS_SCHEMA_DIR=@tests_datadir@`; invokes `meta_run(MutterDBusRunner, ...)`.
- **Dependencies:** `mutter_dbusrunner.py`, `glib-compile-schemas`, Python runtime.
- **Integration role:** Packaging-facing entry point to run D-Bus-isolated tests with test schemas.
- **Risks/study notes:** Uses `os.system` (simple but less robust error handling).

### `sources/desktop/mutter/src/tests/mutter_dbusrunner.py`
- **Purpose:** Full D-Bus test orchestration framework: session/system buses, dbusmock templates, service launch/logging, env isolation, optional PipeWire socket activation.
- **Important symbols/config:** `MutterDBusRunner` class (`setUpClass/tearDownClass`), `meta_run()` CLI flow, env toggles (`META_DBUS_RUNNER_*`), temp isolated dirs unless `--no-isolate-dirs`.
- **Dependencies:** `python-dbus`, `dbusmock`, GLib, systemd socket unit parsing, subprocess/thread/socket modules.
- **Integration role:** Shared infra to make complex integration tests reproducible and hermetic while supporting passthrough/override hooks.
- **Risks/study notes:** Heavy environment and process management; race/cleanup sensitivity around threads/sockets/services; global env mutation can affect nested runs.

### `sources/desktop/mutter/src/tests/native-bezier-tests.c`
- **Purpose:** Validates native bezier lookup behavior for linear/steep/flat/snake curves.
- **Important symbols/config:** `MetaBezier` with configurable precision; explicit comment documents known endpoint bug (last point forced to 1.0).
- **Dependencies:** `meta-bezier` backend, headless test context.
- **Integration role:** Ensures animation/timing curve lookup remains within expected shape bounds.
- **Risks/study notes:** Acknowledged known bug is tolerated in assertions; precision-sensitive behavior could vary with implementation changes.

### `sources/desktop/mutter/src/tests/native-kms-cursor-force-disable.c`
- **Purpose:** Ensures cursor still materializes when hardware cursors are forcibly disabled.
- **Important symbols/config:** Sets `MUTTER_DEBUG_DISABLE_HW_CURSORS=1`; creates virtual monitor + virtual pointer motion; waits until `meta_cursor_renderer_get_cursor()` non-null.
- **Dependencies:** VKMS test context, virtual monitor APIs, Wayland test driver scaffolding.
- **Integration role:** Regression guard for software cursor fallback path.
- **Risks/study notes:** Wait loop depends on event processing; minimal assertions beyond non-null cursor.

### `sources/desktop/mutter/src/tests/native-kms-cursor-hotplug.c`
- **Purpose:** Reproduces cursor/hotplug race scenarios and multi-view cursor texture invalidation behavior.
- **Important symbols/config:** `meta_test_cursor_hotplug()` simulates pointer unplug + client cursor surface lifecycle + monitor hotplug; `meta_test_hotplug_multi_view_invalidation()` checks `texture-changed` on cursor after scale-triggering config reload.
- **Dependencies:** Wayland test client/driver, virtual monitors, monitor config reload helpers, renderer view introspection.
- **Integration role:** Protects against cursor NULL deref and stale auxiliary view state during dynamic monitor changes.
- **Risks/study notes:** Multi-step race reproduction is timing-dependent; direct field access (`wayland_compositor->seat`) ties tests to internals.

### `sources/desktop/mutter/src/tests/native-kms-device.c`
- **Purpose:** Deep VKMS/KMS device behavioral tests: topology sanity, mode-set persistence, power-save transitions, disabled-CRTC cursor-plane discard, empty update processing.
- **Important symbols/config:** Extensive helpers for state equality/copy/release; uses sync update API (`meta_kms_device_process_update_sync`), plane assignment, DRM plane/CRTC introspection via opened device fd.
- **Dependencies:** Large native backend internals (`meta-kms-*`, seat/input thread, device pool), DRM APIs, test buffer utilities.
- **Integration role:** Core regression suite for low-level KMS state machine correctness and update sequencing.
- **Risks/study notes:** Very coupled to internal object model and DRM behavior; includes conditional skip for simple impl; potential flakiness in async callbacks/listeners.

### `sources/desktop/mutter/src/tests/native-kms-direct-scanout.c`
- **Purpose:** Tests direct-scanout failure handling when the same scanout buffer with damage is attempted twice and atomic commits fail.
- **Important symbols/config:** Stage signal hooks (`before-update`, `before-paint`, `presented`) capture FB IDs; uses `drm_mock_queue_error(DRM_MOCK_CALL_ATOMIC_COMMIT, EINVAL)` twice; requires atomic KMS.
- **Dependencies:** Native backend internals, DRM mock, Wayland DMA-BUF scanout test client/driver, compositor unredirect toggling.
- **Integration role:** Regression coverage for scanout fallback/recovery path and commit error robustness.
- **Risks/study notes:** Complex timing/synchronization path; warning-message expectations brittle; intentionally manipulates buffering/inhibit states.

### `sources/desktop/mutter/src/tests/native-kms-force-atomic-sanity.c`
- **Purpose:** Sanity test that KMS devices are atomic impl when forced in this test setup.
- **Important symbols/config:** Iterates `meta_kms_get_devices()` and asserts `META_IS_KMS_IMPL_DEVICE_ATOMIC`.
- **Dependencies:** Native backend KMS APIs, VKMS context.
- **Integration role:** Guards test configuration assumptions for atomic-only paths.
- **Risks/study notes:** Simple but environment-dependent.

### `sources/desktop/mutter/src/tests/native-kms-force-kernel-thread-sanity.c`
- **Purpose:** Verifies KMS thread type is kernel-thread mode and impl task runs off caller thread.
- **Important symbols/config:** `meta_thread_get_thread_type(...) == META_THREAD_TYPE_KERNEL`; impl callback asserts `thread != g_thread_self()`.
- **Dependencies:** Native backend thread internals.
- **Integration role:** Confirms threading model for kernel-thread forced configuration.
- **Risks/study notes:** Assumes deterministic threading mode for target test binary.

### `sources/desktop/mutter/src/tests/native-kms-force-simple-sanity.c`
- **Purpose:** Sanity test that KMS devices use simple impl when forced.
- **Important symbols/config:** Asserts `META_IS_KMS_IMPL_DEVICE_SIMPLE` for each device.
- **Dependencies:** Native backend KMS APIs, simple impl type checks.
- **Integration role:** Validates force-simple test environment wiring.
- **Risks/study notes:** Minimal; mostly config guard.

### `sources/desktop/mutter/src/tests/native-kms-force-user-thread-sanity.c`
- **Purpose:** Verifies KMS thread type is user-thread mode and impl task executes on caller thread.
- **Important symbols/config:** `meta_thread_get_thread_type(...) == META_THREAD_TYPE_USER`; callback asserts `thread == g_thread_self()`.
- **Dependencies:** Native backend thread internals.
- **Integration role:** Confirms user-thread forced mode behavior.
- **Risks/study notes:** Same environment-assumption sensitivity as kernel-thread sanity.

### `sources/desktop/mutter/src/tests/native-kms-headless-start.c`
- **Purpose:** Tests headless/vkms startup with no connected monitors, then simulated connector hotplug behavior.
- **Important symbols/config:** Initial DRM mock connector filter forces disconnected state; later unset filter + emit udev hotplug; checks monitor manager screen dimensions and stage size update.
- **Dependencies:** Monitor manager/private structs, udev backend, DRM mock, monitor test setup init hook.
- **Integration role:** Validates graceful no-monitor startup and dynamic monitor discovery path.
- **Risks/study notes:** Relies on DRM mock filtering and direct private field checks; hotplug signal ordering is critical.

