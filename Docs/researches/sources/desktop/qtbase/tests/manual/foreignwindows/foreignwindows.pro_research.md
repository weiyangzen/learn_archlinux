# Research: sources/desktop/qtbase/tests/manual/foreignwindows/foreignwindows.pro

Source group: `group-017186-f269962cf448`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/foreignwindows/CMakeLists.txt`

- **Purpose**: Defines the `foreignwindows` manual test target for QtBase, wiring platform- and feature-specific diagnostic sources.
- **Important symbols/configuration**:
  - `qt_internal_add_manual_test(foreignwindows ...)` creates the test app.
  - Base sources include `main.cpp` plus shared `diaglib` utilities (`eventfilter`, `qwindowdump`, `textdump`, `nativewindowdump` headers).
  - `DEFINES QT_DIAG_LIB` enables diaglib-related compile paths.
  - Uses private Qt APIs via `Qt::CorePrivate`, `Qt::GuiPrivate`, and optionally `Qt::WidgetsPrivate`.
- **Conditional build branches**:
  - `WIN32`: adds `nativewindowdump_win.cpp` and links `user32`.
  - `UNIX`: adds `nativewindowdump.cpp`.
  - `QT_FEATURE_widgets`: adds widget-debug helpers (`debugproxystyle`, `logwidget`, `qwidgetdump`) + `Qt::WidgetsPrivate`.
  - `QT_FEATURE_opengl`: adds `glinfo` + `Qt::OpenGLWidgets`.
- **Dependencies**: Qt Core/Gui/Widgets/OpenGL modules, internal/private Qt targets, and Windows system lib (`user32`) on Win32.
- **Integration role**: Build-system entrypoint for the manual foreign-window diagnostics app in the Qt test suite.
- **Risks**:
  - Reliance on private Qt libs can break across internal refactors.
  - Feature-conditioned sources may silently omit diagnostics depending on build flags.
- **Study notes**:
  - Compare with `.pro` to track qmake/CMake parity and possible drift.
  - Platform dump implementation is split (`nativewindowdump_win.cpp` vs `nativewindowdump.cpp`).

---

### FILE: `sources/desktop/qtbase/tests/manual/foreignwindows/foreignwindows.pro`

- **Purpose**: Legacy qmake project file for the same manual test app.
- **Important symbols/configuration**:
  - `TEMPLATE = app`
  - `QT += widgets opengl`
  - `CONFIG += cmdline c++11`
  - `SOURCES += main.cpp`
  - `include(../diaglib/diaglib.pri)` pulls shared diagnostic sources/settings.
- **Dependencies**: qmake + `diaglib.pri`; Qt Widgets/OpenGL modules.
- **Integration role**: Non-CMake build path for environments/tests still using qmake.
- **Risks**:
  - Potential config divergence from `CMakeLists.txt` (module list, feature gates, private libs).
- **Study notes**:
  - `diaglib.pri` is key to understanding exact source parity with CMake.
  - `cmdline` indicates this is a tool-like GUI app with CLI-driven behavior.

---

### FILE: `sources/desktop/qtbase/tests/manual/foreignwindows/main.cpp`

- **Purpose**: Manual diagnostic utility to inspect, move, continuously dump, or embed foreign/native windows into Qt widgets.
- **Important symbols/configuration**:
  - `createInternalWindow()` (Windows-only) can create native controls by class name (`BUTTON`, `COMBOBOX`, `EDIT`, `RICHEDIT...`).
  - `EmbeddingWindow` (`QMainWindow`) wraps `QWidget::createWindowContainer(window)` and exposes actions:
    - toggle visibility
    - release embedded foreign window (`setParent(nullptr)`)
    - dump widgets/windows/native windows via `QtDiag::*`
  - `WindowDumper` prints per-window global position using `QDebug` + `std::cout`.
  - CLI options via `QCommandLineParser`:
    - `-a/--all`, `-c/--continuous`, `-m/--move`, `-e/--embed`
    - event filter flags (`--mouse-events`, `--keyboard-events`, `--state-events`)
  - Foreign window attachment uses `QWindow::fromWinId(wid)`.
- **Dependencies**:
  - Qt Widgets/Gui/Core APIs, `diaglib` headers (`eventfilter`, `nativewindowdump`, `qwidgetdump`, `qwindowdump`).
  - Win32 APIs under `Q_OS_WIN` (`CreateWindowEx`, `SetWindowText`, etc.).
- **Integration role**:
  - Runtime harness for manual debugging of cross-toolkit/native window embedding and event behavior.
  - Exercises `diaglib` dump/event tooling from a command-driven test app.
- **Risks**:
  - `QWindow::fromWinId` behavior is platform/backend dependent; embedding may be fragile on some window systems.
  - `-s` (“Disable High DPI scaling”) option is defined but not acted on in code.
  - Raw `QWindow*` lifetime for foreign windows is not explicitly cleaned up; relies on app teardown and platform semantics.
  - `releaseForeignWindow()` detaches parent but does not otherwise manage ownership state beyond disabling action.
- **Study notes**:
  - Useful path to trace embedding semantics: `QWindow::fromWinId` -> `QWidget::createWindowContainer`.
  - Event tracing is opt-in and category-based via `QtDiag::EventFilter`.
  - This is a manual test (`main.moc` included), not a unit-test assertion flow.

