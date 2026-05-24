# Research: sources/desktop/qtbase/tests/manual/transientwindow/transientwindow.pro

Source group: `group-017334-5a1d314b16a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/transientwindow/CMakeLists.txt`
- **Purpose**: Defines a Qt manual test executable named `transientwindow` for transient-window behavior exploration.
- **Important symbols/config**: `qt_internal_add_manual_test(...)`, `GUI`, sources list (`main.cpp`, `mainwindow.cpp/.h`), link targets `Qt::Gui` and `Qt::Widgets`.
- **Dependencies**: Qt internal CMake API + GUI/Widgets modules.
- **Integration role**: Registers this test under QtBase manual tests (not unit/CI-style); intended for interactive platform/window-manager verification.
- **Risks**: Uses internal Qt build macro (`qt_internal_*`), so portability outside Qt’s own build system is limited.
- **Study notes**: Compare with `.pro` file to understand dual build-system support (CMake + qmake legacy).

### FILE: `sources/desktop/qtbase/tests/manual/transientwindow/main.cpp`
- **Purpose**: Minimal app bootstrap for the manual test.
- **Important symbols/config**: `QApplication a(argc, argv);`, `MainWindow w;`, `w.show();`, `return a.exec();`.
- **Dependencies**: `QApplication` (Widgets event loop), `MainWindow`.
- **Integration role**: Entry point that launches interactive test UI.
- **Risks**: None notable; standard Qt Widgets lifecycle.
- **Study notes**: No CLI options or diagnostics; behavior analysis must be done via UI interactions.

### FILE: `sources/desktop/qtbase/tests/manual/transientwindow/mainwindow.cpp`
- **Purpose**: Implements manual toggle of a transient `QWindow` owned by a `QMainWindow`.
- **Important symbols/config**:
  - Constructor initializes `m_showButton("Toggle visible", this)` and `m_window(0)`.
  - Signal/slot connection: `clicked()` → `toggleVisible()`.
  - Lazy creation in `toggleVisible()`:
    - `m_window = new QWindow();`
    - `m_window->setTransientParent(windowHandle());`
    - `setMinimumSize(200x100)`, title `"Transient Window"`, flags `Qt::Dialog`.
  - Visibility toggled with `setVisible(!isVisible())`.
- **Dependencies**: Qt Widgets (`QMainWindow`, `QPushButton`) + Qt Gui (`QWindow`).
- **Integration role**: Core behavior probe for transient-parent semantics between widget-backed top-level window and raw `QWindow`.
- **Risks**:
  - `m_window` is heap-allocated and never deleted in destructor (intentional for short-lived manual test, but leaks on paper).
  - Uses old SIGNAL/SLOT string syntax (less compile-time safety than function-pointer connect).
  - `windowHandle()` validity depends on native window creation timing; here it is expected to exist when user clicks after `show()`.
  - Platform/window-manager behavior for transient dialogs may vary.
- **Study notes**: Key line for semantics is `setTransientParent(windowHandle())`; this is the focal point for cross-platform behavior checks.

### FILE: `sources/desktop/qtbase/tests/manual/transientwindow/mainwindow.h`
- **Purpose**: Declares `MainWindow` test UI/controller.
- **Important symbols/config**:
  - `Q_OBJECT` enables Qt meta-object features.
  - Public slot `toggleVisible()`.
  - Members: `QPushButton m_showButton;`, `QWindow* m_window;`.
- **Dependencies**: `QMainWindow`, `QPushButton`, `QWindow`.
- **Integration role**: Defines stateful test harness object used by `main.cpp`.
- **Risks**: Raw pointer ownership for `m_window` is unmanaged in interface (no smart pointer/parent ownership contract stated).
- **Study notes**: Header makes intent clear: one button controls one auxiliary transient window.

### FILE: `sources/desktop/qtbase/tests/manual/transientwindow/transientwindow.pro`
- **Purpose**: Legacy qmake project definition for same manual test app.
- **Important symbols/config**: `QT += core gui widgets`, `TARGET = transientwindow`, `TEMPLATE = app`, source/header lists.
- **Dependencies**: qmake toolchain + Qt Core/Gui/Widgets.
- **Integration role**: Alternative build path alongside CMake for compatibility with older workflows.
- **Risks**: Potential drift from CMake config if one file is updated without the other.
- **Study notes**: Module list includes `core` here, while CMake explicitly links GUI/Widgets; implicit Core linkage is typical in CMake Qt targets.

