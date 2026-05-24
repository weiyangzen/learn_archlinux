# Research: sources/desktop/qtbase/tests/manual/cocoa/popups/CMakeLists.txt

Source group: `group-017066-2d43d5f9db6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/cocoa/popups/CMakeLists.txt`
- **Purpose**: Defines a Qt manual test target named `popups` for Cocoa-related popup behavior testing.
- **Important symbols/configuration**:
  - `qt_internal_add_manual_test(popups ...)`
  - `SOURCES main.cpp`
  - `LIBRARIES Qt::Gui Qt::Widgets`
- **Dependencies**: Requires Qt GUI and Widgets modules; relies on Qt’s internal CMake test macro infrastructure.
- **Integration role**: Build-system entry for CMake-based Qt builds; links the test executable into the manual test suite (not an automated unit test).
- **Risks**:
  - Uses internal Qt macro (`qt_internal_add_manual_test`), so portability outside Qt’s own build environment is limited.
- **Study notes**:
  - This is the CMake-side equivalent of the `.pro` file; useful for comparing qmake vs CMake test registration in QtBase.

### `sources/desktop/qtbase/tests/manual/cocoa/popups/main.cpp`
- **Purpose**: Manual GUI test app to verify popup-closing behavior on Cocoa (menus, combo popup, tooltip, and a raw `QWindow` with `Qt::Popup`).
- **Important symbols/configuration**:
  - `class Window : public QWidget` with slots:
    - `triggered(QAction*)`: writes selected action text into `QLineEdit`.
    - `clean()`: clears `QLineEdit` when menu opens.
    - `showPoppWindow()`: creates/shows transient `QWindow` flagged as `Qt::Popup`.
  - Popup-related setup:
    - `QToolButton` + `QMenu` (`MenuButtonPopup`)
    - nested submenus (`addMenu`)
    - `QComboBox` items
    - tooltip via `QLabel::setToolTip`
  - Signal/slot syntax uses old macro form (`SIGNAL`/`SLOT`).
  - `#include "main.moc"` required due to `Q_OBJECT` in same TU.
- **Dependencies**:
  - `<QtWidgets>` umbrella include; runtime depends on `QApplication`.
  - Uses both Widgets and Windowing APIs (`QWindow`, transient parent, popup flags).
- **Integration role**:
  - Core executable logic for the manual test target; exercised interactively by a tester validating Cocoa popup behavior.
- **Risks**:
  - `showPoppWindow()` allocates `QWindow` with `new` and no explicit ownership cleanup; repeated clicks can leak windows.
  - No handle retained for popup lifecycle assertions, so verification is visual/manual only.
  - Typo-like slot name `showPoppWindow` (double `p`) may reduce readability/searchability.
  - `group->setLayout(layout); setLayout(layout);` assigns the same layout to both group and top-level widget, which is unusual and potentially incorrect/fragile.
- **Study notes**:
  - Good example of mixed popup surfaces in one harness.
  - Demonstrates transient parenting (`setTransientParent`) for popup window behavior relative to widget windows.

### `sources/desktop/qtbase/tests/manual/cocoa/popups/popups.pro`
- **Purpose**: qmake project definition for the same manual popup test.
- **Important symbols/configuration**:
  - `QT += widgets`
  - `SOURCES = main.cpp`
  - `CONFIG -= app_bundle`
- **Dependencies**: Qt Widgets module; implicitly core/gui via qmake module resolution.
- **Integration role**: Legacy/parallel build entry for qmake-based workflows alongside CMake.
- **Risks**:
  - `CONFIG -= app_bundle` changes macOS packaging behavior; may affect launch/runtime context compared with normal `.app` bundle execution.
- **Study notes**:
  - Confirms dual build-system support in this test area (CMake + qmake).

