# Research: sources/desktop/qtbase/tests/manual/widgets/widgets/qtoolbutton/menuOnMultiScreens/menuOnMultiScreens.pro

Source group: `group-017391-c737c1e767d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/widgets/widgets/qtoolbutton/menuOnMultiScreens/CMakeLists.txt`

- **Purpose**: Defines a Qt manual test target `menuOnMultiScreens` in the CMake build system.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(menuOnMultiScreens ...)`: marks this as a manual (non-automated) test binary.
  - `GUI`: indicates GUI app linkage/behavior.
  - `SOURCES main.cpp`: single source entry point.
  - `LIBRARIES Qt::Gui Qt::Widgets`: explicit module linkage for screen handling and widgets.
- **Dependencies**: Qt internal CMake API plus `Qt::Gui` and `Qt::Widgets`.
- **Integration role**: CMake-side registration for running this manual regression check within `qtbase/tests/manual`.
- **Risks**:
  - Uses Qt internal macro (`qt_internal_add_manual_test`), so portability outside Qt’s own build environment is limited.
  - Manual test means no CI assertion coverage by default.
- **Study notes**:
  - Compare with sibling manual tests to see standard manual-test conventions.
  - Map this with `.pro` file to understand dual build-system support (CMake + qmake).

---

### `sources/desktop/qtbase/tests/manual/widgets/widgets/qtoolbutton/menuOnMultiScreens/main.cpp`

- **Purpose**: Manual visual test for `QToolButton` menu popup placement across multi-screen geometries (especially nontrivial origins/stacking).
- **Important symbols/config**:
  - `MyMainWindow : QMainWindow`: constructs toolbar + toolbutton + attached menu.
  - `QToolBar`, `QToolButton`, `QMenu`: core widgets under test.
  - `button->setMenu(menu)`: enables menu popup behavior being validated.
  - `for (QScreen *s : a.screens())`: creates one window per detected screen.
  - `w->setGeometry(s->availableGeometry())`: positions each window to each screen’s available area.
  - `qDeleteAll(windows)`: explicit cleanup after event loop.
- **Dependencies**:
  - Qt Widgets app runtime (`QApplication`, `QMainWindow`, widget classes).
  - Screen enumeration via `QScreen` from `QtGui`.
- **Integration role**:
  - Runtime/manual validation tool for a specific UI geometry behavior in multi-monitor setups.
  - Likely used by developers/testers reproducing placement issues.
- **Risks**:
  - No assertions/logging; correctness is observer-dependent.
  - Behavior may vary by window manager/platform/compositor.
  - Uses `setIcon(pix)` with `QPixmap` (implicit conversion to `QIcon`) which is fine but indirect.
  - Windows are heap-allocated and only deleted after `exec()` exits; acceptable for test but not ideal as a reusable pattern.
- **Study notes**:
  - To verify intent, test with monitors arranged left/right and above/below, including negative virtual coordinates.
  - If converting to automated coverage, inspect popup geometry via event hooks or platform abstraction points.

---

### `sources/desktop/qtbase/tests/manual/widgets/widgets/qtoolbutton/menuOnMultiScreens/menuOnMultiScreens.pro`

- **Purpose**: qmake project definition for the same manual test app.
- **Important symbols/config**:
  - `TEMPLATE = app`: builds an executable.
  - `QT += widgets`: module dependency declaration.
  - `SOURCES += main.cpp`: single source file.
- **Dependencies**: qmake toolchain and Qt Widgets module.
- **Integration role**: Legacy/parallel build-system support, allowing the test to build in qmake-based workflows.
- **Risks**:
  - Potential drift from CMake config if one file changes and the other is not updated.
  - Minimal declarations rely on qmake defaults; less explicit than CMake target metadata.
- **Study notes**:
  - Track whether Qt tree still actively uses qmake for this test path; if not, this may be compatibility baggage.
  - Useful reference for mapping equivalent CMake vs qmake declarations in Qt tests.

