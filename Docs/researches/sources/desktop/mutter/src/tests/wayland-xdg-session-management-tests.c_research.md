# Research: sources/desktop/mutter/src/tests/wayland-xdg-session-management-tests.c

Source group: `group-011657-03e845225d75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/wayland-fullscreen-test.c`
- **Purpose:** Verifies Wayland toplevel fullscreen behavior (geometry, ack state, and visual output) including fullscreen toggle/unfullscreen/refullscreen cycles.
- **Important symbols/config:**
  - Globals: `test_context`, `test_driver`, `virtual_monitor`, `wayland_test_client`, `test_window`.
  - Helpers: `wait_for_first_frame()`, `wait_for_window_added()`, `assert_wayland_surface_size`.
  - Tests: `toplevel_fullscreen`, `toplevel_fullscreen_ref_test`.
  - `MUTTER_PRIVILEGED_TEST` switches between VKMS config (`vkms-640x480.xml`) and `meta_create_test_monitor()`.
- **Dependencies:** Meta test framework (`MetaContextTest`), Wayland test driver/client utilities, internal Wayland surface/window APIs, ref-test image verification.
- **Integration role:** End-to-end regression test connecting monitor config, Wayland configure/ack flow, and compositor rendering.
- **Risks / study notes:** Busy-wait loops on main context can flake if signals never arrive; strict hardcoded sizes (`640x480`, `10x10`) couple test to monitor fixture.

### `sources/desktop/mutter/src/tests/wayland-global-filter-tests.c`
- **Purpose:** Tests Wayland global filtering: only an allowed client should see a registered dummy global.
- **Important symbols/config:**
  - `dummy_global_filter()` checks `meta_wayland_client_matches()`.
  - `registry_filter()` creates 3 clients, spawns registry-reading threads, and validates visibility before/after global removal.
  - Dummy protocol via `dummy_interface` and `wl_global_create()`.
- **Dependencies:** Wayland server/client APIs, `MetaWaylandFilterManager`, `MetaWaylandClient`, GLib threads.
- **Integration role:** Validates compositor-side per-client global exposure policy.
- **Risks / study notes:** Threaded client teardown timing and `client-destroyed` signal ordering are critical; test assumes deterministic roundtrip visibility.

### `sources/desktop/mutter/src/tests/wayland-idle-inhibit-tests.c`
- **Purpose:** Smoke test for immediate create/destroy of idle-inhibit client.
- **Important symbols/config:** `idle_inhibit_instant_destroy()` launches `"idle-inhibit"` test client, finishes it, then runs a 1-second loop via `g_timeout_add_seconds`.
- **Dependencies:** Wayland test runner/utils, GLib main loop.
- **Integration role:** Catches crashes/use-after-free around short-lived idle-inhibit objects.
- **Risks / study notes:** Minimal assertions (no explicit protocol-state check); mainly stability coverage.

### `sources/desktop/mutter/src/tests/wayland-keyboard-tests.c`
- **Purpose:** Validates keyboard event sequencing, modifier ordering, shortcut handling, and focus switch behavior.
- **Important symbols/config:**
  - `wait_for_sync_point()` uses Wayland test driver synchronization.
  - Tests: `keyboard_event_order`, `keyboard_event_order2`, `keyboard_client_shortcut`, `keyboard_focus_switch`.
  - Injected keys via `ClutterVirtualInputDevice` (`KEY_LEFTSHIFT`, `KEY_LEFTMETA`, `KEY_TAB`, `KEY_F`).
  - Headless + `META_CONTEXT_TEST_FLAG_TEST_CLIENT`; privileged mode exits early.
- **Dependencies:** Clutter seat/input, Linux input keycodes, Wayland test client/driver, monitor setup.
- **Integration role:** Exercises compositor input pipeline and shortcut/focus transitions visible to Wayland clients.
- **Risks / study notes:** Sync-point contracts with external test clients must stay aligned; key timing-sensitive logic can be flaky.

### `sources/desktop/mutter/src/tests/wayland-stable-rounding-test.c`
- **Purpose:** Ensures geometry rounding remains stable when monitor config changes; includes pixel ref-test.
- **Important symbols/config:**
  - Assertions on surface size vs buffer size (`assert_wayland_surface_size`, `assert_wayland_buffer_size`).
  - `stable_rounding()` switches to `"stable-rounding.xml"` and checks logical monitor layout and resized dimensions.
  - `stable_rounding_ref_test()` verifies fullscreen ack + reference rendering.
- **Dependencies:** Wayland window/surface internals, monitor manager APIs, ref-test utilities.
- **Integration role:** Guards fractional-scaling/rounding regressions during mode/layout changes.
- **Risks / study notes:** Hardcoded expected geometry (`638x480`, etc.) may need updates with algorithm changes; relies on sync-point choreography.

### `sources/desktop/mutter/src/tests/wayland-subsurface-tests.c`
- **Purpose:** Covers subsurface edge cases: remap, reparent, invalid subsurfaces, and parent-unmapped popup interaction.
- **Important symbols/config:**
  - Simple client tests: `subsurface_remap_toplevel`, `subsurface_corner_cases`, `subsurface_reparenting`.
  - `subsurface_invalid_subsurfaces()` expects Wayland communication warnings.
  - `subsurface_parent_unmapped()` uses virtual pointer, `window-added`, `effects-completed`, and test-driver `sync-point`.
- **Dependencies:** Wayland test runner/driver/client, Clutter virtual pointer, internal surface/actor/window APIs, GSettings (`org.gnome.mutter:auto-maximize`).
- **Integration role:** High-value behavioral coverage of popup/subsurface lifecycle with user-like pointer input.
- **Risks / study notes:** Heavy event sequencing and signal wiring; brittle if animation/effects timing changes.

### `sources/desktop/mutter/src/tests/wayland-x11-interop-tests.c`
- **Purpose:** Tests restricted exposure and service-channel access for `mutter_x11_interop`, including X11 parent assignment for Wayland windows.
- **Important symbols/config:**
  - `get_x11_interop()` scans registry for protocol global.
  - `regular_client_thread_func()` asserts global hidden by default.
  - `service_client_thread_func()` opens fd via DBus `org.gnome.Mutter.ServiceChannel`, creates Wayland surface, calls `mutter_x11_interop_set_x11_parent`.
  - `meta_test_wayland_client_x11_interop_x11_parent()` verifies `transient_for` links Wayland child to X11 parent.
- **Dependencies:** Wayland client APIs, DBus proxy/Unix FD passing, test client utilities, X11 window internals.
- **Integration role:** Verifies security boundary + portal/backend integration path for X11 parenting.
- **Risks / study notes:** Multi-thread + DBus + protocol handshake complexity; service availability and synchronization are potential flake points.

### `sources/desktop/mutter/src/tests/wayland-xdg-activation-tests.c`
- **Purpose:** Validates xdg-activation semantics with/without serials and with specific input-trigger types.
- **Important symbols/config:**
  - `toplevel_activation_no_serial`, `toplevel_activation_before_mapped`.
  - `toplevel_activation_serial(client_arg, device_type)` reusable path for button/key press/release.
  - Uses `focus-new-windows` GSettings strict mode and virtual pointer/keyboard injection.
- **Dependencies:** Wayland test runner/driver, Clutter input, libevdev key definitions, stack/focus APIs.
- **Integration role:** Ensures compositor honors activation tokens/serial gating and focus stacking rules.
- **Risks / study notes:** Focus policy setting is global mutable state; cleanup (`g_settings_reset`) is essential to avoid cross-test bleed.

### `sources/desktop/mutter/src/tests/wayland-xdg-foreign-tests.c`
- **Purpose:** Tests `xdg-foreign` parent-chain establishment across multiple windows.
- **Important symbols/config:** `xdg_foreign_set_parent_of()` waits for sync, finds windows 1..4, asserts transient chain `4->3->2->1`.
- **Dependencies:** Wayland test runner/driver/client, core window transient APIs.
- **Integration role:** Confirms foreign-handle parenting is translated into Mutter transient relationships.
- **Risks / study notes:** Assumes fixed client window titles and deterministic creation order.

### `sources/desktop/mutter/src/tests/wayland-xdg-session-management-tests.c`
- **Purpose:** Extensive coverage of xdg session management: instantiate/replace/restore window state across relaunches and monitor topology changes.
- **Important symbols/config:**
  - Session ID capture via `session-instantiated` signal (`on_session_instantiated`).
  - Restore tests for plain size/position, fullscreen, maximized, tiled, tiled-fraction, and monitor-removed fallback.
  - Uses pending configure serial checks (`meta_window_wayland_get_pending_serial`, `peek_configuration`) before assertions.
  - `MUTTER_DEBUG_SESSION_MANAGEMENT_PROTOCOL=1`; some tests disabled in privileged mode.
- **Dependencies:** Session manager, monitor manager/logical monitor, compositor window-drag APIs, Clutter input, Wayland window internals.
- **Integration role:** Core regression suite for persistence of window placement/state in realistic multi-monitor flows.
- **Risks / study notes:** Long, stateful tests with many waits and topology mutations; tile-fraction restore is explicitly known imperfect (documented in test).

### `sources/desktop/mutter/src/tests/wayland-xdg-shell-tests.c`
- **Purpose:** Broad xdg-shell behavioral/regression coverage: invalid actions/geometry, size limits, bounds, fullscreen fixed-size behavior, focus/configure interactions, interactive resize, show-state transitions.
- **Important symbols/config:**
  - Helpers: `wait_for_sync_point`, `find_client_window`, `wait_for_paint`, strut setters/clearers, cursor wait.
  - Tests include warning-path checks (`g_test_expect_message`) and ref-tests.
  - Bounds tests combine struts + multi-monitor pointer placement to validate per-monitor bounds.
  - Uses low-level Wayland configure inspection (`MetaWaylandWindowConfiguration`).
- **Dependencies:** Wayland runner/driver/client, workspace/strut internals, cursor tracker, monitor manager, test clients, ref-test infra.
- **Integration role:** Central integration suite for xdg_toplevel policy and compositor-client contract correctness.
- **Risks / study notes:** Very broad surface area; sensitive to policy defaults (`center-new-windows`) and geometry constants.

### `sources/desktop/mutter/src/tests/wayland-xdg-toplevel-suspended-tests.c`
- **Purpose:** Tests suspended-state behavior by driving compositor actions from client-emitted sync commands.
- **Important symbols/config:**
  - Command enum for workspace next/prev, activate window, clone, show/hide “screen shield”.
  - `on_toplevel_suspended_sync_point()` dispatches actions using `surface_resource` and display/workspace/compositor APIs.
  - `toplevel_suspended()` ensures 2 workspaces and runs `"xdg-toplevel-suspended"` client.
- **Dependencies:** Wayland test driver sync-point signal, workspace manager, compositor groups, window actor/surface internals.
- **Integration role:** Validates suspension semantics across visibility/activation/workspace context changes.
- **Risks / study notes:** Mixes protocol control and compositor scene graph manipulation; fake screen-shield behavior may diverge from production shell logic.

### `sources/desktop/mutter/src/tests/wayland-xdg-toplevel-tag-tests.c`
- **Purpose:** Verifies xdg toplevel tag propagation to `MetaWindow`.
- **Important symbols/config:** `toplevel_tag()` checks initial `meta_window_get_tag()==NULL`, then after sync point expects `"topleveltag-test"`.
- **Dependencies:** Wayland runner/driver/client + core window tag API.
- **Integration role:** Simple contract test for tag metadata exposure.
- **Risks / study notes:** Small scope; relies on client-side timing via sync points.

### `sources/desktop/mutter/src/tests/window-config-tests.c`
- **Purpose:** Tests `MetaWindowConfig` mutation during initial configure for fullscreen and explicit position/size, across Wayland and X11 clients.
- **Important symbols/config:**
  - `on_window_created()` attaches per-window `configure` handler.
  - `on_configure_fullscreen()` sets initial `is_fullscreen=TRUE`.
  - `on_configure_position_size()` sets fullscreen false + `position(50,75)` + `size(300,200)`.
  - Assertions include frame/buffer rect and Wayland surface buffer dimensions.
- **Dependencies:** Test context/client APIs, `meta/meta-window-config.h`, Wayland surface internals, virtual monitor fixture.
- **Integration role:** Validates compositor-side programmable initial placement/state via `MetaWindowConfig`.
- **Risks / study notes:** Signal hookup/disconnect correctness is crucial; X11 tests skipped in privileged CI due Xwayland limitations.

### `sources/desktop/mutter/src/tests/window-created-tests.c`
- **Purpose:** Verifies `window-created` signal can drive immediate window state changes (maximize) and that geometry/surface follow.
- **Important symbols/config:**
  - `on_window_created()` calls `meta_window_maximize`.
  - `wait_for_window_added()` waits `effects-completed`.
  - `test_display_window_created()` checks maximized frame/surface equals monitor.
- **Dependencies:** Test client/context APIs, window actor/surface internals, virtual monitor.
- **Integration role:** Regression test for lifecycle signal timing and post-create state application.
- **Risks / study notes:** In `test_display_window_created_x11()`, non-privileged path calls Wayland variant (likely copy/paste bug or intentional temporary shortcut); worth verifying intent.

### `sources/desktop/mutter/src/tests/window-mapped-inhibit-tests.c`
- **Purpose:** Tests `meta_window_inhibit_mapped()` / `meta_window_uninhibit_mapped()` behavior, including reference counting via multiple inhibits.
- **Important symbols/config:**
  - Condition helpers (`window_is_hidden`/`not_hidden`) with polling loop.
  - `test_window_mapped_inhibit()` single inhibit/uninhibit flow.
  - `test_window_mapped_inhibit_multiple()` validates nested inhibit semantics.
  - Wayland + X11 variants; privileged mode skips X11.
- **Dependencies:** Meta test clients, core window mapped-inhibit API, Wayland context fixtures.
- **Integration role:** Ensures compositor visibility inhibition API works predictably for feature code that temporarily suppresses mapping.
- **Risks / study notes:** Polling-based waits can hang on regressions; no timeout guard.

### `sources/desktop/mutter/src/tests/x11-compositor-checker.c`
- **Purpose:** Standalone helper binary: returns success if an X11 compositor owns `_NET_WM_CM_Sn`.
- **Important symbols/config:** `has_compositor()` builds atom name and checks selection owner; `main()` prints status and exits `0`/`1`.
- **Dependencies:** Xlib (`XOpenDisplay`, `XGetSelectionOwner`, atoms).
- **Integration role:** Used by xwayland tests to externally verify compositor selection ownership.
- **Risks / study notes:** No null-display guard before using `dpy`; assumes valid `DISPLAY`.

### `sources/desktop/mutter/src/tests/xwayland-tests.c`
- **Purpose:** Xwayland resilience/integration tests: compositor-selection ownership, clipboard selection behavior across Xwayland crash/restart, crash impact isolation, and activation stress.
- **Important symbols/config:**
  - Utilities: `test_client_do_check`, `test_client_wait_check`, `ensure_xwayland`.
  - `meta_test_xwayland_restart_selection()` kills Xwayland, expects warnings, verifies transfer from null source path.
  - `meta_test_xwayland_crash_only_x11()` ensures X11 windows disappear cleanly post-crash.
  - `meta_test_xwayland_compositor_selection()` spawns `x11-compositor-checker` with public Xwayland display name.
- **Dependencies:** Meta selection APIs, Xwayland manager signaling, test client framework (X11/Wayland), GLib subprocess/async loop.
- **Integration role:** Critical reliability suite for Xwayland crash recovery and mixed-stack behavior.
- **Risks / study notes:** Uses expected warning-message matching and process signaling; timing-sensitive and environment-dependent (Xwayland startup/crash recovery).

