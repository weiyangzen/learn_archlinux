# Research: sources/desktop/kwin/autotests/integration/keymap_creation_failure_test.cpp

Source group: `group-010891-a43ec8f97684`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/autotests/integration/input_stacking_order.cpp`

**Purpose**
- Integration test for pointer focus transitions when stacking order changes without pointer motion.

**Important symbols / configuration**
- `InputStackingOrderTest` with `initTestCase/init/cleanup`.
- `testPointerFocusUpdatesOnStackingOrderChange()` validates `Pointer::entered/left` and server-side `SeatInterface::focusedPointerSurface()`.
- Uses two virtual outputs (`1280x1024` each), pointer warped to first output center.

**Dependencies**
- Test harness: `kwin_wayland_test.h`, `Test::*` helpers.
- Core objects: `workspace()`, `waylandServer()->seat()`, `Window`.
- Client protocols: `KWayland::Client::{Surface, Pointer, Seat}`.

**Integration role**
- Guards correctness of compositor focus logic when `raiseWindow()` and window destruction alter topmost window.

**Risks**
- Event-order sensitivity (`entered/left` timing via `QSignalSpy::wait()`).
- Assumes deterministic active window selection after map.

**Study notes**
- Good reference for “focus follows stacking” behavior and dual verification (client signal + server focus state).

---

### FILE: `sources/desktop/kwin/autotests/integration/inputmethod_test.cpp`

**Purpose**
- Broad integration coverage for input method (virtual keyboard) behavior across text-input v2/v3, panel lifecycle, activation rules, and key forwarding.

**Important symbols / configuration**
- `InputMethodTest` contains many scenario tests: open/close, enable/disable, panel hide/unmap, focus switching, v2+v3 coexistence, styling merge logic, overlay placement, repeat-info behavior, IM activation from `QInputMethodQuery`.
- `initTestCase()` sets DBus service `org.kde.kwin.testvirtualkeyboard`, starts internal IM server.
- `init()` enables interfaces: `Seat`, `TextInputManagerV2`, `InputMethodV1`, `TextInputManagerV3`; sets IM mode `NonMouseInput`.

**Dependencies**
- KWin internals: `InputMethod`, `InputPanelV1Window`, `VirtualKeyboardDBus`, `waylandServer()->seat()`.
- Wayland unstable protocols: input-method-v1, text-input-v3 (QtWayland generated wrappers).
- Client stack: `KWayland::Client::*`, native `wl_*` API for seat v10 edge case.
- Linux input keycodes, DBus, Qt window/input classes.

**Integration role**
- Central regression net for IM activation/deactivation semantics, panel visibility, geometry effects on application windows, and protocol-version interop.

**Risks**
- High flake potential from async waits and implicit ordering assumptions.
- Complex shared state across tests (mode switches, focus surface changes) could leak if cleanup fails.
- Legacy/new seat protocol behavior divergence requires careful maintenance.

**Study notes**
- Key file to understand KWin’s IM pipeline: text-input signals → IM active state → panel window management → key/modifier forwarding.

---

### FILE: `sources/desktop/kwin/autotests/integration/internal_window.cpp`

**Purpose**
- Tests compositor-managed internal Qt windows (`InternalWindow`) for geometry sync, input delivery, interaction policies, and effect integration.

**Important symbols / configuration**
- `HelperWindow` (`QRasterWindow`) emits rich signals for enter/leave, mouse/key/touch/wheel.
- `InternalWindowTest` cases: geometry/move/resize, opacity sync, modifier-driven move/opacity wheel actions, popup behavior, scale, effect-window mapping, reentrant move/resize safety, popup dismissal.
- Uses runtime config rewrites in `MouseBindings` and `workspace()->slotReconfigure()`.

**Dependencies**
- `internalwindow.h`, input path (`pointer_input`), effects API (`effecthandler.h`), workspace stack.
- Wayland test seat/keyboard for event injection.
- Qt windowing/events and Linux input codes.

**Integration role**
- Verifies KWin’s own UI windows behave as first-class windows for placement/input/effects and obey global bindings.

**Risks**
- Behavior depends on config side effects (`MouseBindings`), potentially brittle if defaults change.
- Timing reliance (`QTRY_COMPARE`) around event dispatch and geometry propagation.

**Study notes**
- Useful for understanding how non-client (compositor-owned) windows bridge Qt events and KWin window model.

---

### FILE: `sources/desktop/kwin/autotests/integration/keyboard_input_test.cpp`

**Purpose**
- Focused tests for keyboard routing details: implicit grabs, global shortcut suppression, and server-side key repeat events.

**Important symbols / configuration**
- `KeyboardInputTest` keeps two independent Wayland connections/keyboards/windows.
- `implicitGrab()` and `implicitGrabByClosedWindow()` track held keys across focus/closure transitions.
- `globalShortcut()` (guarded by `KWIN_BUILD_GLOBALSHORTCUTS`) ensures shortcut keys aren’t leaked to clients.
- `testServerSideKeyRepeat()` expects `key_state_repeated` event.

**Dependencies**
- Test wrapper `Test::WlKeyboard`, `Test::Connection`.
- `workspace()->activateWindow()`, global shortcut subsystem (`KGlobalAccel` when enabled).

**Integration role**
- Protects compositor correctness for key ownership and secure shortcut handling across focus changes and client lifecycle.

**Risks**
- Contains explicit TODO noting current behavior may be incorrect for enter timing during grabs.
- Shortcut tests compile-time gated; coverage depends on build flags.

**Study notes**
- Good minimal source for protocol-level keyboard event expectations (`pressed/repeated/released`) in KWin tests.

---

### FILE: `sources/desktop/kwin/autotests/integration/keyboard_layout_test.cpp`

**Purpose**
- Validates keyboard layout management, DBus switching, policy scopes (global/desktop/window/app), per-layout shortcuts, and NumLock persistence.

**Important symbols / configuration**
- `KeyboardLayoutTest` listens to DBus signals from `org.kde.keyboard` (`layoutListChanged`, `layoutChanged`).
- Uses `layoutGroup` in `kxkbrc` and helper methods `reconfigureLayouts()`, `resetLayouts()`, `changeLayout()`, `callSession()`.
- Tests policies: `SwitchMode` values (`Desktop`, `Window`, `WinClass`) and per-output desktop behavior.
- `testNumLock()` toggles `KWIN_FORCE_NUM_LOCK_EVALUATION` and input config `Keyboard/NumLock`.

**Dependencies**
- `keyboard_input`, `keyboard_layout`, `VirtualDesktopManager`, `KGlobalAccel`, DBus session services.
- Window creation via Wayland xdg toplevels for policy association.

**Integration role**
- Main regression suite for user-visible layout switching semantics and persisted policy state across pseudo-session save/load.

**Risks**
- Heavy dependence on DBus signal timing and session method availability.
- Policy reset logic intentionally mutates config; fragile if config schema changes.

**Study notes**
- Canonical reference for how KWin maps layout state to desktop/window/application scopes and how state is restored.

---

### FILE: `sources/desktop/kwin/autotests/integration/keymap_creation_failure_test.cpp`

**Purpose**
- Crash regression test for invalid XKB setup (BUG 381210), ensuring pointer button events do not crash when keymap creation fails.

**Important symbols / configuration**
- `initTestCase()` deliberately poisons `XKB_DEFAULT_*` env vars and writes invalid layout config (`no`).
- Single test `testPointerButton()` sends left press/release.

**Dependencies**
- Keyboard/layout initialization path indirectly, plus pointer event pipeline.
- Minimal reliance on rendering/window management.

**Integration role**
- Defensive stability test for degraded keyboard initialization paths.

**Risks**
- Environment poisoning is broad; isolation relies on test process setup correctness.

**Study notes**
- Small but high-value fault-injection pattern: break keymap init, then exercise unrelated input path.

---

### FILE: `sources/desktop/kwin/autotests/integration/kwin_wayland_test.cpp`

**Purpose**
- Core implementation of the Wayland integration test harness (`WaylandTestApplication`, virtual devices, output config helpers, utility protocol wrappers).

**Important symbols / configuration**
- `WaylandTestApplication` constructor sets isolated HOME/test mode, default config, session/backend selection (`VirtualBackend` vs `DrmBackend`), env normalization.
- `performStartup()` builds KWin runtime stack: input method/options/backend/input/compositor/workspace/plugins/server/Xwayland.
- Virtual input device provisioning (`virtualPointer/Keyboard/Touch/Tablet*`).
- `Test::setOutputConfig()` converts logical `OutputInfo` into backend output + `OutputConfiguration`.
- `Test::SimpleKeyboard` decodes keymap/modifiers/key events via xkbcommon and emits received text/keysyms.

**Dependencies**
- Broad KWin core: compositor, workspace, input, plugins, backends, wayland server, optionally Xwayland.
- Qt plugin imports and protocol/client infrastructure.
- Low-level system calls (`mmap`, `socket`, `unistd`), xkbcommon.

**Integration role**
- Foundation used by nearly all integration tests; controls startup lifecycle, test isolation, and virtual I/O.

**Risks**
- Harness bugs can invalidate large portions of test suite.
- Startup/teardown ordering is sensitive (effects/plugins/Xwayland/input teardown sequence).

**Study notes**
- Essential entry point for understanding how tests boot a full in-process KWin compositor environment.

---

### FILE: `sources/desktop/kwin/autotests/integration/kwin_wayland_test.h`

**Purpose**
- Public test harness API and protocol wrapper declarations used across integration tests.

**Important symbols / configuration**
- `WAYLANDTEST_MAIN[_OPT]` macros establish QPA environment and run `WaylandTestApplication`.
- `Test::AdditionalWaylandInterface` bitflags enumerate optional globals (seat, text-input v2/v3, layer-shell, fake-input, output mgmt, tablet, etc.).
- Core helpers: connection lifecycle (`setupWaylandConnection`, `destroyWaylandConnection`), input injection (`keyboardKeyPressed`, pointer/touch/tablet events), surface creation/render helpers, wait/sync functions.
- Rich wrapper classes for unstable/auxiliary protocols (`TextInputV3`, `LayerSurfaceV1`, output mgmt v2, screencasting, activation, session, primary selection, key state, tablet, etc.).
- `Test::Connection` aggregates all client-side handles.

**Dependencies**
- Extensive QtWayland generated headers and KWayland client types.
- KWin core types (`Window`, `InputDevice`, outputs, transforms).

**Integration role**
- Contract layer that standardizes protocol access and event injection across all integration tests.

**Risks**
- Large API surface; interface/version drift can silently break many tests.
- Mixed legacy (`KWayland::Client::Seat`) and newer wrappers (`WlSeat`) adds maintenance complexity.

**Study notes**
- Best map of available test primitives and supported protocol coverage in KWin integration tests.

---

### FILE: `sources/desktop/kwin/autotests/integration/kwinbindings_test.cpp`

**Purpose**
- Tests KWin binding behaviors: directional window switching and moving windows to specific virtual desktops via shortcuts/scripts.

**Important symbols / configuration**
- `testSwitchWindow()` invokes KGlobalAccel DBus `invokeShortcut` for directional switching.
- `testSwitchWindowScript()` runs temporary scripts calling `workspace.slotSwitchWindow*`.
- `testWindowToDesktop()` data-driven desktop targets (2..20), validates `Window::desktopsChanged`.

**Dependencies**
- `Scripting`, `VirtualDesktopManager`, workspace activation logic.
- DBus interface `org.kde.kglobalaccel.Component`.

**Integration role**
- Verifies user-facing shortcut bindings and scripting endpoints are wired to workspace actions.

**Risks**
- Depends on DBus service availability and shortcut naming stability.
- Timing sensitivity in asynchronous desktop/window state changes.

**Study notes**
- Useful when changing shortcut action names, scripting slots, or virtual desktop mapping logic.

---

### FILE: `sources/desktop/kwin/autotests/integration/layershellv1window_test.cpp`

**Purpose**
- Comprehensive tests for layer-shell v1 window placement, layering, exclusivity/work area, activation policy, and screen-edge interactions.

**Important symbols / configuration**
- `LayerShellV1WindowTest` covers output targeting, anchors/margins/fill, protocol layer→KWin layer mapping, dynamic layer change, exclusive zone effects on `PlacementArea`, reconfiguration after output layout move.
- Tests keyboard interactivity modes (`none`, `on-demand`) and activation behavior per layer.
- `testUnconfiguredBuffer()` expects Wayland protocol error on invalid initial commit.
- Uses interfaces: `LayerShellV1`, `ScreenEdgeV1`.

**Dependencies**
- `OutputConfiguration`, `workspace()->clientArea()`, `ScreenEdges`.
- Wayland layer-shell and auto-hide screen-edge protocol wrappers from test harness.

**Integration role**
- Primary regression suite for desktop-shell components (panels/docks/overlays) under layer-shell protocol.

**Risks**
- Geometry assertions are strict and may break with legitimate policy changes.
- Screen-edge timing (`ElectricBorderDelay`) and pointer motion sequencing can be flaky.

**Study notes**
- Key source for KWin’s interpretation of anchor/exclusive-edge semantics and work-area calculation.

---

### FILE: `sources/desktop/kwin/autotests/integration/lockscreen.cpp`

**Purpose**
- Validates input/security behavior while screen is locked: stacking, event suppression, shortcut filtering, effects interception, move/resize cancellation, and touch handling.

**Important symbols / configuration**
- `LOCK` / `UNLOCK` macros coordinate with `KScreenLocker::KSldApp`.
- `showWindow()` helper maps a test toplevel and returns handles.
- Tests pointer motion/buttons/axis, keyboard delivery, screen-edge suppression, effect input grabs, global shortcuts (including lock shortcut), and lockscreen window layer.
- `HelperEffect` captures effect-level input callbacks.

**Dependencies**
- `waylandServer()->isScreenLocked()`, `ScreenLocker::KSldApp`, `effects`, `screenEdges`, `KGlobalAccel`.
- Input injection helpers and seat client objects.

**Integration role**
- Security-critical guardrail ensuring lock state isolates client/effect input and only permits intended lock workflow behavior.

**Risks**
- Lock/unlock mechanism relies on internal child lookup (`LogindIntegration`) and method invocation; potentially brittle.
- Multiple timing-sensitive waits around lock state transitions and input events.

**Study notes**
- Strong reference for expected lock-state input policy boundaries in KWin.

