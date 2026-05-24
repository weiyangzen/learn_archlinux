# Research: sources/desktop/kwin/autotests/integration/test_virtualkeyboard_dbus.cpp

Source group: `group-010895-fbc3bc9cd208`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/integration/test_helpers.cpp`

- **Purpose**: Central integration-test utility layer for KWin Wayland tests. It creates client connections, binds optional globals, provides render/show/wait helpers, and wraps many unstable protocol objects in small QtWayland-based test classes.
- **Important symbols/configuration**:
  - Global connection singleton: `static std::unique_ptr<Connection> s_waylandConnection`.
  - Lifecycle: `setupWaylandConnection(flags)`, `destroyWaylandConnection()`, `Connection::setup()`, `Connection::~Connection()`, `Connection::sync()`.
  - Interface gating via `AdditionalWaylandInterfaces` flags (seat, data device, layer shell, xdg decoration, screencast, fake input, color manager, fifo, xdg activation/session, tablet v2, primary selection, toplevel drag, dmabuf, viewporter, etc.).
  - Protocol wrappers emitting Qt signals: `XdgSurface`, `XdgToplevel`, `XdgPopup`, `LayerSurfaceV1`, `XdgToplevelDecorationV1`, `WpTablet*`, `WpPrimarySelection*`, `WlSeat/WlKeyboard/WlPointer/WlTouch`, etc.
  - Input injection helpers: `keyboardKeyPressed/Released`, pointer/touch/tablet event helpers emitting virtual device signals.
  - Convenience high-level fixture: `XdgToplevelWindow` (create/show/unmap/present/configure handling).
- **Dependencies**:
  - KWin internals (`workspace`, `waylandServer`, `input_event`, `InputDevice*`, `Window`, etc.).
  - KWayland client stack (`ConnectionThread`, `Registry`, `Compositor`, `Seat`, `Surface`, etc.).
  - Qt test infra (`QSignalSpy`, `QFutureWatcher`, `QtConcurrent`, `QThread`).
  - Optional platform/protocol deps (`libdrm`, X11/xcb, screenlocker, many generated wayland protocol headers).
- **Integration role**: This file is the shared backbone for most integration tests in this directory. Other tests depend on its setup/teardown contract, event synchronization (`flushWaylandConnection`, `waylandSync`), and helper wrappers to exercise compositor behavior.
- **Risks**:
  - Heavy global mutable state (`s_waylandConnection`) can hide ordering/leak bugs across tests.
  - Many waits use default `QSignalSpy::wait()` timeouts; potential flakes under CI load.
  - Manual destruction ordering is critical (queue must die late, thread teardown, protocol object destruction); regressions here can cause intermittent crashes.
  - Some helper methods assume globals are bound; null checks exist but misuse can still produce brittle tests.
- **Study notes**:
  - Read `Connection::setup()` first to understand all interface binding paths.
  - Then read `create*` + `render*` helper families to see canonical client choreography.
  - `XdgToplevelWindow::handleConfigure()` is a good reference for proper configure/ack/render loops.

---

## `sources/desktop/kwin/autotests/integration/test_subsurface.cpp`

- **Purpose**: Verifies synchronized subsurface damage accumulation semantics across multiple pre-parent commits.
- **Important symbols/configuration**:
  - Test case `SubsurfaceTest::doubleCommitDamage()`.
  - Uses `Test::XdgToplevelWindow`, `Test::createSubSurface`, `SurfaceInterface::damaged`.
- **Dependencies**:
  - Core region type (`Region`), Wayland surface/subcompositor server internals, shared test helpers.
- **Integration role**: Guards compositor-side pending-state handling for subsurface commit batching.
- **Risks**:
  - Timing-sensitive (`presentWait()` and signal ordering).
  - Assumes specific internal tree access (`window->surface()->above().front()`), which can change if surface stacking logic evolves.
- **Study notes**:
  - Focus on first vs second commit behavior: “no overwrite” and “union of damages”.

---

## `sources/desktop/kwin/autotests/integration/test_virtualkeyboard_dbus.cpp`

- **Purpose**: Tests DBus API behavior for virtual keyboard mode control and property/signal propagation.
- **Important symbols/configuration**:
  - `VirtualKeyboardDBus`, generated DBus proxy `OrgKdeKwinVirtualKeyboardInterface`.
  - Service name: `org.kde.kwin.testvirtualkeyboard`; object path `/VirtualKeyboard`.
  - Modes tested: `0/1/2` (`Never`, `Non-mouse`, `Always` semantic levels).
- **Dependencies**:
  - KWin input method subsystem, DBus Qt bindings, test Wayland setup with seat/input method/text input managers.
- **Integration role**: Validates external control plane consistency between in-process object state and DBus-visible state.
- **Risks**:
  - Potential race in asynchronous DBus signal observations; uses waits but still CI-sensitive.
  - `cleanup()` destroys wayland connection even though setup in `initTestCase()` is one-time; test lifecycle coupling should stay consistent.
- **Study notes**:
  - Compare `dbus.setMode()` direct path vs `iface.setMode()` remote call path.

---

## `sources/desktop/kwin/autotests/integration/tiles_test.cpp`

- **Purpose**: Comprehensive tests for tiling model behavior: layout construction, window assignment, interactive resize coupling, desktop/output migration, quick-tile shortcuts, maximize interactions.
- **Important symbols/configuration**:
  - `TileManager`, `CustomTile`, `Tile`, `QuickTileFlag`, `VirtualDesktopManager`.
  - Layout builders: `createSimpleLayout()`, `createComplexLayout()`.
  - Key scenarios: `testWindowInteraction`, `testAssignedTileDeletion`, `resizeTileFromWindow`, `shortcuts`, `testPerDesktopTiles`, `sendToOutput*`, `tileAndMaximize`, `evacuateFromRemovedDesktop`.
- **Dependencies**:
  - Workspace/window/input subsystems, optional X11 branch for parity (`sendToOutputX11`), shared wayland test helpers.
- **Integration role**: High-value regression coverage for tile graph invariants and window geometry synchronization.
- **Risks**:
  - Very geometry-constant-heavy; style/frame margin changes can invalidate many assertions.
  - Complex async configure/ack/render loops can flake if timing shifts.
  - Tests implicitly encode behavior for desktop/output bookkeeping that may evolve.
- **Study notes**:
  - Read `createComplexLayout()` first; most assertions assume that exact topology.
  - `ackConfigure` lambdas show canonical synchronization pattern reused throughout.

---

## `sources/desktop/kwin/autotests/integration/topleveldrag_test.cpp`

- **Purpose**: Validates `xdg_toplevel_drag_v1` behavior during data-device drag operations, including mapped/unmapped attachment timing.
- **Important symbols/configuration**:
  - Uses `XdgToplevelDragManagerV1` helper binding (`AdditionalWaylandInterface::XdgToplevelDragV1`).
  - Tests: `testDragging`, `testAttachUnmappedToplevel`, `testMapAttachedAfterDragEnd`.
  - Checks compositor seat state: `SeatInterface::dragStarted`, `seat()->xdgTopleveldrag()`.
- **Dependencies**:
  - Data device manager/source/drag flow, Wayland seat, workspace move/resize state, linux input codes (`BTN_LEFT`).
- **Integration role**: Ensures drag-and-move integration between protocol objects and KWin interactive move engine.
- **Risks**:
  - Serial/event ordering is strict; brittle if input dispatch timing changes.
  - Placement expectation in post-drag mapping test depends on active placement policy.
- **Study notes**:
  - Distinguish “attached to unmapped toplevel before drag end” vs “mapped after drag end” outcomes.

---

## `sources/desktop/kwin/autotests/integration/touch_input_test.cpp`

- **Purpose**: Tests touch input pipeline: focus routing, cursor hiding, multi-touch sequence semantics, cancel behavior, activation behavior, decoration-focus edge case, and gesture detection.
- **Important symbols/configuration**:
  - Helper struct `WindowHandle showWindow(bool decorated)`.
  - Major tests: `testTouchHidesCursor`, `testMultipleTouchPoints`, `testCancel`, `testTouchMouseAction`, `testTouchPointCount`, `testUpdateFocusOnDecorationDestroy`, `testGestureDetection`.
  - Gesture path uses `forceRegisterTouchscreenSwipeShortcut`.
- **Dependencies**:
  - Touch/pointer input subsystems, decorations (`XdgToplevelDecorationV1`), workspace options (`BorderlessMaximizedWindows`), optional global shortcuts build flag.
- **Integration role**: Protects touch-specific behavior that crosses input, decoration, and window-state transitions.
- **Risks**:
  - Stateful option mutation (`BorderlessMaximizedWindows`) can leak if not reset by broader harness.
  - Gesture timing thresholds are time-delta sensitive and can become flaky.
- **Study notes**:
  - `testUpdateFocusOnDecorationDestroy` captures a subtle regression class: focus source disappears during maximize/decor change.

---

## `sources/desktop/kwin/autotests/integration/transient_placement.cpp`

- **Purpose**: Parameterized verification of xdg-popup placement algorithm (anchor/gravity/constraint adjustments), including interactions with panel struts and layer-shell parentage.
- **Important symbols/configuration**:
  - `PopupLayout` data struct and large `testXdgPopup_data()` matrix.
  - Constraint modes tested: slide, flip, resize combinations.
  - Additional scenarios: `testXdgPopupWithPanel`, `testXdgPopupWithLayerShellParent`.
- **Dependencies**:
  - XDG shell positioner/popup protocol wrappers, layer-shell protocol, workspace client-area logic.
- **Integration role**: Regression shield for transient geometry policy across normal, strut-limited, fullscreen, and layer-shell anchored contexts.
- **Risks**:
  - Hardcoded expected geometries tightly coupled to placement algorithm details.
  - Any policy/margin/area semantics changes require broad fixture updates.
- **Study notes**:
  - Data-table rows encode behavior spec; treat this file as executable placement documentation.

---

## `sources/desktop/kwin/autotests/integration/virtual_desktop_test.cpp`

- **Purpose**: Validates virtual desktop manager behavior: current desktop changes, directional navigation, wrapping, shortcuts, desktop removal, window desktop membership, and per-output desktop mode.
- **Important symbols/configuration**:
  - `VirtualDesktopManager` APIs (`setCount`, `setCurrent`, `inDirection`, `setPerOutputVirtualDesktops`, etc.).
  - Data-driven direction tests (`next/previous/left/right/above/below`).
  - Optional X11 EWMH sync test (`_NET_CURRENT_DESKTOP`).
- **Dependencies**:
  - Workspace/output context, window desktop assignment logic, optional X11/xcb utilities.
- **Integration role**: Core behavior contract for desktop navigation and multi-output semantics.
- **Risks**:
  - Direction results rely on row/grid assumptions (`setRows(2)`).
  - Shortcut action-name strings are user-visible identifiers; rename breaks tests.
- **Study notes**:
  - `testTogglePerOutputDesktops()` is key for understanding mode-transition semantics and emitted `currentChanged` signals.

---

## `sources/desktop/kwin/autotests/integration/vulkan_test.cpp`

- **Purpose**: GPU-path tests for Vulkan texture allocation, upload/download integrity, and partial region updates.
- **Important symbols/configuration**:
  - Device discovery via `GpuManager::renderDevices()` and `RenderDevice::vulkanDevice()`.
  - `VulkanTexture::allocate/upload/update/download`.
  - Test cases: allocation metadata, red/blue pattern round-trip, dirty-region update, multi-rect corner update.
- **Dependencies**:
  - Vulkan backend (`VulkanDevice`, `VulkanTexture`), GPU manager core, QImage pixel checks.
- **Integration role**: Sanity checks for image transfer correctness in Vulkan texture path.
- **Risks**:
  - Environment-dependent availability; skips when no Vulkan device.
  - Format/channel interpretation assumptions (`RGBA8888_Premultiplied`) can expose platform/driver differences.
- **Study notes**:
  - Region update tests validate that only dirty rectangles are replaced, not full texture.

---

## `sources/desktop/kwin/autotests/integration/window_rules_test.cpp`

- **Purpose**: Tests window rules application on X11 windows, including initial rule application and dynamic re-evaluation when WM_CLASS changes.
- **Important symbols/configuration**:
  - Rulebook setup via `workspace()->rulebook()->setConfig(...)` and `slotReconfigure()`.
  - `testApplyInitialMaximizeVert` uses fixture config `data/rules/maximize-vert-apply-initial`.
  - `testWindowClassChange` builds an in-memory rule (`keep above` for `org.kde.foo`) and mutates WM_CLASS at runtime.
- **Dependencies**:
  - X11 path (`xcb`, `NETWinInfo`, atoms), KWin rules engine, workspace.
- **Integration role**: Ensures X11 metadata-driven rule matching remains correct at map-time and after class changes.
- **Risks**:
  - X11-only behavior is sensitive to event delivery/order.
  - Test depends on exact rule config semantics (`aboverule=2`, class match mode).
- **Study notes**:
  - Good reference for constructing synthetic X11 windows in tests with ICCCM hints and WM properties.

---

## `sources/desktop/kwin/autotests/integration/window_selection_test.cpp`

- **Purpose**: Verifies interactive window/point selection UX flows across pointer, keyboard, and touch, including cancellation behavior and focus handoff.
- **Important symbols/configuration**:
  - Entry points: `kwinApp()->startInteractiveWindowSelection(...)` and `startInteractivePositionSelection(...)`.
  - Checks `input()->isSelectingWindow()` lifecycle and focus clear/restore behavior.
  - Keyboard paths include movement keys, confirm keys (`ENTER`, `KPENTER`, `SPACE`), cancel (`ESC`).
- **Dependencies**:
  - Input subsystems (pointer/keyboard/touch), cursor state, KWayland seat client objects for observing enter/leave signals.
- **Integration role**: Guards user-facing selection mode state machine and device-specific interaction rules.
- **Risks**:
  - Race potential between synthetic events and focus signal delivery.
  - Point-selection touch test depends on “last released touch decides final point” semantics.
- **Study notes**:
  - Tests explicitly validate that selection mode temporarily strips focus and restores it after completion/cancel.

---

## `sources/desktop/kwin/autotests/integration/workspace_test.cpp`

- **Purpose**: Tests workspace behavior around output topology changes and active-output tracking rules (pointer/touch/tablet/active window, output add/remove edge cases).
- **Important symbols/configuration**:
  - Output reconfiguration via `OutputConfiguration` + `workspace()->applyOutputConfiguration(...)`.
  - Scenarios: window evacuation on output disable, active output follow rules, disabling active output, signal-reentrancy cases with `outputAdded`/`outputRemoved` handlers invoking `activateNextWindow`.
  - Parameterized test for `options->setSeparateScreenFocus(...)`.
- **Dependencies**:
  - Output backend/configuration core, workspace activation logic, input event helpers, window mapping state.
- **Integration role**: Regression coverage for multi-monitor lifecycle and active focus/output consistency under dynamic output changes.
- **Risks**:
  - Reentrancy-sensitive tests (signal callbacks mutating workspace state) can surface non-deterministic failures if internals change.
  - Assumes deterministic evacuation target and active-window outcomes under given policies.
- **Study notes**:
  - `activeOutputAfterActivateNextWindowOnOutputRemoved()` captures a high-value complex edge case combining topology mutation and focus policy.

