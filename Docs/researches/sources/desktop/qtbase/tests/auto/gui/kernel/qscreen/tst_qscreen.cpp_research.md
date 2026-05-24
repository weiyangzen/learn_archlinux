# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qscreen/tst_qscreen.cpp

Source group: `group-016220-8ade052f3575`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qscreen/BLACKLIST`
- **Purpose:** Declares platform-specific expected exclusion for this test suite.
- **Key configuration:** `[grabWindow]` section marks `grabWindow` test as blacklisted on `windows` with comment `QTBUG-100412`.
- **Dependencies:** Consumed by Qt’s test runner/blacklist mechanism during CI or local test execution.
- **Integration role:** Prevents known-broken scenario from failing the full `tst_qscreen` suite on Windows.
- **Risks:** Reduces Windows coverage for screen-grab behavior; bug can remain hidden until blacklist is removed.
- **Study notes:** Track `QTBUG-100412` status to know whether blacklist is still justified.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qscreen/CMakeLists.txt`
- **Purpose:** Defines build wiring for auto test target `tst_qscreen`.
- **Important symbols/configuration:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` bootstraps standalone test project.
  - `find_package(Qt6BuildInternals ... STANDALONE_TEST)` for out-of-tree test builds.
  - `qt_internal_add_test(tst_qscreen ...)` registers test source and link libs.
- **Dependencies:** `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`; test source `tst_qscreen.cpp`.
- **Integration role:** Connects this test into QtBase’s automated GUI/kernel test pipeline.
- **Risks:** Reliance on private libs (`*Private`) increases breakage risk with internal API changes.
- **Study notes:** Useful example of Qt dual-mode test setup (in-tree vs standalone).

### `sources/desktop/qtbase/tests/auto/gui/kernel/qscreen/tst_qscreen.cpp`
- **Purpose:** Validates `QScreen` behavior for orientation math, orientation transforms, orientation change signaling, and `grabWindow` capture correctness.
- **Important symbols/configuration:**
  - Test slots: `angleBetween(_data)`, `transformBetween(_data)`, `orientationChange()`, `grabWindow(_data)`.
  - Data-driven testing via `QTest::addColumn`, `QTest::newRow`, `QFETCH`.
  - Orientation event injection: `QWindowSystemInterface::handleScreenOrientationChange` + `flushWindowSystemEvents`.
  - Platform capability gate: `QGuiApplicationPrivate::platformIntegration()->hasCapability(QPlatformIntegration::ScreenWindowGrabbing)`.
  - Wayland-on-xcb skip and HighDPI non-integer factor skip (`QHighDpiScaling`).
  - Local `QRasterWindow` subclass paints deterministic pattern for pixel sampling.
- **Dependencies:** Qt GUI stack (`QScreen`, `QRasterWindow`, `QPainter`), Qt testlib (`QTest`, `QSignalSpy`), QPA/private headers (`qwindowsysteminterface.h`, `qguiapplication_p.h`, `qhighdpiscaling_p.h`).
- **Integration role:** Regression protection for screen geometry/orientation contracts and screenshot/grab semantics across multi-screen and DPR scenarios.
- **Risks:**
  - Flakiness from compositor/timing (`qWait(1500)`, exposure wait).
  - Environment sensitivity: backend capability, Wayland/X11 mode, DPR rounding, VM slowness.
  - Pixel sampling checks only a few points, so subtle rendering differences may escape.
  - Uses private APIs, so internal refactors can break tests.
- **Study notes:**
  - `grabRect` invalid (`0,0,-1,-1`) means full capture path.
  - Capture size expectations are in device pixels (`* devicePixelRatio`), not logical pixels.
  - `angleBetween` verifies directional asymmetry with `(360 - expected) % 360`.
  - Full-screen grab path crops back to window area before pixel comparison.

