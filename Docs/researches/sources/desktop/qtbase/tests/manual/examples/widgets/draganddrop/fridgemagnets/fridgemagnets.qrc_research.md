# Research: sources/desktop/qtbase/tests/manual/examples/widgets/draganddrop/fridgemagnets/fridgemagnets.qrc

Source group: `group-017112-b4cc054f8843`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/examples/widgets/draganddrop/fridgemagnets/CMakeLists.txt`
- **Purpose**: CMake build/install definition for the Qt Widgets manual drag-and-drop example `fridgemagnets`.
- **Important symbols/config**:
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`
  - `qt_add_executable(fridgemagnets ...)`
  - `qt_add_resources(... PREFIX "/dictionary" FILES words.txt)` embeds dictionary text in Qt resource system.
  - `WIN32_EXECUTABLE` and `MACOSX_BUNDLE` set app packaging behavior.
  - `INSTALL_EXAMPLEDIR` defaults to `examples/widgets/draganddrop/fridgemagnets`.
- **Dependencies**: Qt6 Core/Gui/Widgets; CMake >= 3.16.
- **Integration role**: Primary Qt6 build path; supersedes qmake file for modern builds while keeping same runtime assets.
- **Risks**: Resource prefix/path must match runtime lookup (`:/dictionary/words.txt`), otherwise startup content silently degrades.
- **Study notes**: Good minimal template for Qt6 example packaging + embedded resource wiring.

## `sources/desktop/qtbase/tests/manual/examples/widgets/draganddrop/fridgemagnets/draglabel.cpp`
- **Purpose**: Implements draggable “magnet” label rendering and text storage.
- **Important symbols/config**:
  - `DragLabel::DragLabel(const QString&, QWidget*)` paints rounded magnet-like pixmap into `QImage`.
  - Uses `QLinearGradient`, antialiasing, `QFont::ForceOutline`, and `drawText`.
  - `m_labelText` stores canonical payload text used by drag mime data.
- **Dependencies**: QtWidgets painting stack (`QLabel`, `QPainter`, `QImage`, gradients/fonts).
- **Integration role**: Visual/token unit used by `DragWidget` for both initial dictionary words and dropped content.
- **Risks**: Fixed padding/gradient values are hardcoded; long words may produce awkward sizing but not crashes.
- **Study notes**: Demonstrates “render once to pixmap” pattern for lightweight draggable widgets.

## `sources/desktop/qtbase/tests/manual/examples/widgets/draganddrop/fridgemagnets/draglabel.h`
- **Purpose**: Declares `DragLabel` subclass API.
- **Important symbols/config**:
  - `class DragLabel : public QLabel`
  - `QString labelText() const`
  - private `QString m_labelText`
- **Dependencies**: `QLabel`; forward declarations are mostly unused leftovers from tutorial scaffolding.
- **Integration role**: Defines typed child object expected by `DragWidget::mousePressEvent`.
- **Risks**: No virtual destructor override needed (inherits QWidget hierarchy); minimal risk.
- **Study notes**: Intentionally tiny class: visual cache + semantic text accessor.

## `sources/desktop/qtbase/tests/manual/examples/widgets/draganddrop/fridgemagnets/dragwidget.cpp`
- **Purpose**: Core DnD board logic: load words, place labels, support copy/move drag operations and text drops.
- **Important symbols/config**:
  - `fridgetMagnetsMimeType()` returns custom MIME `application/x-fridgemagnet`.
  - Constructor reads `:/dictionary/words.txt` and lays out `DragLabel` tiles.
  - Enables `setAcceptDrops(true)` and white background.
  - Event handlers:
    - `dragEnterEvent` / `dragMoveEvent`: accept internal custom MIME moves, external copies, and plain text.
    - `dropEvent`: deserialize `QString + QPoint offset` from `QDataStream`, or split plain text by regex whitespace.
    - `mousePressEvent`: package dragged label data, hide source, execute drag, then close/show based on action.
- **Dependencies**: QtWidgets DnD stack (`QDrag`, `QMimeData`, drop/drag events), QtCore stream/regex/io.
- **Integration role**: Main interactive surface instantiated by `main.cpp`.
- **Risks**:
  - `static_cast<DragLabel*>(childAt(...))` assumes clicked child is always `DragLabel`; unsafe if other child widget types are added later (would need `qobject_cast`).
  - `dictionaryFile.open(...)` return value ignored; missing resource leads to empty board without explicit error.
  - Hardcoded layout threshold (`x >= 245`) and min size reduce adaptability.
- **Study notes**: Clear reference implementation of Qt custom MIME + fallback text DnD interoperability.

## `sources/desktop/qtbase/tests/manual/examples/widgets/draganddrop/fridgemagnets/dragwidget.h`
- **Purpose**: Declares `DragWidget` and overridden input/DnD handlers.
- **Important symbols/config**:
  - Overrides: `dragEnterEvent`, `dragMoveEvent`, `dropEvent`, `mousePressEvent`.
  - Constructor `explicit DragWidget(QWidget *parent = nullptr)`.
- **Dependencies**: `QWidget` plus event types.
- **Integration role**: Public interface for app main window behavior.
- **Risks**: Header forward-declares `QDragEnterEvent`/`QDropEvent` but not all used event types (`QDragMoveEvent`, `QMouseEvent`)—works because definitions are in `.cpp`, but stylistically inconsistent.
- **Study notes**: Standard Qt event-driven subclass contract.

## `sources/desktop/qtbase/tests/manual/examples/widgets/draganddrop/fridgemagnets/fridgemagnets.pro`
- **Purpose**: Legacy qmake project definition for same example.
- **Important symbols/config**:
  - `QT += widgets`
  - `HEADERS/SOURCES/RESOURCES` lists project files including `fridgemagnets.qrc`.
  - Install target to `$$[QT_INSTALL_EXAMPLES]/widgets/draganddrop/fridgemagnets`.
- **Dependencies**: qmake toolchain + Qt Widgets module.
- **Integration role**: Backward-compatible build path alongside CMake.
- **Risks**: Dual build-system maintenance can drift (file lists/resource setup).
- **Study notes**: Useful for comparing qmake-to-CMake migration equivalence.

## `sources/desktop/qtbase/tests/manual/examples/widgets/draganddrop/fridgemagnets/fridgemagnets.qrc`
- **Purpose**: Qt resource collection mapping runtime path to dictionary file.
- **Important symbols/config**:
  - `<qresource prefix="/dictionary">`
  - `<file>words.txt</file>`
- **Dependencies**: Qt resource compiler (`rcc`) in qmake/CMake flows.
- **Integration role**: Supplies embedded words consumed by `QFile(":/dictionary/words.txt")`.
- **Risks**: Prefix/file mismatch would break initial population.
- **Study notes**: Mirrors CMake `qt_add_resources` configuration exactly.

## `sources/desktop/qtbase/tests/manual/examples/widgets/draganddrop/fridgemagnets/main.cpp`
- **Purpose**: Entry point; creates application and shows `DragWidget`.
- **Important symbols/config**:
  - Checks CLI flag `-small-screen` via `QApplication::arguments()`.
  - Chooses `showFullScreen()` vs `show()`.
- **Dependencies**: `QApplication`, `DragWidget`.
- **Integration role**: Launch wrapper for manual testing under normal and constrained display modes.
- **Risks**: None significant; argument parsing is intentionally minimal.
- **Study notes**: Useful pattern for example-mode runtime toggles without full parser.

## `sources/desktop/qtbase/tests/manual/examples/widgets/draganddrop/fridgemagnets/words.txt`
- **Purpose**: Seed corpus for initial magnet labels.
- **Important symbols/config**: Plain newline-delimited tokens; includes repeated words and mixed capitalization.
- **Dependencies**: Parsed by `QTextStream >> word` in `DragWidget`.
- **Integration role**: Content fixture for demonstrating drag/rearrange/copy behavior.
- **Risks**: Token-based parsing strips punctuation context; only whitespace-separated words are preserved.
- **Study notes**: Text echoes “colorless green ideas sleep furiously” phrase, likely chosen for memorable demo semantics.

