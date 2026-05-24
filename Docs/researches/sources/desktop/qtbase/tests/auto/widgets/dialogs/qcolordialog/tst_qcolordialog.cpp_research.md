# Research: sources/desktop/qtbase/tests/auto/widgets/dialogs/qcolordialog/tst_qcolordialog.cpp

Source group: `group-016699-461bec60d1e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/dialogs/qcolordialog/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qcolordialog` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qcolordialog`.
- **Dependencies**: Git ignore behavior only; no runtime/build dependency.
- **Integration role**: Keeps local/CI build artifacts from being committed when this auto test is built in-tree.
- **Risks**: Minimal; if binary naming changes, ignore may become stale.
- **Study notes**: Confirms legacy-style per-test binary naming convention in Qt test tree.

### `sources/desktop/qtbase/tests/auto/widgets/dialogs/qcolordialog/CMakeLists.txt`
- **Purpose**: Defines the `tst_qcolordialog` Qt auto-test target and standalone-test bootstrap logic.
- **Important symbols/config**:
  - Guard for standalone test setup: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qcolordialog ...)`.
  - Links: `Qt::Gui`, `Qt::Widgets`.
- **Dependencies**: Qt build internals CMake API, Qt GUI/Widgets modules, test source `tst_qcolordialog.cpp`.
- **Integration role**: Registers this test in Qt’s internal test harness while still supporting out-of-tree standalone execution.
- **Risks**: Uses Qt-internal CMake macros; portability depends on Qt’s build internals package availability.
- **Study notes**: Good example of dual-mode (in-Qt vs standalone) test CMake pattern.

### `sources/desktop/qtbase/tests/auto/widgets/dialogs/qcolordialog/tst_qcolordialog.cpp`
- **Purpose**: Regression and behavior tests for `QColorDialog`, especially modality, native/non-native behavior, signal emission, lifecycle safety, and option defaults.
- **Important symbols/config**:
  - Test class: `tst_QColorDialog` with slots covering historical bugs (`QTBUG_43548`, `QTBUG-50842`, `QTBUG-24320` comments).
  - Helper subclasses:
    - `TestNativeDialog` captures `qApp->activeModalWidget()`.
    - `ColorDialog` overrides `event()` to detect `QEvent::Polish` and verify option behavior after polishing.
  - Data-driven test: `hexColor_data()` + `hexColor()` validating typed hex input and `currentColorChanged` signal counts.
  - Safety/lifecycle checks:
    - `noCrashWhenParentIsDeleted()` with `QPointer` parent deletion during modal `getColor()`.
    - `hideNativeByDestruction()` verifies native dialog closes when transient parent chain is destroyed.
  - Event-loop orchestration: heavy use of `QTimer::singleShot`, `QTRY_*`, `qWaitForWindowExposed`, `qWaitForWindowActive`.
  - Platform conditionals: Linux skips for flakiness/crash risk; macOS expected fail in one path.
- **Dependencies**: `QTest`, `QtGui`, `QtWidgets/QColorDialog`, `QLineEdit`, `QSignalSpy`, application event loop semantics, widget object names (notably `"qt_colorname_lineedit"`).
- **Integration role**: Guards Qt Widgets dialog behavior against regressions in native helper interaction, modality reporting, text-input parsing, and parent-destruction robustness.
- **Risks**:
  - **Flakiness/timing sensitivity**: fixed millisecond timers and async UI activation checks.
  - **Platform divergence**: explicit Linux skips and macOS expected-fail indicate unstable native paths.
  - **Internal-coupling risk**: test depends on child object name `"qt_colorname_lineedit"`; UI refactors can break test without functional regression.
  - **Signal-count brittleness**: exact `currentColorChanged` counts may vary with backend/input handling differences.
- **Study notes**:
  - Demonstrates Qt test idioms for GUI async behavior (`QTRY_COMPARE`, `QPointer`, timer-driven automation).
  - Useful reference for validating modal/native dialog ownership and shutdown correctness.
  - Highlights subtle distinction in default options before/after polish for subclassed dialogs.

