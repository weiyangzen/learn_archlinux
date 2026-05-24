# Research: sources/desktop/kwin/autotests/integration/pointer_constraints_test.cpp

Source group: `group-010893-10900a151deb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/integration/plasmawindow_test.cpp`
- **Purpose:** Verifies which compositor windows are exposed through `PlasmaWindowManagement` and that lifecycle signaling is correct (create, unmap, destroy).
- **Important symbols/config:** `PlasmaWindowTest`, `m_windowManagement`, `testCreateDestroyX11PlasmaWindow()`, `testInternalWindowNoPlasmaWindow()`, `testPopupWindowNoPlasmaWindow()`, `testLockScreenNoPlasmaWindow()`, `testDestroyedButNotUnmapped()`. Uses `KWIN_BUILD_X11` and `KWIN_BUILD_SCREENLOCKER` gates.
- **Dependencies:** KWin test harness (`kwin_wayland_test.h`), workspace/seat/input APIs, KWayland client window-management protocol, optional X11/XCB and KScreenLocker.
- **Integration role:** Guards the contract between internal window model and Plasma task/window management clients (only appropriate top-level app windows should be exported).
- **Risks:** Asynchronous signal timing (`QSignalSpy.wait`) can be flaky; lockscreen test depends on internal object discovery (`LogindIntegration`) and runtime feature flags.
- **Study notes:** Good reference for “window should not be exported” rules and for destroy-without-unmap edge handling.

## `sources/desktop/kwin/autotests/integration/platformcursor.cpp`
- **Purpose:** Ensures QPA `QCursor` position APIs stay in sync with KWin’s internal cursor state.
- **Important symbols/config:** `PlatformCursorTest::testPos()`, explicit wait for `QGuiApplication::screenAdded` due delayed QScreen creation.
- **Dependencies:** `cursor.h`, `wayland_server.h`, Qt cursor/screen APIs.
- **Integration role:** Validates compositor-side platform cursor bridge expected by Qt apps/toolkits.
- **Risks:** Startup-order sensitivity (screen availability timing).
- **Study notes:** Minimal but useful sanity test for `QCursor::setPos()` forwarding correctness.

## `sources/desktop/kwin/autotests/integration/pointer_constraints_test.cpp`
- **Purpose:** Exercises Wayland pointer constraints (`confine`/`lock`) behavior, lifecycle, focus interactions, and unlock paths.
- **Important symbols/config:** `TestPointerConstraints`, `PointerFunc` data-driven boundary tests, one-shot vs persistent lifetimes, constraint region updates, deactivation/unmap/window-close paths.
- **Dependencies:** Pointer/keyboard input redirection, Wayland seat/surface internals, KWayland pointer constraints protocol, config via `KConfigGroup`.
- **Integration role:** Protects protocol correctness and compositor policy around constrained pointer + window operations.
- **Risks:** Heavy timing/state sequencing; relies on precise focus and activation transitions; includes TODO gaps for relative-motion coverage.
- **Study notes:** Strong map of constraint state machine, especially reconfinement and destruction signaling.

## `sources/desktop/kwin/autotests/integration/pointer_input.cpp`
- **Purpose:** Large integration suite for pointer behavior: focus, motion, button/axis policy, modifier actions, cursor image/shape, popups, edge barriers, screen confinement, tablet sync.
- **Important symbols/config:** `PointerInputTest` with extensive `_data` tables; helper `render()`; cursor helpers `loadReferenceThemeCursor()` and `currentCursorShape()`. Key config groups: `MouseBindings`, `Windows`, `EdgeBarrier`, `Tablet`.
- **Dependencies:** Core input stack (`pointer_input.h`, `keyboard_input.h`, `cursor.h`), workspace/options/virtual desktops, KWayland client protocols (pointer, decorations, cursor-shape-v1, tablet), optional X11 paths.
- **Integration role:** Central regression net for end-user pointer semantics and protocol delivery guarantees across Wayland/X11 hybrids.
- **Risks:** Very broad async coverage can be flaky; environment-sensitive cursor theme assumptions; many mutable config writes across tests can leak if setup/cleanup regresses.
- **Study notes:** Best single file to understand KWin pointer policy precedence (shortcuts, window actions, popup grabs, decoration interactions).

## `sources/desktop/kwin/autotests/integration/quick_tiling_test.cpp`
- **Purpose:** Comprehensive coverage of quick-tiling and tile management across input methods, outputs, virtual desktops, fullscreen/maximize interactions, scripting, and X11/Wayland parity.
- **Important symbols/config:** `QuickTilingTest` with many scenario tests; uses `QuickTileMode`/`MaximizeMode` metatypes; helper X11 `createWindow()`; heavy use of requested-vs-actual state (`requestedQuickTileMode`, `requestedTile`, configure/ack cycles).
- **Dependencies:** Workspace/tile manager/virtual desktop manager, decoration bridge/settings, scripting via DBus/kglobalaccel and script loader, optional X11/XCB.
- **Integration role:** Primary behavioral spec for window placement/tile state transitions and cross-desktop/output tile persistence.
- **Risks:** Complex combinatorial tests with many state transitions; known expected-fail path (`QEXPECT_FAIL("maximize", ...)`); high flake potential from asynchronous configure handling.
- **Study notes:** Key file for understanding KWin’s tiling model architecture (quick tiles vs custom tiles vs restore/fullscreen/maximize priority).

## `sources/desktop/kwin/autotests/integration/scene_opengl_es_test.cpp`
- **Purpose:** Instantiates generic OpenGL scene test suite for GLES backend.
- **Important symbols/config:** `SceneOpenGLESTest : GenericSceneOpenGLTest(QByteArrayLiteral("O2ES"))`.
- **Dependencies:** `generic_scene_opengl_test.h`.
- **Integration role:** Backend selector shim so shared rendering tests run against GLES path.
- **Risks:** Thin wrapper; failures usually originate in shared generic test or backend init, not this file.
- **Study notes:** Pattern template for backend-specific test instantiation.

## `sources/desktop/kwin/autotests/integration/scene_opengl_test.cpp`
- **Purpose:** Instantiates generic OpenGL scene test suite for desktop OpenGL backend.
- **Important symbols/config:** `SceneOpenGLTest : GenericSceneOpenGLTest(QByteArrayLiteral("O2"))`.
- **Dependencies:** `generic_scene_opengl_test.h`.
- **Integration role:** Complements GLES variant to ensure shared scene behavior on GL backend.
- **Risks:** Same as GLES wrapper; mostly dispatch/config surface.
- **Study notes:** Confirms backend token convention (`"O2"` vs `"O2ES"`).

## `sources/desktop/kwin/autotests/integration/screen_changes_test.cpp`
- **Purpose:** Verifies output add/remove propagation from compositor to Wayland clients, including wl_output and xdg-output metadata consistency.
- **Important symbols/config:** `ScreenChangesTest::testScreenAddRemove()`, registry spies for `outputAnnounced`/`outputRemoved`, creation of client `Output` and `XdgOutput` objects and server-side geometry/mode checks.
- **Dependencies:** Output backend/workspace, Wayland server, KWayland registry/output/xdgoutput client APIs.
- **Integration role:** Ensures dynamic monitor topology changes are correctly re-announced and old globals removed.
- **Risks:** Event ordering assumptions (new outputs announced then old removed) can vary by backend implementation; waits/qWait timing can mask races.
- **Study notes:** Useful reference for expected protocol-level behavior during output reconfiguration.

## `sources/desktop/kwin/autotests/integration/screencasting_test.cpp`
- **Purpose:** Validates screencast streams for window and output capture, including popup composition and dynamic popup add/remove updates.
- **Important symbols/config:** `ScreencastingTest : GenericSceneOpenGLTest("O2")`, `oneFrameAndClose()`, `QCOMPAREIMG` artifact dump macro, tests `testWindowCasting`, `testWindowWithPopup`, `testWindowWithPopupDynamic`, `testOutputCasting`.
- **Dependencies:** Compositor/scene OpenGL stack, Wayland screencasting protocol wrappers, `PipeWireSourceStream`, Wayland surfaces/popups.
- **Integration role:** End-to-end check from KWin screencast API to PipeWire frame delivery and pixel correctness.
- **Risks:** Runtime dependency on PipeWire/WirePlumber availability and versions; explicit CI skip for known PipeWire 1.2 callback issue; process lifecycle in constructor is environment-sensitive.
- **Study notes:** Strong example for image-level compositor output assertions and dynamic scene updates in screencast streams.

