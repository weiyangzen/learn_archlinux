# Research: sources/desktop/qtbase/examples/widgets/draganddrop/draggabletext/draggabletext.pro

Source group: `group-013618-aff82c2d18bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggabletext/CMakeLists.txt`
- **Purpose**: Qt 6 CMake build script for the `draggabletext` widget example.
- **Important symbols/config**:
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`
  - `qt_add_executable(draggabletext ...)`
  - `qt_add_resources(... PREFIX "/dictionary" FILES words.txt)` embeds runtime text data.
  - `if(EMSCRIPTEN) target_link_options(... -sASYNCIFY -Os)` adds wasm-specific linker flags.
  - `qt_generate_deploy_app_script(...)` + `install(SCRIPT ...)` for deployment packaging.
- **Dependencies**: Qt6 Core/Gui/Widgets; CMake ≥ 3.16.
- **Integration role**: Defines the example binary, wires in resource data, and sets install/deploy behavior across desktop + wasm.
- **Risks**:
  - Platform flags (`WIN32_EXECUTABLE`, `MACOSX_BUNDLE`) may affect launch/debug expectations.
  - Emscripten flags trade size/perf vs async capability.
- **Study notes**: Good reference for Qt’s modern CMake flow replacing qmake patterns.

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggabletext/draggabletext.pro`
- **Purpose**: qmake project file for the same example (legacy build system support).
- **Important symbols/config**:
  - `QT += widgets`
  - `RESOURCES = draggabletext.qrc`
  - `wasm { QMAKE_LFLAGS += -sASYNCIFY -Os }`
  - install target path under Qt examples tree.
- **Dependencies**: qmake + Qt Widgets module.
- **Integration role**: Parallel build definition to CMake for users/buildbots still using qmake.
- **Risks**: Dual build metadata (CMake + qmake) can drift if updated inconsistently.
- **Study notes**: Useful for mapping old qmake directives to CMake equivalents.

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggabletext/draggabletext.qrc`
- **Purpose**: Qt resource collection file embedding `words.txt`.
- **Important symbols/config**:
  - `<qresource prefix="/dictionary">`
  - `<file>words.txt</file>`
- **Dependencies**: Qt Resource System (RCC).
- **Integration role**: Enables runtime path `:/dictionary/words.txt` used by `DragWidget`.
- **Risks**: Prefix/path mismatch would cause startup failure in code (`qFatal`).
- **Study notes**: Minimal example of static data packaging into executable.

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggabletext/dragwidget.cpp`
- **Purpose**: Core drag-and-drop behavior implementation for movable text labels.
- **Important symbols/config**:
  - `createDragLabel(...)`: standardized label styling.
  - `hotSpotMimeDataKey() -> "application/x-hotspot"` custom MIME payload for cursor offset.
  - Constructor reads `:/dictionary/words.txt`, creates labels, enables drops.
  - `dragEnterEvent` accepts text MIME; sets `MoveAction` for internal drags.
  - `dropEvent` splits dropped text on whitespace, recreates labels at drop location with hotspot correction.
  - `mousePressEvent` starts `QDrag`, renders DPR-aware pixmap preview, closes source label on move.
- **Dependencies**: QtWidgets umbrella include, QMimeData/QDrag/QLabel/QFile/QTextStream/QRegularExpression.
- **Integration role**: Primary UI logic; depends on resource file and is instantiated by `main.cpp`.
- **Risks**:
  - Hardcoded layout constants (`x >= 245`, min width 400) are demo-oriented, not adaptive.
  - `qFatal` on missing resource turns packaging errors into hard crash.
  - Cleanup loop deletes all invisible child widgets, which is broad if widget hierarchy grows.
  - Assumes drag payload format for hotspot; malformed data falls back silently to `(0,0)`.
- **Study notes**: Demonstrates Qt DnD lifecycle end-to-end, including custom MIME metadata and HiDPI drag pixmap handling.

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggabletext/dragwidget.h`
- **Purpose**: `DragWidget` class declaration and event override interface.
- **Important symbols/config**:
  - Inherits `QWidget`.
  - Overrides: `dragEnterEvent`, `dropEvent`, `mousePressEvent`.
- **Dependencies**: `QWidget`; forward declarations for drag/drop event types.
- **Integration role**: Public contract consumed by `main.cpp`; implemented in `dragwidget.cpp`.
- **Risks**: No explicit signal/slot API; extension points are only event overrides.
- **Study notes**: Clean minimal header for event-driven widget specialization.

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggabletext/main.cpp`
- **Purpose**: Application entry point.
- **Important symbols/config**:
  - Creates `QApplication`.
  - Instantiates/shows `DragWidget`.
  - Runs event loop with `app.exec()`.
- **Dependencies**: Qt Widgets runtime + `DragWidget`.
- **Integration role**: Bootstraps the example and hands control to widget event handling.
- **Risks**: None beyond standard GUI app startup assumptions.
- **Study notes**: Canonical minimal Qt Widgets `main()` pattern.

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggabletext/words.txt`
- **Purpose**: Seed dictionary text used to generate draggable labels.
- **Important symbols/config**: Plain whitespace-delimited tokens (one word per line in practice).
- **Dependencies**: Loaded via Qt resource path, not filesystem path.
- **Integration role**: Demo content source for initial UI state.
- **Risks**: Content quality directly affects initial layout density/readability.
- **Study notes**: Any whitespace-separated text works; this file is data-only and easy to swap for experiments.

