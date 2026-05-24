# Research: sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/CMakeLists.txt

Source group: `group-017132-f4cbaf5aa042`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/CMakeLists.txt`
- **Purpose:** CMake build/install definition for the Qt Widgets MDI manual example.
- **Important symbols/configuration:** `project(mdi)`, `find_package(Qt6 ... Core Gui Widgets)`, `qt_add_executable(mdi ...)`, `qt_add_resources(...)`, platform app flags (`WIN32_EXECUTABLE`, `MACOSX_BUNDLE`), install dir via `INSTALL_EXAMPLESDIR`/`INSTALL_EXAMPLEDIR`.
- **Dependencies:** Qt 6 Core/Gui/Widgets; image assets under `images/`.
- **Integration role:** Entry point for modern Qt6+CMake example builds; packages icons into Qt resource system and installs runnable example.
- **Risks:** Resource list must stay in sync with actual files; dual build systems (`CMakeLists.txt` and `mdi.pro`) can drift.
- **Study notes:** Good reference for `qt_standard_project_setup`, `qt_add_resources`, and example install layout conventions.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/main.cpp`
- **Purpose:** Application bootstrap and CLI parsing.
- **Important symbols/configuration:** `QApplication`, `QCommandLineParser`, positional `file` argument, app metadata (`applicationName`, `organizationName`, `version`).
- **Dependencies:** `MainWindow` API (`openFile`, `show`), Qt Core/Widgets command-line utilities.
- **Integration role:** Wires command-line file opening into the UI by calling `MainWindow::openFile` for each positional arg.
- **Risks:** No per-file error reporting in `main` loop beyond behavior inside `openFile`; failures are silent here.
- **Study notes:** Shows canonical Qt CLI parser setup with built-in `--help` and `--version`.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/mainwindow.cpp`
- **Purpose:** Implements the main MDI shell: menus/toolbars/status bar, window management, recent files, persistence, and action routing.
- **Important symbols/configuration:** `QMdiArea`, `createMdiChild`, `updateMenus`, `updateWindowMenu`, recent-file keys (`recentFileList`, `file`) in `QSettings`, `MaxRecentFiles` handling, `QT_NO_CLIPBOARD` feature gates.
- **Dependencies:** `MdiChild`, Qt Widgets (`QMainWindow`, `QMenu`, `QAction`, `QFileDialog`, `QMessageBox`), `QSettings`, `QGuiApplication`.
- **Integration role:** Central coordinator between UI actions and document views; owns subwindow lifecycle and app-level behavior (geometry restore/save, layout direction switch).
- **Risks:** `loadFile` prepends to recent files even on load failure; `newSubWindow()` assumes an active subwindow (guarded by action enablement, but direct invocation could null-deref).
- **Study notes:** Strong example of signal-slot wiring and dynamic Window menu population for MDI apps.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/mainwindow.h`
- **Purpose:** Declares `MainWindow` interface and internal state for MDI management.
- **Important symbols/configuration:** Slots for file/edit/window/help actions; `MaxRecentFiles = 5`; pointers to all action/menu objects; helper methods (`findMdiChild`, `activeMdiChild`, settings/recent-file methods).
- **Dependencies:** Forward declarations for Qt UI types and `MdiChild`; inherits `QMainWindow`.
- **Integration role:** Contract between bootstrap (`main.cpp`) and implementation (`mainwindow.cpp`), exposing only `openFile` publicly.
- **Risks:** Raw pointer members rely on Qt parent ownership patterns; safe in Qt idiom but fragile if parentage changes.
- **Study notes:** Useful map of feature surface before reading implementation.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/mdi.pro`
- **Purpose:** qmake project definition for the same example.
- **Important symbols/configuration:** `QT += widgets`, `requires(qtConfig(filedialog))`, source/header/resource lists, install target path via `QT_INSTALL_EXAMPLES`.
- **Dependencies:** qmake toolchain; same source/resource files as CMake build.
- **Integration role:** Legacy/alternative build path for environments still using qmake.
- **Risks:** Must be maintained in parallel with CMake file to avoid build inconsistencies.
- **Study notes:** Illustrates Qt’s dual build metadata pattern during qmake→CMake transition periods.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/mdi.qrc`
- **Purpose:** Qt resource collection manifest for toolbar/menu icons.
- **Important symbols/configuration:** `<qresource>` with six PNG files; default resource prefix (root in this XML).
- **Dependencies:** Image files in `images/`; consumed by `QIcon(":/images/...")`.
- **Integration role:** Ensures icon assets are embedded in the binary for portable runtime access.
- **Risks:** Missing/renamed files break fallback icons silently depending on theme availability.
- **Study notes:** Compare with CMake `qt_add_resources` list to detect drift.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/mdichild.cpp`
- **Purpose:** Implements per-document editor behavior (load/save/save-as/dirty tracking/close prompts) for MDI subwindows.
- **Important symbols/configuration:** `MdiChild(MdiChild *other)` supports shared-document “new view”; `newFile` sequence naming; `loadFile`, `saveFile` with `QSaveFile`; `maybeSave`; `setCurrentFile`.
- **Dependencies:** `QTextEdit`/`QTextDocument`, file I/O (`QFile`, `QSaveFile`, `QTextStream`), dialogs (`QFileDialog`, `QMessageBox`), cursor override APIs.
- **Integration role:** Document unit used by `MainWindow`; encapsulates document persistence and modified-state UX.
- **Risks:** `setCurrentFile` uses canonical path; if canonicalization fails, stored path may be empty, affecting duplicate-detection logic.
- **Study notes:** Good reference for safe-save pattern (`QSaveFile::commit`) and document-shared multi-view behavior in Qt.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/mdichild.h`
- **Purpose:** Declares editable document widget class used in each MDI subwindow.
- **Important symbols/configuration:** Public file ops (`loadFile`, `save`, `saveAs`, `saveFile`), display helpers (`userFriendlyCurrentFile`, `currentFile`), overridden `closeEvent`, internal `isUntitled` state.
- **Dependencies:** Inherits `QTextEdit`; relies on Qt object model (`Q_OBJECT`).
- **Integration role:** API boundary consumed by `MainWindow` for all document actions.
- **Risks:** `currentFile()` returns raw `QString` state; correctness depends on consistent `setCurrentFile` updates.
- **Study notes:** Header is intentionally minimal, with most workflow complexity pushed into implementation.

