# Research: sources/desktop/kwin/tests/lockscreenoverlaytest.desktop

Source group: `group-011462-385391cc88dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/tests/CMakeLists.txt`
- **Purpose:** Builds a large set of manual/interactive KWin test clients and tiny test servers.
- **Key config/symbols:** `kwin_add_demo()` wraps `ExternalProject_Add` for `fractional-scaling` and `pip`; `KWIN_BUILD_X11` gates X11-only tools; `DIR` compile definition is injected for QML file loading.
- **Dependencies/integration:** Links against Qt6, Plasma KWayland client libs, KWin internals (`kwin`, `Qt::CorePrivate`), XCB, and generated Wayland protocol code for `xdgsessiontest` and `lockscreenoverlaytest`.
- **Risks:** Target gating mixes `find_package(Qt6Widgets ...)` with `if (TARGET Qt::Widgets)` alias expectations; many binaries are environment-sensitive (Wayland/X11/compositor feature presence).
- **Study notes:** This file is the executable inventory and feature matrix for the whole `tests/` folder.

## `sources/desktop/kwin/tests/copyclient.cpp`
- **Purpose:** Minimal Wayland client that publishes clipboard selection (`text/plain`) and serves `"foo"` when requested.
- **Key symbols/config:** `CopyClient`, `setupRegistry()`, `DataSource::sendDataRequested -> copy()`, pointer `entered` serial used with `DataDevice::setSelection`.
- **Dependencies/integration:** KWayland client stack (`ConnectionThread`, `Registry`, `Compositor`, `Shell`, `DataDeviceManager`, `Seat`, `ShmPool`), Qt core/image/thread.
- **Risks:** Selection ownership depends on pointer-enter serial; no robust error handling beyond `Q_ASSERT`; uses legacy shell protocol (`ShellSurface`).
- **Study notes:** Good reference for clipboard source flow and serial-dependent selection setting.

## `sources/desktop/kwin/tests/cursorhotspottest.cpp`
- **Purpose:** Visual/manual test for cursor hotspot interpretation at center and corners.
- **Key symbols/config:** `MouseCursorWidget`; five custom `QCursor` generators; space key cycles cursor type.
- **Dependencies/integration:** Pure Qt Widgets (`QApplication`, `QWidget`, `QPainter`, `QCursor`), no KWayland.
- **Risks:** Manual test only; typoed helper names (`Buttom`); uses hardcoded 64x64/31/63 hotspots.
- **Study notes:** Useful for verifying compositor/QPA cursor hotspot correctness.

## `sources/desktop/kwin/tests/dpmstest.cpp`
- **Purpose:** GUI probe for DPMS capability and mode switching per output.
- **Key symbols/config:** `setupOutput()`, `DpmsManager::getDpms()`, mode buttons (`Standby/Suspend/Off`), `modeToString()`.
- **Dependencies/integration:** KWayland client (`Registry`, `Output`, `Dpms`), Qt Widgets UI; forces Wayland via `QT_QPA_PLATFORM=wayland`.
- **Risks:** Interface availability is runtime-dependent; no recovery for transient output/interface changes; assumes DPMS enum coverage with `Q_UNREACHABLE()`.
- **Study notes:** Good end-to-end sample of output enumeration + per-output capability UI.

## `sources/desktop/kwin/tests/fakeoutput.cpp`
- **Purpose:** Test double for `KWin::BackendOutput` used by in-process Wayland server tests.
- **Key symbols/config:** `FakeBackendOutput::setMode()/setTransform()/moveTo()/setScale()`, `setInformation()` wrappers, default mode `1024x720@60000`.
- **Dependencies/integration:** KWin core output abstractions (`OutputMode`, `OutputModeline`, `State`, `Information`).
- **Risks:** `present()/testPresentation()` always return `false`; `renderLoop()` returns `nullptr`, so unsuitable for realistic presentation timing tests.
- **Study notes:** Designed for protocol/server plumbing tests, not rendering correctness.

## `sources/desktop/kwin/tests/fakeoutput.h`
- **Purpose:** Declares configurable fake backend output API for tests.
- **Key symbols/config:** Overrides of `testPresentation`, `present`, `renderLoop`; mutators for identity/capabilities/geometry (`setDpmsSupported`, `setPhysicalSize`, etc.).
- **Dependencies/integration:** Inherits `KWin::BackendOutput`; used by `waylandservertest` and `renderingservertest`.
- **Risks:** Interface looks “real” but runtime behavior is intentionally stubbed.
- **Study notes:** Entry point to understand what output properties tests can manipulate.

## `sources/desktop/kwin/tests/inputmethodstest.qml`
- **Purpose:** Quick QML surface to test `inputMethodHints` handling.
- **Key symbols/config:** `GridLayout` with `TextField`s for digits, numbers, uppercase, lowercase, dialable, email, URL, date, time.
- **Dependencies/integration:** Qt Quick Controls + Layouts only.
- **Risks:** No logic/validation; strictly manual behavior observation.
- **Study notes:** Useful for virtual keyboard/input-method policy checks.

## `sources/desktop/kwin/tests/kwinvirtualkeyboardtest.qml`
- **Purpose:** Control panel for KWin virtual keyboard state and activation.
- **Key symbols/config:** `Keyboards.KWinVirtualKeyboard` properties (`enabled`, `visible`, `active`, etc.); `forceActivate()`; LayerShell top anchor/layer.
- **Dependencies/integration:** Qt Quick + `org.kde.plasma.workspace.keyboardlayout` and `org.kde.layershell`.
- **Risks:** Requires those KDE QML plugins and compositor support; behavior is environment-specific.
- **Study notes:** Directly exercises exposed KWin virtual keyboard control API surface.

## `sources/desktop/kwin/tests/lockscreenoverlaytest.cpp`
- **Purpose:** Tests `kde_lockscreen_overlay_v1` window permission flow during lock screen.
- **Key symbols/config:** `WaylandAboveLockscreen` extension wrapper; `WidgetAllower` event filter calling `allow(surface)`; activation token flow via `KWaylandExtras` + `KWindowSystem`.
- **Dependencies/integration:** Qt Widgets, Qt Wayland client extension template, Wayland native interface, KDE window activation helpers.
- **Risks:** Racy timing around lock/session state and surface-role creation; hardcoded `loginctl lock-session` and 3s timer; manual scenario.
- **Study notes:** Demonstrates protocol hookup plus activation-token-based raise under lock constraints.

## `sources/desktop/kwin/tests/lockscreenoverlaytest.desktop`
- **Purpose:** Desktop entry metadata for lockscreen overlay test app.
- **Key symbols/config:** `X-KDE-Wayland-Interfaces=kde_lockscreen_overlay_v1`, placeholder `Exec=.../lockscreenoverlaytest`, `NoDisplay=true`.
- **Dependencies/integration:** Must be installed under applications dir so activation identity/protocol advertising works.
- **Risks:** Placeholder `Exec` must be edited; typo in `Name` (“Overay”).
- **Study notes:** Required companion for realistic launcher/activation behavior.

## `sources/desktop/kwin/tests/normalhintsbasesizetest.cpp`
- **Purpose:** Validates ICCCM base-size/increment window sizing behavior on X11.
- **Key symbols/config:** Sets `xcb_size_hints_t` (`min/base/inc`) and verifies configure sizes satisfy `base + n*inc`.
- **Dependencies/integration:** XCB + `xcb_icccm`; no Qt.
- **Risks:** Purely X11; failure output has minor typo (height mismatch prints `i`); manual exit via button release.
- **Study notes:** Focused regression test for WM normal-hints math.

## `sources/desktop/kwin/tests/paneltest.cpp`
- **Purpose:** Wayland client emulating a panel surface, tooltip behavior, and desktop-show/hide control.
- **Key symbols/config:** `PlasmaShellSurface::Role::Panel`, pointer-triggered tooltip sub-surface, `PlasmaWindowManagement::showDesktop()/hideDesktop()`.
- **Dependencies/integration:** KWayland client (Plasma shell/window management + classic shell/compositor/seat/shm), Linux input button codes.
- **Risks:** Heavy reliance on legacy shell and Plasma protocols; many runtime assumptions guarded by `Q_ASSERT`; mostly manual observation.
- **Study notes:** Valuable for Plasma panel semantics and window-management signal inspection.

## `sources/desktop/kwin/tests/pasteclient.cpp`
- **Purpose:** Minimal clipboard consumer that reads offered `text/plain` selection then quits.
- **Key symbols/config:** `DataDevice::selectionOffered`; picks MIME inheriting `text/plain`; `dataOffer->receive()` through pipe; background read via `QThreadPool`.
- **Dependencies/integration:** KWayland client clipboard stack + Qt core/threading/image.
- **Risks:** One-shot behavior, no retries; pipe/read lifecycle sensitive; uses fullscreen shell surface to get focus/selection context.
- **Study notes:** Counterpart to `copyclient.cpp` for selection receive path.

## `sources/desktop/kwin/tests/plasmasurfacetest.cpp`
- **Purpose:** Creates a Plasma shell surface with selectable role and skip flags for compositor behavior testing.
- **Key symbols/config:** CLI options map to `PlasmaShellSurface::Role`; `setSkipTaskbar`, `setSkipSwitcher`; translucent rendering.
- **Dependencies/integration:** KWayland client compositor/shell/shm + plasma shell; Qt command-line parser.
- **Risks:** Uses deprecated-style shell protocol + protocol availability assumptions; parser processed twice (works but unusual).
- **Study notes:** Handy role matrix test for Plasma surface policy rules.

## `sources/desktop/kwin/tests/pointerconstraintstest.cpp`
- **Purpose:** Dual-backend (Wayland/X) pointer lock/confine behavior tester with QML UI bridge.
- **Key symbols/config:** `WaylandBackend` (`lockPointer`, `confinePointer`, persistent/oneshot lifetime), `XBackend` (warp/grab/ungrab fallback semantics), `errorsAllowed` guard.
- **Dependencies/integration:** KWayland pointer constraints protocol, Qt Quick, XCB for X backend.
- **Risks:** Intentionally allows crash-prone sequences when `errorsAllowed=true`; X backend semantics only approximate Wayland lock/confine.
- **Study notes:** Central logic for protocol-state transitions and failure-mode exploration.

## `sources/desktop/kwin/tests/pointerconstraintstest.h`
- **Purpose:** Declares backend abstraction exposed to QML and concrete Wayland/X implementations.
- **Key symbols/config:** `Backend` Q_PROPERTY surface (`mode`, `lockHint`, `errorsAllowed`), Q_INVOKABLE request API, signals (`lockChanged`, `confineChanged`, `forceSurfaceCommit`).
- **Dependencies/integration:** Qt QObject/QQuickView + KWayland forward declarations + XCB handle in `XBackend`.
- **Risks:** Base virtual methods default to no-op; misconfiguration can silently do nothing.
- **Study notes:** Defines the contract consumed by `pointerconstraintstest.qml`.

## `sources/desktop/kwin/tests/pointerconstraintstest.qml`
- **Purpose:** Interactive UI for lock/confine/hide experiments and activation-area configuration.
- **Key symbols/config:** Keyboard shortcuts (`L/C/K/X/H/G`), persistence checkboxes, full-window vs rectangle activation, `errorsAllowed` toggle.
- **Dependencies/integration:** Uses context property `org_kde_kwin_tests_pointerconstraints_backend` from C++ main.
- **Risks:** One checkbox (`confBeforeHideChck`) is not wired into C++ call; some options disabled/not implemented.
- **Study notes:** Best manual harness for reproducing backend state transitions and edge sequences.

## `sources/desktop/kwin/tests/pointergesturestest.cpp`
- **Purpose:** Exposes pinch gesture scale/progress to QML via custom `PinchGesture` item.
- **Key symbols/config:** `PointerGesturesUnstableV1`, `PointerPinchGesture::updated/ended/cancelled`, properties `scale` and `progressScale`.
- **Dependencies/integration:** KWayland client pointer gestures + Qt Quick; loads `pointergesturestest.qml` via `DIR`.
- **Risks:** Seat signal uses `hasKeyboardChanged` lambda name `hasPointer` (likely typo but functionally tied to signal argument); protocol is unstable/optional.
- **Study notes:** Clean example of streaming gesture deltas into QML-rendered transform.

## `sources/desktop/kwin/tests/pointergesturestest.qml`
- **Purpose:** Minimal visualizer of pinch scaling.
- **Key symbols/config:** `Image.scale = gesture.scale * gesture.progressScale`; embedded `PinchGesture`.
- **Dependencies/integration:** Imports `org.kde.kwin.tests` type registered by C++.
- **Risks:** Depends on local image asset path and gesture protocol availability.
- **Study notes:** Quick sanity surface for gesture plumbing.

## `sources/desktop/kwin/tests/renderingservertest.cpp`
- **Purpose:** In-process Wayland compositor test server with widget-based renderer and optional rootless Xwayland startup.
- **Key symbols/config:** `CompositorWindow` dispatches input into `SeatInterface`; draws client buffers via `GraphicsBufferView`; emits `frameRendered`; optional `--xwayland` forks Xwayland and parses display fd.
- **Dependencies/integration:** KWin server-side Wayland interfaces (`Display`, `CompositorInterface`, `XdgShellInterface`, `SeatInterface`, etc.), `FakeBackendOutput`, Qt Widgets.
- **Risks:** Manual/simple compositor model (no robust stacking/focus policy); direct fork/exec and pipe handling; not production render loop.
- **Study notes:** Good reference for minimal server-side integration of input, output, and xdg toplevels.

## `sources/desktop/kwin/tests/shadowtest.cpp`
- **Purpose:** Creates a client surface with custom shadow tiles and offsets.
- **Key symbols/config:** `ShadowManager`, `Shadow` with 8 attached buffers (colored 10x10 blocks), `setOffsets(QMarginsF(5,5,5,5))`.
- **Dependencies/integration:** KWayland client compositor/shell/shm/shadow protocols.
- **Risks:** Requires compositor support for shadow protocol; visual verification only.
- **Study notes:** Practical sample of per-edge/corner shadow buffer attachment.

## `sources/desktop/kwin/tests/subsurfacetest.cpp`
- **Purpose:** Demonstrates parent + nested subsurface composition and delayed update propagation.
- **Key symbols/config:** `SubCompositor::createSubSurface`; red child, green grandchild, timed repaint to yellow plus parent commit after 5s.
- **Dependencies/integration:** KWayland client including `subcompositor`; Qt timer/image.
- **Risks:** Protocol availability check is runtime (`SubCompositor` optional); behavior mainly visual/manual.
- **Study notes:** Useful for ordering/synchronization experiments in subsurface trees.

## `sources/desktop/kwin/tests/touchclienttest.cpp`
- **Purpose:** General Wayland client input test for keyboard, pointer, and touch events with periodic repaint.
- **Key symbols/config:** `WaylandClientTest`; timer cycles colors; keyboard `Q` quits; pointer left toggles timer/right quits; extensive touch debug logging.
- **Dependencies/integration:** KWayland client core input/compositor/shell/shm; Linux input key/button constants.
- **Risks:** Hardcoded protocol versions (e.g., shell v1, seat v2); manual-interaction-driven and debug-output oriented.
- **Study notes:** Broad input-event wiring reference in one file.

## `sources/desktop/kwin/tests/touchclienttest.h`
- **Purpose:** Declares `WaylandClientTest` state and helper methods.
- **Key symbols/config:** Members for connection thread, event queue, compositor objects, current size, render timer.
- **Dependencies/integration:** Forward declarations keep compile coupling lower; implementation in `.cpp`.
- **Risks:** No encapsulation for test lifecycle beyond ctor/dtor; tightly coupled to single-surface model.
- **Study notes:** Map class fields here before tracing signal wiring in `.cpp`.

## `sources/desktop/kwin/tests/unmapdestroytest.qml`
- **Purpose:** Reproduces and compares `hide()` (unmap) vs `close()` (destroy) window behavior.
- **Key symbols/config:** Two buttons (`unmap`, `destroy`); unmap auto-show timer (2s); CLI flags `--unmanaged` and `--frameless` alter `window.flags`.
- **Dependencies/integration:** Pure Qt Quick/Controls.
- **Risks:** Manual scenario; behavior depends on WM/compositor policy for bypass/frameless windows.
- **Study notes:** Simple reproducible harness for map/unmap lifecycle regressions.

## `sources/desktop/kwin/tests/waylandservertest.cpp`
- **Purpose:** Minimal Wayland server bootstrap mainly to get Xwayland connected early.
- **Key symbols/config:** Custom `QEventDispatcherGlib` before app loop; starts display/compositor/xdg shell/output; forks Xwayland and blocks with `select()` until display fd ready.
- **Dependencies/integration:** KWin server-side interfaces + `FakeBackendOutput` + POSIX process/pipe/select.
- **Risks:** Low-level startup ordering sensitive; minimal seat setup; no robust shutdown/supervision for child Xwayland.
- **Study notes:** Focus on startup sequencing rather than rendering/input behavior.

## `sources/desktop/kwin/tests/x11shadowreader.cpp`
- **Purpose:** Reads `_KDE_NET_WM_SHADOW` from an X11 window and displays fetched shadow pixmaps.
- **Key symbols/config:** `readShadow(windowId)` expects 12 cardinal values; `getPixmaps()` reads 8 shadow pixmaps via XCB image requests.
- **Dependencies/integration:** KWin XCB utils, Qt Widgets/X11 extras, explicit `QT_QPA_PLATFORM=xcb`.
- **Risks:** Assumes property format/count; fragile against invalid pixmap IDs or non-ARGB data.
- **Study notes:** Handy diagnostics tool for X11-side shadow property correctness.

## `sources/desktop/kwin/tests/xdgactivationtest-qt6.cpp`
- **Purpose:** Minimal Qt6 widget test for window activation request flow.
- **Key symbols/config:** Button in Window 1 calls `QWindow::requestActivate` on Window 2 handle.
- **Dependencies/integration:** Qt Widgets only.
- **Risks:** Activation policies vary by compositor/security model; no explicit token handling.
- **Study notes:** Baseline activation behavior comparator versus richer activation-token tests.

## `sources/desktop/kwin/tests/xdgforeigntest.cpp`
- **Purpose:** Tests xdg-foreign export/import parent-child linking between two xdg surfaces.
- **Key symbols/config:** `XdgExporter` exports parent; `XdgImporter` imports handle and `setParentOf(m_childSurface)` on done callback.
- **Dependencies/integration:** KWayland client compositor/shm/xdg shell v5 + xdg-foreign unstable v2.
- **Risks:** Uses unstable/legacy protocols; many hard `Q_ASSERT`s on interface presence.
- **Study notes:** Clear sample of handle-based cross-surface parenting flow.

## `sources/desktop/kwin/tests/xdgsessiontest.cpp`
- **Purpose:** Demo for xdg session management restore APIs (`xdg-session-management-v1` + `xdg-shell`).
- **Key symbols/config:** Generated QtWayland protocol wrappers (`XdgSessionManagerV1`, `XdgSessionV1`, `XdgToplevelSessionV1`); CLI `--session-id`, `--toplevel-id`; hooks Wayland surface-role creation to call `restore_toplevel`.
- **Dependencies/integration:** Qt Widgets + Qt Wayland client extension templates + generated protocol sources from CMake.
- **Risks:** Requires compositor implementing staging session protocol; assumes toplevel id non-empty; mostly logs callbacks.
- **Study notes:** Main reference in tree for staging session-restore client wiring.

## `sources/desktop/kwin/tests/xdgtest.cpp`
- **Purpose:** Exercises xdg-shell toplevel + popup positioning/constraints and pointer-triggered popup create/destroy.
- **Key symbols/config:** Uses `XdgShellUnstableV6`; `XdgPositioner` anchor/gravity/constraints; configure-ack before rendering.
- **Dependencies/integration:** KWayland client compositor/shm/seat/pointer/xdg shell.
- **Risks:** Unstable v6 API (legacy); popup lifecycle toggled on button release only; relies on protocol/event ordering.
- **Study notes:** Useful for popup placement behavior and configure/ack flow validation.

