# Research: sources/desktop/qtbase/tests/manual/qgraphicsitem/qgraphicsitem.pro

Source group: `group-017232-f25d8b25c97f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qgraphicsitem/CMakeLists.txt`

- **Purpose**: Declares a Qt manual test binary named `qgraphicsitem`.
- **Important symbols/configuration**:
  - `qt_internal_add_manual_test(qgraphicsitem ...)`
  - Module requirement: `GUI`
  - Source: `main.cpp`
  - Link targets: `Qt::Gui`, `Qt::Widgets`
- **Dependencies**: Qt internal CMake test macro + Qt GUI/Widgets libraries.
- **Integration role**: Integrates this manual test into Qt’s CMake-based test build; marks it as a *manual* test (not automated pass/fail by default).
- **Risks / caveats**:
  - Manual test implies behavior verification depends on human observation.
  - Uses internal Qt CMake API (`qt_internal_*`), so it is tied to Qt’s own build system conventions.
- **Study notes**:
  - Compare with `.pro` file to see legacy qmake support for same test.
  - Useful entry point for understanding how Qt wires manual graphics tests in CMake.

---

### `sources/desktop/qtbase/tests/manual/qgraphicsitem/main.cpp`

- **Purpose**: Visual/manual validation of `QGraphicsItem` visibility behavior with clipping/content flags in a `QGraphicsScene`.
- **Important symbols/configuration**:
  - `MyObject : QObject` with `startTimer(500)` and `timerEvent(...)` toggling visibility of a target item.
  - Parent rectangle (`rect`) flags:
    - `QGraphicsItem::ItemHasNoContents`
    - `QGraphicsItem::ItemClipsChildrenToShape`
  - Child rectangle (`childRect`) is parented to `rect`.
  - Manual assertion via dialog: red rectangle should flash on/off.
- **Dependencies**:
  - Qt Widgets stack: `QApplication`, `QGraphicsView`, `QGraphicsScene`, `QGraphicsItem`, `QMessageBox`.
- **Integration role**:
  - Serves as an interactive reproduction/check for rendering/visibility semantics in Graphics View framework.
  - Likely used during development/debugging rather than CI automation.
- **Risks / caveats**:
  - No automated assertions; correctness is subjective/visual.
  - Timer-based flashing may vary with event loop load/system performance.
  - Raw pointer member `itemToToggle` assumes lifetime validity; safe here because scene/view live through app lifetime.
- **Study notes**:
  - Key behavior to inspect: interaction of parent item with `ItemHasNoContents` + `ItemClipsChildrenToShape` while toggling parent visibility.
  - Good minimal example for experimenting with parent-child visibility propagation in `QGraphicsItem`.

---

### `sources/desktop/qtbase/tests/manual/qgraphicsitem/qgraphicsitem.pro`

- **Purpose**: qmake project definition for the same manual test.
- **Important symbols/configuration**:
  - `QT += widgets`
  - `SOURCES += main.cpp`
- **Dependencies**: Qt Widgets module via qmake.
- **Integration role**:
  - Provides legacy/non-CMake build path for the manual test.
  - Mirrors the CMake target at a minimal level.
- **Risks / caveats**:
  - Potential drift between `.pro` and `CMakeLists.txt` if one is updated without the other.
- **Study notes**:
  - Confirms test portability across Qt build systems; useful when examining historical or mixed build workflows.

