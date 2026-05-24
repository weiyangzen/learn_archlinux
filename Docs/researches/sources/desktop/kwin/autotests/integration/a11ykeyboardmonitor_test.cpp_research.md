# Research: sources/desktop/kwin/autotests/integration/a11ykeyboardmonitor_test.cpp

Source group: `group-010889-8a2b06ee65f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/kwin/autotests/integration/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/integration/CMakeLists.txt)
- **Purpose:** Defines the integration-test build graph: shared static test framework (`KWinIntegrationTestFramework`), protocol codegen, and dozens of `integrationTest(...)` executables registered via CTest.
- **Important symbols/config:** `integrationTest()` function (handles `SRCS/LIBS/OPTIONAL_LIBS/PROPERTIES/BUILTIN_EFFECTS`), `add_test(NAME kwin-...)` wrapped with `dbus-run-session`, conditional blocks for `KWIN_BUILD_*`, `TARGET ...` checks, and per-test compile defs for DRM variants.
- **Dependencies:** Qt Test/Concurrent, Wayland client libs, Plasma KWayland client, `kwin`, XKB, libdrm, optional X11/XCB pieces, optional PipeWire/Activities/libei.
- **Integration role:** Central orchestration point tying test source files to optional platform features; ensures feature-gated tests only build/run when corresponding components exist.
- **Risks:** Coverage can silently shrink under feature flags; optional targets change link surface across environments; resource locks (`vkms`) and `RUN_SERIAL` imply contention-sensitive tests.
- **Study notes:** Track each `integrationTest(NAME ...)` to its source file and feature guard to understand why CI matrices differ across builds.

## [sources/desktop/kwin/autotests/integration/a11ykeyboardmonitor_test.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/integration/a11ykeyboardmonitor_test.cpp)
- **Purpose:** Verifies a11y keyboard monitor/grab/grabbed-keystroke D-Bus behavior and interaction with normal Wayland key delivery.
- **Important symbols/config:** `A11yKeyboardWatcher`, `A11yKeyboardGrabber`, `A11yKeyboardStrokeGrabber`, `KeyStroke` DBus marshalling operators, tests for `WatchKeyboard`, `GrabKeyboard`, `SetKeyGrabs`, and caps-lock double-press fallback.
- **Dependencies:** `org.freedesktop.a11y.KeyboardMonitor` DBus interface, Wayland test harness seat/keyboard, Linux keycodes, XKB keysyms.
- **Integration role:** Protects accessibility input-routing semantics: observe-only vs exclusive grab vs selective modifier-based grabs.
- **Risks:** Highly timing-sensitive (`QSignalSpy::wait`, key repeat expectations); depends on DBus service behavior and exact state/keycode/keysym mappings.
- **Study notes:** The “press caps lock twice” path is a policy edge case; useful anchor for diagnosing regressions in modifier-grab logic.

## [sources/desktop/kwin/autotests/integration/activation_test.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/integration/activation_test.cpp)
- **Purpose:** Broad activation/focus policy suite: directional window switching, fullscreen/maximized activation order, XDG activation token validity, focus-stealing prevention levels, layer-shell activation behavior, global-shortcut token flow, dialog-parent focus fallback.
- **Important symbols/config:** `setupWindows()`, `TokenSpy : InputEventSpy`, `generateActivationToken()`, `createX11Window()` (X11-only), repeated use of `options->setFocusStealingPreventionLevel(...)` across `Low/High/Extreme/None`.
- **Dependencies:** Workspace/input stack, xdg-activation protocol, layer-shell protocol, Wayland seat/pointer/keyboard simulation, optional X11/XCB.
- **Integration role:** Core policy contract tests for user-focus security and UX consistency across Wayland and X11 interop paths.
- **Risks:** Many async waits with short timeouts; behavior tightly coupled to “last interaction serial” semantics; conditional compilation can hide interop regressions when X11 is off.
- **Study notes:** This file is a primary reference for intended focus-stealing rules; map each scenario to focus level to understand expected activation outcomes.

## [sources/desktop/kwin/autotests/integration/activities_test.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/integration/activities_test.cpp)
- **Purpose:** Confirms invalid activity IDs are rejected when assigning window activities.
- **Important symbols/config:** `kwinApp()->setUseKActivities(true)`, `testSetOnActivitiesValidates()`, DBus cleanup call to quit `org.kde.ActivityManager`.
- **Dependencies:** Activities subsystem, X11 window creation via XCB/ICCCM, Wayland compositor test runtime.
- **Integration role:** Guards activity-assignment validation so windows cannot bind to nonexistent activities.
- **Risks:** Assumes `foo`/`bar` are absent in test environment; external `kactivitymanagerd` lifecycle can introduce environmental variability.
- **Study notes:** Good minimal test for activity validation path; not a broad activities behavior suite.

## [sources/desktop/kwin/autotests/integration/bounce_keys_test.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/integration/bounce_keys_test.cpp)
- **Purpose:** Verifies accessibility Bounce Keys filtering and its interaction with key repeat.
- **Important symbols/config:** Writes `kaccessrc` (`BounceKeys=true`, `BounceKeysDelay=200`), tests `testBounce()` and `testBounceKeyRepeat()` with synthetic timestamps.
- **Dependencies:** Wayland keyboard seat, keyboard input path, accessibility config loading.
- **Integration role:** Regression coverage for debouncing logic: duplicate quick presses blocked, legitimate held-key repeats preserved.
- **Risks:** Depends on timing assumptions and repeat behavior; mutates shared config file state.
- **Study notes:** Useful for checking regressions where debounce logic accidentally suppresses repeats or releases.

## [sources/desktop/kwin/autotests/integration/buttonrebind_test.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/integration/buttonrebind_test.cpp)
- **Purpose:** End-to-end tests for the `buttonsrebind` plugin across mouse, keyboard-sequence, tablet tool/pad/ring/dial mappings, disabled mappings, and cursor sync.
- **Important symbols/config:** `s_pluginName`, heavy use of `kcminputrc` groups (`ButtonRebinds/...`), plugin reload via `pluginManager()->unloadPlugin/loadPlugin`, data-driven key/modifier cases.
- **Dependencies:** Plugin manager, KConfig, pointer/tablet input subsystems, Wayland keyboard/pointer clients.
- **Integration role:** Validates config-driven remapping pipeline from settings file to emitted input events.
- **Risks:** Frequent plugin reload + signal ordering assertions can be flaky; cleanup removes config file and may be brittle if path/state differs.
- **Study notes:** Strong reference for mapping schema in `kcminputrc`; includes uncommon tablet ring/dial axis-to-key scenarios.

## [sources/desktop/kwin/autotests/integration/dbus_interface_test.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/integration/dbus_interface_test.cpp)
- **Purpose:** Validates `org.kde.KWin.getWindowInfo` DBus contract for invalid UUID, Wayland window, and X11 window cases.
- **Important symbols/config:** `getWindowInfo()` helper, expected `QVariantMap` fields, property mutation checks (`minimized`, `keepAbove`, `skipTaskbar`, `excludeFromCapture`, etc.), desktop reassignment checks.
- **Dependencies:** KWin DBus interface, virtual desktop manager, Wayland surfaces, optional X11/NETWM/XCB.
- **Integration role:** API-level compatibility test for external consumers querying window metadata.
- **Risks:** Schema equality assertions are sensitive to field changes; some fields are environment-dependent and explicitly excluded for X11.
- **Study notes:** Treat this as a de facto spec for DBus window-info keys and expected semantics.

## [sources/desktop/kwin/autotests/integration/debug_console_test.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/integration/debug_console_test.cpp)
- **Purpose:** Tests `DebugConsoleModel` tree structure and live updates for X11 managed/unmanaged, Wayland, and internal windows; also checks debug console destruction on close.
- **Important symbols/config:** `topLevelTest` model index validation, `HelperWindow` for internal window path, `testClosingDebugConsole()` for BUG 369858 regression.
- **Dependencies:** `debug_console` model/UI classes, Qt model signals, optional X11 helpers, external `glxgears` process in one test.
- **Integration role:** Ensures developer-debug tooling reflects current window sets and handles lifecycle cleanup.
- **Risks:** `glxgears` dependency may be unavailable; model tests rely on asynchronous rowsInserted/rowsRemoved timing; existing internal windows can affect assumptions.
- **Study notes:** Good place to understand debug model category layout and per-window property rows.

## [sources/desktop/kwin/autotests/integration/decoration_input_test.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/integration/decoration_input_test.cpp)
- **Purpose:** Comprehensive decoration/input interaction suite: wheel actions on titlebar, double click/tap commands, hover cursors, move/resize initiation, modifier+mouse operations, touch hover-leave behavior, tooltip key-event passthrough.
- **Important symbols/config:** `showWindow()` helper creates server-side decorated xdg-toplevel; config writes in `MouseBindings/Windows/Desktops`; `EventHelper` event filter for hover events; multiple data-driven tests.
- **Dependencies:** Decoration bridge/settings (`KDecoration3`), pointer/touch/keyboard input stacks, xdg-decoration protocol, internal tooltip window behavior.
- **Integration role:** Regression guard for user-facing decorated-window ergonomics and input routing correctness.
- **Risks:** Several known limitations are marked with `QEXPECT_FAIL`; heavy runtime config mutation + `slotReconfigure()` can create inter-test coupling; many timing-driven assertions.
- **Study notes:** Key file for understanding how decoration hit-testing and modifier-command policies are expected to behave under Wayland tests.

