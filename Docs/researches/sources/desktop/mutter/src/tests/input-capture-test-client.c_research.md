# Research: sources/desktop/mutter/src/tests/input-capture-test-client.c

Source group: `group-011651-7c61c8d95af2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/mutter/src/tests/input-capture-test-client.c`
- **Purpose:** Child-side test client for Mutter’s InputCapture D-Bus API; validates session lifecycle, zones, barriers, event forwarding (via libei), a11y behavior, and disconnect handling.
- **Important symbols/config:** `InputCaptureSession`, `Event`, `Zone`, `record_event()`, `process_ei_event()`, `test_*` cases; stdin/stdout state protocol (`write_state()` / `wait_for_state()`).
- **Dependencies:** GLib/GIO async I/O, generated `meta-dbus-input-capture` proxies, libei receiver, `meta-fd-source`.
- **Integration role:** Spawned by the host test binary; drives D-Bus and EIS-side assertions while host injects virtual input.
- **Risks:** Tight event-order assertions and exact float comparisons can be timing-sensitive; several busy-wait loops (`g_main_context_iteration`) can hang if expected signals/events never arrive.

### FILE: `sources/desktop/mutter/src/tests/input-capture-tests.c`
- **Purpose:** Host-side integration tests for input capture; spawns `mutter-input-capture-test-client` and simulates input/monitor topology.
- **Important symbols/config:** `InputCaptureTestClient` IPC wrapper; tests `meta_test_input_capture_*`; helper input actions (`click_button`, `press_key`).
- **Dependencies:** `MetaContextTest` harness, Clutter virtual devices, monitor test utilities, Linux keycodes.
- **Integration role:** Coordinates compositor-side state and client-side D-Bus assertions through line-based handshake states.
- **Risks:** Cross-process synchronization is fragile; correctness depends on flush/present waits and precise state sequencing.

### FILE: `sources/desktop/mutter/src/tests/keybindings.c`
- **Purpose:** Regression test that dynamic keybinding removal stops subsequent trigger handling.
- **Important symbols/config:** `meta_display_add_keybinding()`, `meta_display_remove_keybinding()`, `test_handler()`, schema `org.gnome.mutter.test`.
- **Dependencies:** Headless test context, Clutter virtual keyboard, Mutter keybinding API.
- **Integration role:** Validates runtime keybinding registry behavior in the input suite.
- **Risks:** After removal it does not explicitly assert “not triggered” (relies on no crash/unexpected loop activity), so negative verification is weak.

### FILE: `sources/desktop/mutter/src/tests/keyboard-map-tests.c`
- **Purpose:** Native backend tests for async keymap set/reset, layout switching, owner lock semantics, and modifier-state signaling.
- **Important symbols/config:** `ModMaskTuple`, async callbacks (`set_keymap_cb`, `reset_keymap_cb`, error variants), signal sequencing (`keymap-changed`, `state-changed`), owner APIs (`MetaKeymapDescriptionOwner`).
- **Dependencies:** Backend/seat native internals, xkb keymap APIs, virtual keyboard events.
- **Integration role:** Exercises keymap control plane and verifies both data-plane effects (layout/mod masks) and signal contracts.
- **Risks:** Many event-loop waits can deadlock on missed signals; expectations on layout names and signal order are strict and backend-sensitive.

### FILE: `sources/desktop/mutter/src/tests/kms-utils-unit-tests.c`
- **Purpose:** Unit tests for KMS math helpers: refresh rate, vblank duration, and fixed16 conversions.
- **Important symbols/config:** `refresh_rate_test_cases[]`, `vblank_duration_test_cases[]`, `meta_calculate_drm_mode_*`, `meta_fixed_16_*`.
- **Dependencies:** GLib test framework; KMS utility/update headers.
- **Integration role:** Guards low-level numeric behavior used by native KMS paths.
- **Risks:** Tests are formula- and tolerance-coupled; legitimate algorithm changes may require fixture updates.

### FILE: `sources/desktop/mutter/src/tests/meson.build`
- **Purpose:** Central build/run definition for Mutter test framework, test helpers, regular tests, privileged variants, and installed-test metadata.
- **Important symbols/config:** `mutter_test_sources`, `libmutter_test`, `test_env_variables`, `test_cases`, `privileged_test_cases`, KMS mode/thread variants, `input_capture_client` target.
- **Dependencies:** Broad dependency graph (Clutter, Cogl, Wayland, libei, PipeWire, DRM mocks, schemas, etc.).
- **Integration role:** Wires all test executables, environment, suites, and installed artifacts.
- **Risks:** High complexity/matrix expansion; subtle env/dependency drift can silently break subsets.

### FILE: `sources/desktop/mutter/src/tests/meta-backend-test.c`
- **Purpose:** Test backend implementation (`MetaBackendTest`) built on native backend with deterministic monitor/GPU behavior.
- **Important symbols/config:** class overrides for monitor/color manager and lid state; `meta_backend_test_add_test_device()` / `remove_test_device()`.
- **Dependencies:** Backend private APIs, `MetaGpuTest`, `MetaMonitorManagerTest`, Clutter seat virtual device APIs.
- **Integration role:** Core backend used by `META_CONTEXT_TEST_TYPE_TEST` contexts.
- **Risks:** Signal-wait loops can hang on missing device events; `n_buttons` parameter is currently unused.

### FILE: `sources/desktop/mutter/src/tests/meta-backend-test.h`
- **Purpose:** Public test-backend API surface for tests.
- **Important symbols/config:** `META_TYPE_BACKEND_TEST`, lid-state setter, GPU getter, add/remove virtual device helpers.
- **Dependencies:** Native backend private header.
- **Integration role:** Shared contract for tests needing backend internals.
- **Risks:** Exposes private-ish behavior; consumers may depend on test-only semantics.

### FILE: `sources/desktop/mutter/src/tests/meta-context-test-private.h`
- **Purpose:** Private extension header exposing access to the `UMockdevTestbed`.
- **Important symbols/config:** `meta_context_test_get_udev_testbed()`.
- **Dependencies:** `umockdev`, `meta-context-test` public API.
- **Integration role:** Enables tests/utilities to seed synthetic udev state.
- **Risks:** Private header coupling across tests.

### FILE: `sources/desktop/mutter/src/tests/meta-context-test.c`
- **Purpose:** Main test harness context (`MetaContextTest`) controlling setup, backend type, environment assumptions, and test run lifecycle.
- **Important symbols/config:** flags/types (`HEADLESS`, `VKMS`, `TEST`), run signals (`before-tests`, `run-tests`, `after-tests`), `meta_context_test_run_tests()`, skip logic (`return 77`), gsettings memory backend assertions.
- **Dependencies:** Core/compositor internals, Wayland/Xwayland overrides, test shell plugin, umockdev, GDBus.
- **Integration role:** Foundation runtime for most test binaries.
- **Risks:** Strong environment assumptions (`GSETTINGS_BACKEND=memory`, desktop env empty); many paths terminate via errors/asserts; idle-driven orchestration can mask race timing.

### FILE: `sources/desktop/mutter/src/tests/meta-crtc-test.c`
- **Purpose:** Test CRTC type with controllable gamma LUT and transform capability flags.
- **Important symbols/config:** overrides `get_gamma_lut_size/get/set`, `is_transform_handled`, `is_hw_cursor_supported` (always false), `disable_gamma_lut()`.
- **Dependencies:** Native CRTC base class.
- **Integration role:** Synthetic CRTC behavior for monitor/KMS-adjacent tests.
- **Risks:** Heavily assert-driven; model intentionally diverges from hardware (no HW cursor, fixed deadline evasion).

### FILE: `sources/desktop/mutter/src/tests/meta-crtc-test.h`
- **Purpose:** Declaration of `MetaCrtcTest` and test control APIs.
- **Important symbols/config:** embedded gamma arrays, `handles_transforms`, setters.
- **Dependencies:** `meta-crtc-native`.
- **Integration role:** Data model used by monitor test setup builder.
- **Risks:** Struct fields are test-facing and mutable; misuse can desync expected invariants.

### FILE: `sources/desktop/mutter/src/tests/meta-dbus-runner.py`
- **Purpose:** Thin Python entrypoint wrapping `MutterDBusRunner`.
- **Important symbols/config:** `meta_run(MutterDBusRunner)`.
- **Dependencies:** `mutter_dbusrunner` module.
- **Integration role:** Scriptable D-Bus test runner launcher.
- **Risks:** Minimal; mostly import/runtime environment sensitivity.

### FILE: `sources/desktop/mutter/src/tests/meta-gpu-test.c`
- **Purpose:** Minimal `MetaGpu` test subclass that delegates “read current” to monitor-manager test logic.
- **Important symbols/config:** `meta_gpu_test_read_current()`.
- **Dependencies:** backend private API, monitor manager test type.
- **Integration role:** GPU shim used by `MetaBackendTest`.
- **Risks:** Thin abstraction; assumes monitor manager is test variant.

### FILE: `sources/desktop/mutter/src/tests/meta-gpu-test.h`
- **Purpose:** Type declaration for `MetaGpuTest`.
- **Important symbols/config:** `META_TYPE_GPU_TEST`.
- **Dependencies:** `backends/meta-gpu.h`.
- **Integration role:** Enables backend test composition.
- **Risks:** None beyond standard test-type coupling.

### FILE: `sources/desktop/mutter/src/tests/meta-input-test-utils.c`
- **Purpose:** Utilities to create uinput keyboard/mouse devices and wait until udev sees them.
- **Important symbols/config:** `meta_create_test_keyboard()`, `meta_create_test_mouse()`, `meta_wait_for_uinput_device()`.
- **Dependencies:** libevdev/libevdev-uinput, GUdev, Linux input codes.
- **Integration role:** Supports privileged/input tests requiring kernel-level synthetic devices.
- **Risks:** Device-wait loop has no timeout; mouse creation lacks explicit EACCES skip path (keyboard handles it).

### FILE: `sources/desktop/mutter/src/tests/meta-input-test-utils.h`
- **Purpose:** Exports uinput test utility APIs.
- **Important symbols/config:** keyboard/mouse create and wait functions.
- **Dependencies:** libevdev headers, `meta-base`.
- **Integration role:** Shared helper header for input-related tests.
- **Risks:** API assumes caller handles lifecycle and privileged environment constraints.

### FILE: `sources/desktop/mutter/src/tests/meta-kms-test-utils.c`
- **Purpose:** Helpers for KMS test fixtures: select device/CRTC/connector/planes, create dumb DRM buffers, obtain test udev node, inhibit KMS updates.
- **Important symbols/config:** `meta_get_test_kms_device()`, `meta_create_test_dumb_buffer()`, `meta_inhibit_kms_updates()`.
- **Dependencies:** Native KMS internals, device pool, DRM buffer helpers, Meta thread/impl APIs, GUdev.
- **Integration role:** Utility layer for native/privileged KMS tests.
- **Risks:** Assumes single-device topology via assertions; relies on private internal interfaces and synchronous impl task execution.

### FILE: `sources/desktop/mutter/src/tests/meta-kms-test-utils.h`
- **Purpose:** Declarations for KMS test helpers.
- **Important symbols/config:** getters for test KMS objects, buffer constructors, rect helpers, inhibit API.
- **Dependencies:** KMS/DRM/meta context headers.
- **Integration role:** Shared KMS test helper contract.
- **Risks:** Encourages topology assumptions in callers (single test device path).

### FILE: `sources/desktop/mutter/src/tests/meta-monitor-manager-test.c`
- **Purpose:** Test monitor-manager subclass with synthetic setup/hotplug handling and layout/scale behavior overrides.
- **Important symbols/config:** `meta_monitor_manager_test_emulate_hotplug()`, `meta_monitor_manager_test_read_current()`, tiled-monitor counters, default layout mode.
- **Dependencies:** backend/gpu/output/crtc test classes and monitor config internals.
- **Integration role:** Central monitor model provider for backend test contexts.
- **Risks:** Uses global `initial_setup_func`; cross-test global state can leak if not controlled.

### FILE: `sources/desktop/mutter/src/tests/meta-monitor-manager-test.h`
- **Purpose:** Declarations for monitor-manager test type and setup orchestration APIs.
- **Important symbols/config:** `MetaMonitorTestSetup`, `MetaCreateTestSetupFunc`, hotplug/layout/transform helpers.
- **Dependencies:** native monitor manager, util-private.
- **Integration role:** Public interface for monitor fixture injection.
- **Risks:** Ownership expectations (`MetaMonitorTestSetup`) are implicit.

### FILE: `sources/desktop/mutter/src/tests/meta-monitor-test-utils.c`
- **Purpose:** Large utility/assertion module for building monitor test topologies and validating full monitor/logical monitor/CRTC state.
- **Important symbols/config:** `meta_create_monitor_test_setup()`, `meta_check_monitor_configuration()`, `meta_check_monitor_scales()`, `meta_fake_hotplug()`, orientation wait helpers.
- **Dependencies:** many backend private APIs, test subclasses, umockdev/sysfs backlight integration, GIO file helpers.
- **Integration role:** Backbone for monitor-related integration tests.
- **Risks:** Very assertion-dense and stateful; static serial/path counters introduce cross-test coupling; several waits and I/O paths can fail hard.

### FILE: `sources/desktop/mutter/src/tests/meta-monitor-test-utils.h`
- **Purpose:** Declarative data model for monitor test cases and expectations plus utility API declarations.
- **Important symbols/config:** `MonitorTestCaseSetup/Expect`, `MAX_N_*` limits, per-output mode/EDID/backlight/HDR fields.
- **Dependencies:** monitor/output/crtc internal types.
- **Integration role:** Common schema for monitor test definitions.
- **Risks:** Fixed-size arrays bound scenario complexity; schema evolution needs synchronized updates across many tests.

### FILE: `sources/desktop/mutter/src/tests/meta-output-test.c`
- **Purpose:** Test output and backlight implementations with controllable scale override and simple async brightness behavior.
- **Important symbols/config:** `MetaOutputTest` property `backlight`, `meta_output_test_override_scale()`, `MetaBacklightTest::set_brightness`.
- **Dependencies:** output-native/backlight internals, GLib object/property/task APIs.
- **Integration role:** Synthetic output/backlight behavior used by monitor tests.
- **Risks:** `read_edid()` always returns `NULL`; backlight behavior is simplified and may not mimic device timing/errors.

### FILE: `sources/desktop/mutter/src/tests/meta-output-test.h`
- **Purpose:** Type/field declarations for `MetaOutputTest` and `MetaBacklightTest`.
- **Important symbols/config:** `override_scale`, `scale`, `backlight` field, override API.
- **Dependencies:** backlight private, output-native.
- **Integration role:** Shared header for constructing test outputs.
- **Risks:** Direct mutable fields can be misused by callers.

### FILE: `sources/desktop/mutter/src/tests/meta-ref-test-utils.c`
- **Purpose:** Reference-image verification utilities: load/update refs, pixel-diff with fuzz tolerance, and diff visualization output.
- **Important symbols/config:** `compare_images()`, `visualize_difference()`, `meta_ref_test_verify()`, fuzz range `{-3, 4}`, update flags handling.
- **Dependencies:** Cairo image surfaces, GLib I/O/logging/test env vars.
- **Integration role:** Core oracle for visual regression tests and reference updates.
- **Risks:** Pass/fail behavior depends on logging/fatal-warning policy; fixed fuzz window may hide subtle regressions or be backend-sensitive; generated artifact paths can collide after depathification.

