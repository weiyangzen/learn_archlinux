# Research: sources/desktop/qtbase/tests/manual/widgets/qgraphicsview/rubberband/rubberbandtest.cpp

Source group: `group-017382-16cda7cb415b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/widgets/qgraphicsview/rubberband/CMakeLists.txt`

**Purpose**
- Declares a Qt manual test executable named `rubberband` for `QGraphicsView` rubber-band behavior.

**Important symbols / configuration**
- `qt_internal_add_manual_test(rubberband ...)`
- Module feature flags: `GUI`
- Sources: `rubberbandtest.cpp`
- Linked libs: `Qt::Gui`, `Qt::Widgets`

**Dependencies**
- Qt internal CMake test infrastructure (`qt_internal_add_manual_test`)
- Widgets/GUI modules at build and runtime

**Integration role**
- CMake-side build definition for the manual test app in QtBase test tree.
- Parallel to the qmake `.pro` file for legacy/alternate build flows.

**Risks / caveats**
- Manual test only; no automated assertions.
- Depends on internal Qt build macros, so not directly portable to external CMake projects.

**Study notes**
- Compare with neighboring manual tests to see standard Qt internal manual-test wiring.
- Useful as minimal example of internal test target declaration for Widgets-based demos.

---

### FILE: `sources/desktop/qtbase/tests/manual/widgets/qgraphicsview/rubberband/rubberband.pro`

**Purpose**
- qmake project file for the same manual `rubberband` test app.

**Important symbols / configuration**
- `TEMPLATE = app`
- `SOURCES = rubberbandtest.cpp`
- `QT += gui widgets # core-private` (comment hints historical/private dependency discussion)

**Dependencies**
- qmake toolchain
- Qt `gui` and `widgets` modules

**Integration role**
- Legacy/compat build path; mirrors CMake target for environments still using qmake.

**Risks / caveats**
- Potential drift from CMake config if one is updated without the other.
- Commented `core-private` may indicate past experimentation; currently not linked.

**Study notes**
- Good file to check when validating cross-build-system consistency in Qt tests.
- Track if both build files are kept in sync during refactors.

---

### FILE: `sources/desktop/qtbase/tests/manual/widgets/qgraphicsview/rubberband/rubberbandtest.cpp`

**Purpose**
- Manual UI test for `QGraphicsView` rubber-band selection, especially behavior while dragging near viewport edges with auto-scrolling and visual feedback.

**Important symbols / configuration**
- `MyGraphicsItem : QGraphicsRectItem`
  - Sets `QGraphicsItem::ItemIsSelectable`
  - Custom `paint()` fills green/red based on `isSelected()`
- `MyGraphicsView : QGraphicsView`
  - `setDragMode(QGraphicsView::RubberBandDrag)`
  - Connects `rubberBandChanged(QRect,QPointF,QPointF)` to `updateRubberbandInfo(...)`
  - Overrides `mouseMoveEvent()` to auto-scroll when cursor goes beyond viewport right/bottom edges
- `updateRubberbandInfo(...)`
  - Formats rubber-band rect and scene points into a `QLabel` via `QDebug`
- `main(...)`
  - Creates `QApplication`, parent widget + vertical layout
  - Adds `MyGraphicsView` and info `QLabel`
  - Scene rect: `5000x5000`
  - Selection mode: `Qt::IntersectsItemBoundingRect`
  - Populates 10,000 items (100x100 grid), each `50x20`, spaced `80`
- Includes generated MOC file: `#include "rubberbandtest.moc"` (needed due to `Q_OBJECT` in cpp)

**Dependencies**
- Qt Widgets stack (`QApplication`, `QGraphicsView`, `QGraphicsScene`, `QLabel`, layouts, scrollbars)
- Qt meta-object system for signal/slot in `MyGraphicsView`

**Integration role**
- Runtime/manual validation surface for selection semantics and viewport scrolling behavior in large scenes.
- Helps developers visually inspect regressions in rubber-band updates, selection painting, and interaction smoothness.

**Risks / caveats**
- Manual-only; no deterministic pass/fail output.
- Uses old string-based `connect` syntax (less compile-time checking than function-pointer syntax).
- Auto-scroll only checks right/bottom overflow; no symmetric left/top behavior.
- Fixed scroll increment (`+10`) may be coarse and frame-rate/input-rate dependent.
- Large item count can mask subtle logic issues behind performance variability across platforms.

**Study notes**
- Good candidate to modernize connect syntax for safer refactoring.
- If converting to automated coverage, key hooks are `rubberBandChanged`, selected item set, and scroll bar deltas.
- The test emphasizes interaction under scale (10k items), not rendering fidelity or exact geometry assertions.

