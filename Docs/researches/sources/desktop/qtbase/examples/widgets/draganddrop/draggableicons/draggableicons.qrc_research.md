# Research: sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/draggableicons.qrc

Source group: `group-013616-adfdd3b24e1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/CMakeLists.txt`

- **Purpose**: CMake build definition for the `draggableicons` Qt Widgets example.
- **Important symbols/config**:
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`
  - `qt_add_executable(draggableicons ...)`
  - `set_target_properties(... WIN32_EXECUTABLE TRUE MACOSX_BUNDLE TRUE)`
  - Emscripten-specific linker flags: `-sASYNCIFY -Os`
  - Resource embedding via `qt_add_resources(... PREFIX "/" FILES images/*.png)`
  - Install/deploy with `qt_generate_deploy_app_script(...)`
- **Dependencies**: Qt6 Core/Gui/Widgets, CMake 3.16+, Qt deployment tooling.
- **Integration role**: Primary modern build path; embeds assets so runtime code can load `:/images/...` paths.
- **Risks**:
  - Emscripten flags are hardcoded; may need tuning for newer toolchains/perf goals.
  - Resource prefix must stay aligned with code (`:/images/...`).
- **Study notes**: Good reference for Qt6 CMake idioms and cross-platform packaging/deploy script generation.

---

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/draggableicons.pro`

- **Purpose**: Legacy qmake project file for the same example.
- **Important symbols/config**:
  - `QT += widgets`
  - `HEADERS`, `SOURCES`, `RESOURCES = draggableicons.qrc`
  - `wasm { QMAKE_LFLAGS += -sASYNCIFY -Os }`
  - Example install target under `$$[QT_INSTALL_EXAMPLES]/...`
- **Dependencies**: qmake toolchain, Qt Widgets module, `.qrc` resource file.
- **Integration role**: Backward-compatible build path alongside CMake.
- **Risks**:
  - Dual build systems can drift (flags/files/install behavior mismatch).
- **Study notes**: Useful for comparing qmake vs CMake resource and wasm flag wiring.

---

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/draggableicons.qrc`

- **Purpose**: Declares embedded image resources.
- **Important symbols/config**:
  - `<qresource prefix="">`
  - Files: `images/boat.png`, `images/car.png`, `images/house.png`
- **Dependencies**: Qt resource system (RCC).
- **Integration role**: Enables lookup by runtime paths like `:/images/boat.png`.
- **Risks**:
  - Empty prefix plus file paths implies exact runtime path expectations; renames break loads silently (pixmap may be null).
- **Study notes**: Minimal example of Qt resource packaging used by drag payload visuals.

---

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/dragwidget.cpp`

- **Purpose**: Implements drag-and-drop behavior for icon labels inside a framed widget.
- **Important symbols/config**:
  - `setAcceptDrops(true)` enables drop target behavior.
  - Custom MIME type: `"application/x-dnditemdata"`.
  - Serialized payload via `QDataStream`: `QPixmap` + click offset (`QPoint`).
  - `QDrag::exec(Qt::CopyAction | Qt::MoveAction, Qt::CopyAction)` with move/copy semantics.
  - `Qt::WA_DeleteOnClose` on icon labels.
- **Dependencies**: Qt Widgets event system (`QDragEnterEvent`, `QDropEvent`, `QMouseEvent`), `QDrag`, `QMimeData`, `QDataStream`.
- **Integration role**: Core logic of the example; demonstrates intra-widget move and inter-widget copy/move using the same payload format.
- **Risks**:
  - `static_cast<QLabel*>(childAt(...))` assumes child is `QLabel`; fragile if other child widget types are added later.
  - No explicit validation of deserialization success (trusts MIME payload correctness).
  - Reparenting/removal before drag is subtle; future edits can introduce orphan/visibility bugs.
- **Study notes**:
  - Good pattern for custom drag payloads.
  - Observe source-sensitive behavior: same widget forces `MoveAction`, other widget accepts proposed action.

---

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/dragwidget.h`

- **Purpose**: Declares `DragWidget` as a `QFrame` subclass handling drag/drop and mouse press.
- **Important symbols/config**:
  - Overrides: `dragEnterEvent`, `dragMoveEvent`, `dropEvent`, `mousePressEvent`.
  - Constructor: `explicit DragWidget(QWidget *parent = nullptr)`.
- **Dependencies**: `QFrame`; event type declarations (some explicit via forward declarations).
- **Integration role**: Public interface for reusable drag-enabled panel used by `main.cpp`.
- **Risks**:
  - Header forward-declares `QDragEnterEvent`/`QDropEvent` but not `QDragMoveEvent`/`QMouseEvent`; currently likely covered transitively, but this is include-fragile.
- **Study notes**: Compact example of event override surface for widget-level DnD.

---

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/main.cpp`

- **Purpose**: App entry point wiring two `DragWidget` instances side-by-side.
- **Important symbols/config**:
  - `QApplication app(argc, argv);`
  - `QHBoxLayout` with two `new DragWidget`
  - Window title: `"Draggable Icons"`
- **Dependencies**: Qt application/event loop, layout system, `DragWidget`.
- **Integration role**: Demonstrates inter-widget drag/drop behavior by placing two identical drop zones in one window.
- **Risks**:
  - None significant for example scope; ownership is handled by Qt parent/layout hierarchy.
- **Study notes**: Minimal harness focused on showcasing DnD interactions, not app architecture.

