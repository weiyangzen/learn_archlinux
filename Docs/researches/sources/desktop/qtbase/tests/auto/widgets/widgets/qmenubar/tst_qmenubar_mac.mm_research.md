# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qmenubar/tst_qmenubar_mac.mm

Source group: `group-016819-30e8de37f37f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmenubar/.gitignore`
- **Purpose:** Keeps the built test binary `tst_qmenubar` out of source control.
- **Important symbols/config:** Single ignore entry: `tst_qmenubar`.
- **Dependencies:** None.
- **Integration role:** Standard hygiene for Qt autotest build outputs in this test directory.
- **Risks:** Low; if binary naming changes, stale artifacts may be tracked unless ignore is updated.
- **Study notes:** Confirms this folder is test-focused and expected to generate a local executable.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmenubar/BLACKLIST`
- **Purpose:** Declares platform-specific test skips/failures.
- **Important symbols/config:**  
  - `cornerWidgets` skipped on `android` (linked comment `QTBUG-87421`).  
  - `task256322_highlight` and `pressDragRelease` skipped on `wayland`.
- **Dependencies:** Qt test blacklist mechanism (Qt CI/runtime filtering).
- **Integration role:** Stabilizes CI by excluding known-broken scenarios per backend.
- **Risks:** Can mask regressions if entries become stale; should be reviewed when bugs are fixed.
- **Study notes:** Wayland instability is a recurring theme in this suite, also reflected in runtime `QSKIP` checks in source.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmenubar/CMakeLists.txt`
- **Purpose:** Builds and configures the `tst_qmenubar` autotest target.
- **Important symbols/config:**  
  - Standalone test bootstrap via `Qt6BuildInternals` when not building full Qt.  
  - `qt_internal_add_test(tst_qmenubar)` with `tst_qmenubar.cpp`.  
  - Links: `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`, `Qt::TestPrivate`.  
  - macOS extension adds `tst_qmenubar_mac.mm` and `${FWAppKit}`.
- **Dependencies:** Qt internal CMake APIs and private test/widgets libs.
- **Integration role:** Connects generic test logic with platform-specific Objective-C++ helper on macOS.
- **Risks:** Reliance on private APIs (`WidgetsPrivate`, `TestPrivate`) makes it sensitive to internal Qt refactors.
- **Study notes:** Clear separation of cross-platform vs macOS-specific assertions.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmenubar/tst_qmenubar.cpp`
- **Purpose:** Comprehensive behavior/regression test suite for `QMenuBar`, including keyboard/mouse/touch navigation, signal emission, geometry/layout, and historical bug regressions.
- **Important symbols/config:**  
  - Test class: `tst_QMenuBar` (`QTEST_MAIN`).  
  - Helpers: `widgetToWindowPos`, `menuBarActionWindowPos`, `TestMenu`, `LayoutDirectionSaver`, Linux-only `ResizeCounter`.  
  - Setup builders: `initSimpleMenuBar`, `initComplexMenuBar`, `addNumberedMenu`, `createCharacterAction`.  
  - State tracking: `m_simpleActivatedCount`, `m_complexTriggerCount`, `m_lastSimpleAcceleratorId`.  
  - Device matrix: `pressDragRelease_data()` tests mouse + synthetic touchscreen (`QTest::createTouchDevice()`).
  - Extensive `QSKIP` gating for Darwin/Wayland/minimal/offscreen/style differences.
- **Dependencies:**  
  - Qt Widgets (`QMenuBar`, `QMenu`, `QMainWindow`, `QStyle`), Qt Test (`QTest`, `QSignalSpy`, `QTRY_*`), private Qt headers (`qapplication_p.h`, `qtesthelpers_p.h`).  
  - Platform/backend behavior (Wayland/X11/macOS/native menubar integration).
- **Integration role:** Acts as regression guardrail for many QTBUGs (e.g., focus restoration, hidden actions, double trigger, submenu deletion, geometry in RTL, sloppy timer behavior, native platform menu creation).
- **Risks:**  
  - **Flakiness:** Timing/input sensitive tests (`qWait`, asynchronous popup visibility, focus transitions).  
  - **Backend divergence:** Many branches/skip logic imply non-uniform semantics across Wayland/macOS/styles.  
  - **Private API coupling:** Tests may break when internals change even if public behavior is stable.
- **Study notes:**  
  - Coverage is broad but historically bug-driven; good map of fragile menubar edge cases.  
  - Repeated `setNativeMenuBar(false)` is crucial where geometry/visibility assertions are needed.  
  - Good reference for expected triggered-signal propagation between menubar/menu/submenu layers.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmenubar/tst_qmenubar_mac.mm`
- **Purpose:** macOS-specific helper validating native `NSMenu` structure for QTBUG-56275 scenario.
- **Important symbols/config:**  
  - Function `tst_qmenubar_taskQTBUG56275(QMenuBar *menubar)`.  
  - Uses `menubar->toNSMenu()` and checks item count/title (`numberOfItems == 2`, second title `"menu"`).
- **Dependencies:** Cocoa (`NSMenu`), Qt macOS bridge (`QMenuBar::toNSMenu()`).
- **Integration role:** Called from C++ test (`tst_qmenubar.cpp`) only on macOS to verify native-menubar state after clear/reinsert flow.
- **Risks:** Assumes concrete native menu ordering/title; may be fragile if Cocoa integration details evolve.
- **Study notes:** Minimal but critical bridge test for native-object correctness not observable via pure Qt API.

