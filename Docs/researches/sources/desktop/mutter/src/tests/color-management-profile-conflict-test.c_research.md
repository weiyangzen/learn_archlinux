# Research: sources/desktop/mutter/src/tests/color-management-profile-conflict-test.c

Source group: `group-011650-c3807605dfa1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/tests/README`
- **Purpose:** Documents Mutter’s script-driven WM/compositor integration test harness (`mutter-test-runner` + `mutter-test-client`).
- **Important symbols/config:** Command DSL (`new_client`, `create`, `show`, `wait`, `assert_stacking`, etc.); installed-tests flow requires Meson `-Dtests=true`.
- **Dependencies:** X11/Wayland test clients, Mutter test runner, GNOME installed-tests conventions.
- **Integration role:** Entry point for understanding legacy scripted tests and backend-specific behavior (Wayland no-op for some X11-style ops).
- **Risks:** Command semantics vary by backend; ordering and sync correctness depend heavily on `wait`.
- **Study notes:** `assert_stacking` also validates server-side X stack, not just Mutter’s internal list.

## FILE: `sources/desktop/mutter/src/tests/a11y-mouse-keys-test.c`
- **Purpose:** Verifies accessibility “mouse keys” moves pointer via keypad input.
- **Important symbols/config:** `mousekeys-enable` GSettings key (`org.gnome.desktop.a11y.keyboard`), `KEY_KP6`, `META_CONTEXT_TEST_TYPE_VKMS`, `META_CONTEXT_TEST_FLAG_NO_X11`.
- **Dependencies:** libevdev uinput, Clutter virtual keyboard, Meta test context/input helpers.
- **Integration role:** Regression coverage for keyboard-driven pointer motion in native backend test setup.
- **Risks:** Depends on mutable desktop GSettings; can leak state between tests/environments.
- **Study notes:** Test asserts X changes and Y stays constant, so it checks directional mapping, not just “any movement”.

## FILE: `sources/desktop/mutter/src/tests/boxes-tests.c`
- **Purpose:** Large geometry test suite for rectangle regions, edges, fitting/clipping/shoving, gravity resize, and line math.
- **Important symbols/config:** `NUM_RANDOM_RUNS`, `MetaStrut`, `MetaEdge`, fixed monitor/strut fixtures, `FixedDirections`, many `meta_rectangle_*` APIs.
- **Dependencies:** `core/boxes-private.h`, GLib test framework, X11 headers (legacy compatibility surface).
- **Integration role:** Core correctness guard for layout/placement geometry behavior used throughout WM logic.
- **Risks:** Randomized tests seeded with `time(NULL)` can reduce reproducibility; expected list order is strict and brittle.
- **Study notes:** Cases intentionally include warning-path assertions (`g_test_expect_message`) for empty/unsatisfiable regions.

## FILE: `sources/desktop/mutter/src/tests/boxes-tests.h`
- **Purpose:** Public test registration declaration.
- **Important symbols/config:** `init_boxes_tests(void)`.
- **Dependencies:** Included by umbrella test runners.
- **Integration role:** Hook point to register box tests into composite suites.
- **Risks:** Minimal; only interface drift risk.
- **Study notes:** Indicates this suite is modularized and not a standalone `main()`.

## FILE: `sources/desktop/mutter/src/tests/button-transform-tests.c`
- **Purpose:** Validates conversions between Clutter button IDs and evdev button/tool codes.
- **Important symbols/config:** `meta_clutter_button_to_evdev`, `meta_evdev_button_to_clutter`, tool-button variants, fallback mappings.
- **Dependencies:** Linux input codes, backend-private conversion helpers.
- **Integration role:** Ensures pointer/stylus button translation consistency and round-trip behavior.
- **Risks:** Hardcoded numeric fallback expectations can break with remapping policy changes.
- **Study notes:** Includes round-trip tests for both normal buttons and stylus/tool buttons.

## FILE: `sources/desktop/mutter/src/tests/button-transform-tests.h`
- **Purpose:** Declaration for transform test registration.
- **Important symbols/config:** `init_button_transform_tests(void)`.
- **Dependencies:** Test runner includes.
- **Integration role:** Aggregation hook.
- **Risks:** Low.
- **Study notes:** Keeps mapping tests independently pluggable.

## FILE: `sources/desktop/mutter/src/tests/clutter-test-utils.c`
- **Purpose:** Provides shared Clutter test harness: context startup, stage helpers, wrappers, and actor-picking assertions.
- **Important symbols/config:** `clutter_test_init/run/add_*`, `clutter_test_check_actor_at_point`, custom `ClutterTestActor`.
- **Dependencies:** Meta test context, monitor manager/virtual monitor, Clutter/GLib.
- **Integration role:** Foundation utility layer used by many Clutter-focused unit tests.
- **Risks:** `list_equal_unsorted` is name-mismatched (order-sensitive compare), so test cleanup checks may be stricter than intended.
- **Study notes:** Suppresses specific D-Bus name warnings; creates a virtual monitor before `g_test_run()` to stabilize stage behavior.

## FILE: `sources/desktop/mutter/src/tests/clutter-test-utils.h`
- **Purpose:** Exposes Clutter test harness API and convenience macros.
- **Important symbols/config:** `CLUTTER_TEST_SUITE`, `CLUTTER_TEST_UNIT`, `clutter_test_assert_actor_at_point`.
- **Dependencies:** Internal Clutter headers + Meta test headers.
- **Integration role:** Standardized test main/setup pattern for Clutter test binaries.
- **Risks:** Macro-based test mains can hide lifecycle details and complicate debugging if misused.
- **Study notes:** Assertion macro constructs detailed actor-name diagnostics for hit-testing failures.

## FILE: `sources/desktop/mutter/src/tests/cogl-test-utils.c`
- **Purpose:** Shared Cogl rendering test utilities: pixel checks, texture creation helpers, and test context framebuffer setup.
- **Important symbols/config:** globals `test_ctx`, `test_fb`; fuzzy component compare (`ABS <= 1`); `meta_create_cogl_test_context`.
- **Dependencies:** Cogl APIs, Meta backend/context test signals (`before-tests`, `after-tests`).
- **Integration role:** Supplies deterministic offscreen rendering surface and common verification helpers.
- **Risks:** `COGL_TEST_VERBOSE` check is effectively dead (`g_strcmp0("COGL_TEST_VERBOSE","1")` compares literals); environment variable is not read.
- **Study notes:** Texture creation path intentionally falls back across atlas/2D/sliced paths to maximize backend compatibility.

## FILE: `sources/desktop/mutter/src/tests/cogl-test-utils.h`
- **Purpose:** Public API for Cogl test helpers and suite macros.
- **Important symbols/config:** `TestUtilsTextureFlags`, `COGL_TEST_SUITE`, `FB_WIDTH/FB_HEIGHT`, pixel/texture helper declarations.
- **Dependencies:** Meta test context + Cogl types.
- **Integration role:** Header contract used by rendering-related test binaries.
- **Risks:** Flag semantics and premultiplication assumptions must match Cogl internals or tests become misleading.
- **Study notes:** Includes a minimal suite macro (`COGL_TEST_SUITE_MINIMAL`) for pure GLib tests without Meta context.

## FILE: `sources/desktop/mutter/src/tests/color-management-profile-conflict-test.c`
- **Purpose:** Ensures conflicting duplicate ICC profile presence does not produce an active profile in store.
- **Important symbols/config:** mocked colord D-Bus (`org.freedesktop.DBus.Mock`), profile ID `VX239_ICC_PROFILE_ID`.
- **Dependencies:** Meta color manager/store internals, system bus mock service, filesystem copy into `XDG_DATA_HOME/icc`.
- **Integration role:** Regression test for profile conflict resolution logic.
- **Risks:** Relies on mocked system D-Bus availability and environment (`XDG_DATA_HOME`); typo in test path (`color-manegement`) may affect discoverability.
- **Study notes:** Wait loops explicitly block on manager readiness and pending profile ingestion before assertion.

## FILE: `sources/desktop/mutter/src/tests/color-management-tests.c`
- **Purpose:** Comprehensive color pipeline suite: device lifecycle, EDID-derived profile generation, bogus EDID handling, system/EFI profiles, and night light LUT calibration behavior.
- **Important symbols/config:** fixed EDID fixtures (`CALTECH_MONITOR_EDID`, `ANCOR_VX239_EDID`), profile IDs, large expected LUT arrays, D-Bus mock controls for colord and gsd-color.
- **Dependencies:** Meta monitor/color internals, colord/gsd-color mocks, test monitor emulation APIs, CdIcc/colord libraries.
- **Integration role:** High-value regression coverage for end-to-end color-device/profile/gamma calibration handling.
- **Risks:** Extremely brittle golden LUT arrays; heavy async wait loops can hang if mocks misbehave; depends on internal interfaces.
- **Study notes:** Uses fixture-style setup/teardown (`prepare_color_test`/`finish_color_test`) to reset colord state and monitor topology between tests.

## FILE: `sources/desktop/mutter/src/tests/cursor-overlay-tests.c`
- **Purpose:** Tests cursor overlay damage tracking, especially repeated same-position motion vs moved cursor.
- **Important symbols/config:** `meta_ref_test_verify_view_undamaged`, virtual monitor `100x100`, virtual pointer absolute motion.
- **Dependencies:** Meta renderer/view APIs, reftest framework, headless context.
- **Integration role:** Protects compositor damage optimization for cursor overlay path.
- **Risks:** Timing-sensitive (present/flush ordering); depends on single-view assumption.
- **Study notes:** Intentionally performs duplicate motion to same coordinates before moving to new coordinates.

## FILE: `sources/desktop/mutter/src/tests/cursor-tests-screen-cast-client.c`
- **Purpose:** Helper executable validating cursor representation in screencast buffers (embedded vs metadata).
- **Important symbols/config:** `CursorMode`, SPA cursor metadata parsing, Cairo composition, `meta_ref_test_verify`.
- **Dependencies:** PipeWire/spa buffer metadata, remote desktop test utilities, reftest utilities.
- **Integration role:** Subprocess verification backend used by parent cursor tests.
- **Risks:** Strict CLI contract (`argc == 5`), raw buffer interpretation assumes ARGB32 layout/stride correctness.
- **Study notes:** For metadata mode it asserts cursor metadata validity and manually draws cursor for reference comparison.

## FILE: `sources/desktop/mutter/src/tests/cursor-tests.c`
- **Purpose:** Broad cursor visual/regression suite across monitor scale/layout modes, cropping, transforms, and screencast cursor modes.
- **Important symbols/config:** scale methods (`buffer-scale`, `viewport`, `viewport-cropped`, `shape`), test driver properties (`scale-num/denom`), unique output serial generation.
- **Dependencies:** Meta Wayland compositor/test driver, monitor emulation, ref-test framework, helper subprocess above.
- **Integration role:** End-to-end cursor correctness coverage for native backend + screencast path.
- **Risks:** Reference-image tests are sensitive to rendering differences; many async waits and subprocess boundaries.
- **Study notes:** Uses overlay cross actor to make cursor position/orientation changes visually assertable.

## FILE: `sources/desktop/mutter/src/tests/debug-control-tests.c`
- **Purpose:** Verifies D-Bus debug control toggles backend hardware-cursor inhibition.
- **Important symbols/config:** D-Bus properties call to `org.gnome.Mutter.DebugControl` (`InhibitHwCursor`), exported debug control enabled in `main`.
- **Dependencies:** Session bus, Meta debug control/backend internals.
- **Integration role:** Guards debug API wiring between D-Bus interface and backend state.
- **Risks:** Async D-Bus call completion loop can stall if service export fails.
- **Study notes:** Uses `org.freedesktop.DBus.Properties.Set` instead of custom method APIs.

## FILE: `sources/desktop/mutter/src/tests/dnd-tests.c`
- **Purpose:** Wayland DnD regression tests focused on feedback ordering and icon reuse behavior.
- **Important symbols/config:** test cases `/wayland/data-device/dnd/feedback/*`, helper `click_on_client_window`.
- **Dependencies:** Wayland test runner/client utilities, virtual pointer injection.
- **Integration role:** High-level interaction tests exercising DnD protocol behavior through test clients.
- **Risks:** Uses global `test_context` implicitly from runner headers (hidden coupling); timing/window discovery loops may flake.
- **Study notes:** Simulates real click press on a client window and tears client down immediately after injection.

## FILE: `sources/desktop/mutter/src/tests/drm-lease-monitor-test.c`
- **Purpose:** Exercises DRM lease behavior across suspend/resume and hotplug/disconnect scenarios.
- **Important symbols/config:** `drm_mock_set_resource_filter` on connector queries; fake udev hotplug emission.
- **Dependencies:** Native backend/KMS internals, DRM mock framework, udev abstraction.
- **Integration role:** Regression safety for lease robustness during dynamic connector state changes.
- **Risks:** Heavily dependent on mock fidelity; no explicit assertions beyond “does not break/crash” flow.
- **Study notes:** Two complementary sequences: disconnect during pause/resume cycle vs disconnect before pause.

## FILE: `sources/desktop/mutter/src/tests/edid-tests.c`
- **Purpose:** Unit test for EDID parser including HDR/static metadata and colorimetry extraction.
- **Important symbols/config:** hardcoded 384-byte EDID blob; asserts manufacturer/product/HDR and BT.2020 flags.
- **Dependencies:** `backends/edid.h` parser.
- **Integration role:** Golden-input parser regression for monitor capability decoding.
- **Risks:** Single fixture limits coverage breadth; strict literal expectations may need updates if parser normalization changes.
- **Study notes:** Confirms both luminance scalar and boolean capability flags.

## FILE: `sources/desktop/mutter/src/tests/external-constraint-tests.c`
- **Purpose:** Tests `MetaExternalConstraint` influence on Wayland window geometry (create/move/resize/maximize/fullscreen).
- **Important symbols/config:** custom `TestConstraint` implementing `MetaExternalConstraintInterface::constrain`; global `constraint_state`.
- **Dependencies:** Window internals, test shell/client/driver helpers, virtual monitor.
- **Integration role:** Validates new external constraint extension points against multiple window operations.
- **Risks:** Global mutable constraint state and sleeps (`g_usleep`) can create order/timing brittleness.
- **Study notes:** Constraint is attached via `display::window-created`, so behavior depends on event ordering at creation time.

## FILE: `sources/desktop/mutter/src/tests/generic.test.in`
- **Purpose:** Template for installed-tests `.test` launcher entries.
- **Important symbols/config:** sets `G_TEST_SRCDIR`, `G_TEST_BUILDDIR`, `MUTTER_REF_TEST_RESULT_DIR`, `MUTTER_GDCTL_TEST_RESULT_DIR`; runs `mutter-installed-dbus-session.py`.
- **Dependencies:** Meson substitutions (`@...@`), installed test binaries, shell environment.
- **Integration role:** Packaging/runtime glue for executing tests in controlled D-Bus session.
- **Risks:** Environment-variable wiring errors can silently redirect outputs or break ref-test artifacts.
- **Study notes:** Output format is TAP; test runs as session-type installed test.

## FILE: `sources/desktop/mutter/src/tests/hdr-metadata-unit-tests.c`
- **Purpose:** Verifies round-trip conversion between DRM HDR metadata struct and Mutter internal metadata, including equality semantics.
- **Important symbols/config:** `set_output_hdr_metadata`, `meta_set_drm_hdr_metadata`, `meta_output_hdr_metadata_equal`.
- **Dependencies:** native KMS connector internals and monitor test utils.
- **Integration role:** Protects correctness of HDR metadata marshaling between compositor and DRM API.
- **Risks:** Uses `memcmp` on structs in places; padding/normalization differences could be fragile.
- **Study notes:** Second test asserts semantic equality even when raw struct bytes differ.

## FILE: `sources/desktop/mutter/src/tests/hdr-metadata-unit-tests.h`
- **Purpose:** Declaration for HDR metadata test registration.
- **Important symbols/config:** `init_hdr_metadata_tests(void)`.
- **Dependencies:** Included by broader test runner.
- **Integration role:** Registration hook for HDR unit sub-suite.
- **Risks:** Minimal.
- **Study notes:** Confirms this file is intended for modular test aggregation.

