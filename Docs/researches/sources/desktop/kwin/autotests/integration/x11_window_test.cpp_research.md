# Research: sources/desktop/kwin/autotests/integration/x11_window_test.cpp

Source group: `group-010896-8b5b47b34cbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/integration/x11_window_test.cpp`

- **Purpose**
  - Large integration suite for `X11Window` behavior under KWin Wayland/Xwayland: state sync, geometry, focus, stacking, transient/modal policy, and X11 protocol interoperability.

- **Important symbols / configuration**
  - `X11WindowTest` test fixture with `initTestCase_data()` scale matrix (`1.0`, `2.0`) and dual-output setup.
  - Helper `createWindow(...)` centralizes XCB window creation + `WM_NORMAL_HINTS` + `Workspace::windowAdded` wait.
  - Utility helpers: `effectiveOpacity()`, `directionToVector()`, `expandRect()`.
  - Custom event/present helpers for RANDR emulation: `X11Display`, `X11Object`, `X11TestWindow`, plus `DestroyWindowOnFocusInTask` for focus-corner-case injection.

- **Dependencies**
  - KWin core/workspace/input APIs (`Workspace`, `VirtualDesktopManager`, `Window`, `X11Window`, `Compositor`, `X11EventFilter`).
  - X11/XCB stack: ICCCM/EWMH (`NETWinInfo`, `NETRootInfo`), RANDR, Present, SHM, XFixes, raw configure/restack/focus events.
  - Wayland-side test utilities and KWayland client objects for cross-protocol scenarios.

- **Integration role**
  - Regression coverage for protocol/state translation between KWin internals and X11 properties/events.
  - Verifies policy behavior (activation, layer transitions, focus restoration, per-output desktops, stacking semantics with `FromApplication` vs `FromTool`).
  - Includes historical bug-driven cases (fullscreen layer interaction, caption updates, focus recovery, RANDR fullscreen emulation).

- **Risks / fragile points**
  - Async/event-order sensitivity (`QSignalSpy::wait`, short waits like `10ms`) can cause flakiness.
  - Tests assume fixed movement/resize step granularity (`8` px logical increments).
  - External runtime dependency (`glxgears`) for `WM_NAME` path.
  - Heavy reliance on exact stacking order and focus timing across X11 + Wayland event loops.

- **Study notes**
  - Read by behavior cluster: maximize/fullscreen, interactive move/resize, constraints, transients/modals, stacking, RANDR, focus restoration.
  - `requested*` vs effective state assertions are important for understanding KWin’s two-layer state model.
  - RANDR test demonstrates per-connection mode emulation and viewport scaling expectations for fullscreen Xwayland clients.

---

## `sources/desktop/kwin/autotests/integration/x11keyread.cpp`

- **Purpose**
  - Tests “Legacy App Support” key eavesdropping from Wayland input into X11 clients (`XwaylandEavesdropsMode` policy).

- **Important symbols / configuration**
  - `X11KeyReadTest` data-driven over modes: `All`, `AllKeysWithModifier`, `NonCharacterKeys`, `None`.
  - `recievedX11EventsForInput(...)` injects Linux key codes and uses a keycode `0` press/release as a fence to know event propagation completed.
  - `X11EventRecorder` subscribes to XI2 key events on root and records press/release pairs as `KeyAction`.

- **Dependencies**
  - KWin input/options/seat/keyboard server side (`options->setXwaylandEavesdrops`, `waylandServer()->seat()->keyboard()`).
  - XCB XI2/XKB event handling.
  - Wayland test harness (`Test::setupWaylandConnection(...Seat)` and keyboard spies).

- **Integration role**
  - Validates security/usability boundary: when X11 apps may observe key events while focus may be on Wayland windows.
  - Covers plain letters, modifier-only, modified letters, and Alt-Tab/tabbox interaction behavior.

- **Risks / fragile points**
  - Event fence mechanism depends on special keycode-0 path and timing.
  - Raw keycode conversion (`detail - 0x08`) assumes standard XKB offset.
  - `tabBox()` coverage is compile-time gated (`KWIN_BUILD_TABBOX`) and environment-sensitive (`dbus-run-session` note).

- **Study notes**
  - The expectation matrix per mode is the core artifact; use it when changing eavesdrop policy.
  - `testWaylandWindowHasFocus()` is key to ensure Wayland clients still receive proper modifiers/key events irrespective of X11 eavesdrop mode.

---

## `sources/desktop/kwin/autotests/integration/xdgsession_test.cpp`

- **Purpose**
  - Integration tests for `xdg_session_v1` persistence/restore semantics for toplevels and window properties across reopen/reconnect flows.

- **Important symbols / configuration**
  - `TestXdgSession` fixture with 2-output topology and `AdditionalWaylandInterface::XdgSessionV1`.
  - `restoreTemplate(RestoreFuncs)` is the core pattern: add session entry, mutate window state, optionally mutate environment, restore and assert.
  - Data-driven maximize restore (`restoreMaximized_data()`), plus explicit tests for session replacement and mapped-toplevel protocol errors.

- **Dependencies**
  - KWin workspace/window/virtual desktop/output configuration APIs.
  - KWayland client session/toplevel session wrappers in `Test` utilities.
  - Wayland connection sync primitives to avoid cross-client event-order flakes.

- **Integration role**
  - Verifies which state survives session restore: position/size, keep-above/below, skip flags, maximize/fullscreen/minimize/no-border, shortcut, desktops.
  - Confirms behavior when environment changes between save and restore (output removed, desktop removed).
  - Exercises session identity and ownership rules (`created`, `restored`, `replaced`, protocol error cases).

- **Risks / fragile points**
  - Asynchronous configure/restore ordering can be flaky without explicit sync (noted in `replaceSession()`).
  - Restore expectations (e.g., offscreen fallback to `(0,0)`) are policy-sensitive and may break with future placement logic changes.
  - Tests assume stable output geometry and desktop indexing across setup/between/restore phases.

- **Study notes**
  - `restoreTemplate` is the best extension point for new restorable attributes.
  - Unknown-desktop tests encode fallback policy: drop missing desktops, do not promote to “all desktops.”

