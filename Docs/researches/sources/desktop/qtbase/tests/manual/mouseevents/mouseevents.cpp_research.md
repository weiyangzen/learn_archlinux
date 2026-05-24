# Research: sources/desktop/qtbase/tests/manual/mouseevents/mouseevents.cpp

Source group: `group-017214-b97c79201bb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/mouseevents/CMakeLists.txt`

- **Purpose**: Declares a Qt manual test target named `mouseevents` for interactive mouse/drag-drop behavior checking.
- **Important configuration/symbols**:
  - Conditional standalone setup:
    - If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets `cmake_minimum_required(3.16)`, creates `project(mouseevents)`, and loads `Qt6BuildInternals` with `STANDALONE_TEST`.
  - `qt_internal_add_manual_test(mouseevents ...)` registers the manual test executable.
  - Compile definitions:
    - `QT_ENABLE_STRICT_MODE_UP_TO=QT_VERSION_CHECK(6,11,0)`
    - `QT_NO_CAST_FROM_ASCII`
- **Dependencies**:
  - Links `Qt::Widgets` (covers QWidget-based UI, event handling, DnD widgets used in source).
  - Depends on Qt internal CMake API (`qt_internal_add_manual_test`), so this is not generic external CMake.
- **Integration role**:
  - Sits under `tests/manual`, so it is intended for human-driven validation, not automated CI assertions.
- **Risks / caveats**:
  - Uses Qt internal build macros; portability outside Qt source tree depends on `Qt6BuildInternals`.
  - Manual tests can regress silently if not regularly exercised by humans.
- **Study notes**:
  - Good reference pattern for dual-mode test setup (in-tree vs standalone).
  - Strict-mode define indicates intent to catch API/behavior issues early against Qt 6.11 constraints.

### FILE: `sources/desktop/qtbase/tests/manual/mouseevents/mouseevents.cpp`

- **Purpose**: Minimal interactive app to observe mouse event flow and drag-and-drop behavior via debug logs.
- **Important symbols/classes**:
  - `DraggableLabel : QLabel`
    - Captures press position in `mousePressEvent`.
    - Starts drag in `mouseMoveEvent` once movement exceeds `QApplication::startDragDistance()`.
    - Drag payload: label text (`QMimeData::setText`), drag pixmap from `grab()`, hotspot based on cursor position.
  - `DragDropWidget : QWidget`
    - Drop target and drag source (`setAcceptDrops(true)`).
    - Logs press/move/release/double-click/wheel.
    - On left-button move past threshold, starts drag with fixed test text.
    - Handles `dragEnterEvent`, `dragMoveEvent`, `dragLeaveEvent`, `dropEvent`; accepts text mime drops.
  - `main`
    - Builds `QMainWindow` with `DraggableLabel`, instruction `QLabel`, and `DragDropWidget` in `QVBoxLayout`.
- **Key configuration/behavioral choices**:
  - Uses `Qt::Literals` and `u"... "_s` for `QString` literals.
  - Extensive `qDebug()` tracing for event sequencing.
  - `setMouseTracking(true)` enables move events even without pressed buttons, though drag start in drop area still requires `LeftButton`.
- **Dependencies**:
  - QtCore (`QDebug`, `QMimeData`), QtGui (`QDrag`, mouse events, `QPixmap`), QtWidgets (`QApplication`, `QLabel`, `QMainWindow`, layouts/widgets).
- **Integration role**:
  - Manual diagnostic tool for developers validating event dispatch, gesture thresholds, and DnD acceptance in Qt Widgets stack.
- **Risks / caveats**:
  - `DraggableLabel::mouseMoveEvent` does not check pressed buttons; drag may trigger on plain move after a prior press.
  - `DraggableLabel::mousePressEvent` does not call base implementation, which may skip default QLabel press behavior.
  - No automated assertions; relies on console logs and operator interpretation.
- **Study notes**:
  - Useful for comparing source-vs-target drag initiation paths (`QLabel` vs plain `QWidget`).
  - Demonstrates modern event APIs (`event->position()` in drag/drop events) alongside classic `QPoint` press tracking.

