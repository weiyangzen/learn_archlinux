# Research: sources/desktop/qtbase/tests/manual/examples/widgets/touch/dials/CMakeLists.txt

Source group: `group-017149-e410852db093`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/touch/dials/CMakeLists.txt`

- **Purpose**: Defines the CMake build/install recipe for the `dials` manual touch/widgets example.
- **Important symbols/config**
  - `project(dials LANGUAGES CXX)`.
  - `INSTALL_EXAMPLESDIR` defaulted to `"examples"` if unset.
  - `INSTALL_EXAMPLEDIR` resolved to `.../widgets/touch/dials`.
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`.
  - `qt_add_executable(dials dials.ui main.cpp)` enables UI file processing.
  - `WIN32_EXECUTABLE` and `MACOSX_BUNDLE` set for platform-native app packaging behavior.
  - `install(TARGETS dials ...)` installs runtime/bundle/library outputs to example dir.
- **Dependencies**: Qt6 `Core`, `Gui`, `Widgets`; CMake 3.16+; Qt CMake API (`qt_standard_project_setup`).
- **Integration role**: Modern build-system entrypoint for this example in Qt6 trees; complements legacy qmake `.pro`.
- **Risks / caveats**
  - Install dir depends on externally provided `INSTALL_EXAMPLESDIR`; packaging can diverge if overridden incorrectly.
  - Manual example build only; no test target/assertion wiring.
- **Study notes**: Good minimal reference for Qt Widgets example packaging across Windows/macOS/Linux with a `.ui`-driven executable.

### FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/touch/dials/dials.pro`

- **Purpose**: Legacy qmake project definition for the same example.
- **Important symbols/config**
  - `QT += widgets`.
  - `SOURCES += main.cpp`, `FORMS += dials.ui`.
  - Install target: `target.path = $$[QT_INSTALL_EXAMPLES]/widgets/touch/dials`.
- **Dependencies**: qmake toolchain; Qt Widgets module.
- **Integration role**: Backward-compatible build path alongside CMake, useful in mixed/older Qt build workflows.
- **Risks / caveats**
  - Dual build metadata (`CMakeLists.txt` + `.pro`) can drift over time.
  - No explicit module granularity beyond `widgets` (indirectly pulls needed GUI/Core).
- **Study notes**: Shows classic qmake example layout conventions (`FORMS`, `INSTALLS`).

### FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/touch/dials/dials.ui`

- **Purpose**: Qt Designer UI definition for a simple touch-target surface of dials.
- **Important symbols/config**
  - Top-level widget class/name: `QWidget` / `Dials`.
  - `QGridLayout` with 2 rows × 4 columns.
  - Eight `QDial` widgets (`dial_1` ... `dial_8`), each with `notchesVisible=true`.
  - Default geometry `400x300`, window title `"Form"`.
- **Dependencies**: Processed by `uic` into `ui_dials.h`; consumed by `Ui::Dials::setupUi`.
- **Integration role**: Declarative UI layer; runtime logic in `main.cpp` applies touch behavior to generated slider widgets.
- **Risks / caveats**
  - Generic window title and fixed initial geometry are demo-grade, not product-grade UX.
  - Explicitly named per-dial widgets are fine for demos but scale poorly without programmatic generation.
- **Study notes**: Useful as a minimal pattern for mass-instantiating homogeneous interactive widgets in Designer.

### FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/touch/dials/main.cpp`

- **Purpose**: Application bootstrap and runtime behavior for enabling touch events on all slider-like controls in the UI.
- **Important symbols/config**
  - `QApplication app(argc, argv);`
  - `Ui::Dials dialsUi; dialsUi.setupUi(&window);`
  - `window.findChildren<QAbstractSlider *>()` discovers all sliders (including `QDial`).
  - `slider->setAttribute(Qt::WA_AcceptTouchEvents);` enables touch event acceptance per widget.
  - `window.showMaximized();` then `app.exec()`.
- **Dependencies**: Qt Widgets runtime (`QApplication`, `QWidget`, `QDial`, `QAbstractSlider`), generated header `ui_dials.h`.
- **Integration role**: Connects generated UI to touch-specific widget attributes; serves as manual test harness for touch interaction behavior.
- **Risks / caveats**
  - Manual test only: no automated verification of touch handling.
  - Maximized display may behave differently across desktops/window managers.
  - Touch acceptance attribute alone does not validate gesture semantics/device-specific event delivery.
- **Study notes**: Nice idiom: apply behavior broadly via base-class child lookup (`QAbstractSlider`) rather than per-widget hardcoding.

