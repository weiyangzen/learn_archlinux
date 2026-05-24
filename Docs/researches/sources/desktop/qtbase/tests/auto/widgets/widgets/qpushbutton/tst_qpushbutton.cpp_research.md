# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qpushbutton/tst_qpushbutton.cpp

Source group: `group-016823-aca3a92b056a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qpushbutton/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qpushbutton` in this test directory.
- **Important config**: Single ignore entry, no patterns or wildcards.
- **Dependencies**: Indirectly tied to local build tooling naming the test binary `tst_qpushbutton`.
- **Integration role**: Keeps repository clean during local/CI test builds for this specific auto test.
- **Risks**: If executable naming changes, stale binaries may no longer be ignored.
- **Study notes**: Confirms this folder is meant to build one focused test target.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qpushbutton/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qpushbutton` Qt auto-test target.
- **Important symbols/configuration**:
  - Conditional standalone setup when not building inside full Qt (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`).
  - `find_package(Qt6BuildInternals ... STANDALONE_TEST)` for standalone test infrastructure.
  - `qt_internal_add_test(tst_qpushbutton ...)` with source `tst_qpushbutton.cpp`.
  - Links private and public widget/gui libs: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**: Qt build internals + private Qt modules; requires CMake 3.16+ in standalone mode.
- **Integration role**: Registers this test in Qt’s test system and ensures private APIs used by the test are linkable.
- **Risks**: Private module linkage can be brittle across Qt internal refactors.
- **Study notes**: Private dependencies explain why test code can query platform/theme internals.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qpushbutton/tst_qpushbutton.cpp`
- **Purpose**: Comprehensive behavioral regression test suite for `QPushButton` across keyboard, mouse, touch, dialog-default semantics, style interaction, and bug regressions.
- **Important symbols/configuration**:
  - Test class: `tst_QPushButton : QObject` with many `private slots` as test cases.
  - Shared fixture: `QPushButton *testWidget`, signal counters (`click_count`, `toggle_count`, `press_count`, `release_count`), touch device via `QTest::createTouchDevice()`.
  - Signal wiring in `initTestCase()` to `onClicked/onPressed/onReleased/onToggled`.
  - Conditional shortcut tests under `#if QT_CONFIG(shortcut)`.
  - Platform-theme key behavior checks via `QGuiApplicationPrivate::platformTheme()->themeHint(QPlatformTheme::ButtonPressKeys)`.
  - Uses `QSignalSpy`, `QTRY_VERIFY/QTRY_COMPARE`, and timed waits for async/UI transitions.
- **Dependencies**:
  - Qt Test framework (`QTest`, `QSignalSpy`), Widgets stack (`QPushButton`, `QDialog`, layouts, styles, menus), and private Qt APIs (`qguiapplication_p.h`, `qapplication_p.h`, `qplatformtheme.h`).
- **Integration role**:
  - Validates core `QPushButton` contract in Qt Widgets.
  - Protects against regressions tied to specific historical bugs (`QTBUG-20191`, `QTBUG-91735`, `QTBUG-97937`, `QTBUG-120976`).
  - Exercises cross-input and cross-style behavior to catch platform/style-dependent breakage.
- **Risks**:
  - Timing-sensitive checks (`qWait`, auto-repeat, expose/active-window waits) may be flaky under slow/virtualized CI.
  - Assertions depend on platform theme hints and style availability; behavior can vary by backend.
  - Private API usage increases maintenance cost during internal Qt changes.
- **Study notes**:
  - Key scenarios worth tracking: Enter-vs-Space semantics, `autoDefault/default` in dialogs, pressed/released transitions when focus/enabled state changes, and menu-open sunken visual state.
  - Tests intentionally verify subtle UI-state transitions, not just signal counts, which makes them valuable for behavior-level regressions.

