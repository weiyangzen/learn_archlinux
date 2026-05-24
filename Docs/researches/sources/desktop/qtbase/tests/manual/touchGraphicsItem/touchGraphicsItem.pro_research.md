# Research: sources/desktop/qtbase/tests/manual/touchGraphicsItem/touchGraphicsItem.pro

Source group: `group-017333-9b3ba79fa685`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/touchGraphicsItem/CMakeLists.txt`

**Purpose**
- Defines the manual test executable `touchGraphicsItem` in Qt’s CMake build flow.

**Important Symbols / Configuration**
- `qt_internal_add_manual_test(touchGraphicsItem ...)`: registers this as a manual (non-autotest) target.
- `GUI`: marks it as a GUI test app.
- `SOURCES main.cpp`: single-source test.
- `LIBRARIES Qt::Gui Qt::Widgets`: links core GUI + widgets stack.
- `INCLUDE_DIRECTORIES .`: local include path (not heavily used here).

**Dependencies**
- Qt internal CMake API (`qt_internal_add_manual_test`).
- Qt modules: Gui, Widgets.

**Integration Role**
- CMake-side entry point for building/running this manual touch visualization tool in qtbase test suites.

**Risks**
- Uses Qt internal macro; portability outside Qt’s own superbuild is limited.
- No explicit platform guards despite touch feature dependence.

**Study Notes**
- Compare with `.pro` file to see dual build-system support (CMake + qmake) for the same manual test.
- Useful as a minimal pattern for adding manual GUI tests in qtbase.

---

## `sources/desktop/qtbase/tests/manual/touchGraphicsItem/main.cpp`

**Purpose**
- Manual interactive app to visualize touch contact patches in a `QGraphicsView`/`QGraphicsScene` setup and inspect device capabilities.

**Important Symbols / Behavior**
- `class TouchableItem : public QGraphicsRectItem`
- `setAcceptTouchEvents(true)`: item-level touch acceptance.
- `sceneEvent(QEvent *e)` override:
- Handles `TouchBegin/TouchUpdate/TouchEnd`.
- Iterates `QTouchEvent::points()`.
- Uses `QEventPoint::ellipseDiameters()` to draw blue ellipse for patch; optional red outer ellipse when area is available.
- Falls back to `5x5` ellipse when diameters are null.
- Calls `te->accept(); return true;` for handled touch events.
- UI setup:
- `view->viewport()->setAttribute(Qt::WA_AcceptTouchEvents)` enables viewport touch reception.
- Enumerates `QInputDevice::devices()`, prints type/capabilities (`Position`, `Area`, `Pressure`, etc.) into labels + debug log.
- Menu actions:
- `Clear`: deletes child graphics items (`qDeleteAll(touchableItem->childItems())`).
- `Ignore transformations`: scales view and sets `ItemIgnoresTransformations` on touch item.
- `Quit`: standard quit shortcut.

**Dependencies**
- Qt Widgets module (`QApplication`, `QMainWindow`, `QGraphicsView`, `QMenu`, actions, layouts, labels).
- Qt input/touch abstractions (`QInputDevice`, `QPointingDevice`, `QTouchEvent`, `QEventPoint`).
- Qt GUI painting primitives (`QBrush`, `QPen`).

**Integration Role**
- Runtime/manual validation tool for touch event delivery and reported touch area geometry in Graphics View.
- Helps verify device capability reporting and transformation-related behavior.

**Risks / Limitations**
- Continuous touch updates create many `QGraphicsEllipseItem`s; can grow large until cleared.
- Accepts touch events unconditionally in handled cases; may mask propagation behavior testing.
- No automated assertions; correctness is human-observed.
- Casting assumes touch-event types map correctly before `static_cast<QTouchEvent*>` (safe under current type switch).

**Study Notes**
- Good reference for touch handling at both viewport and graphics-item levels.
- `ellipseDiameters()` visualization is key for testing contact patch support (`Area` capability).
- `ItemIgnoresTransformations` action is useful to observe scene/view transform interactions with touch rendering.

---

## `sources/desktop/qtbase/tests/manual/touchGraphicsItem/touchGraphicsItem.pro`

**Purpose**
- qmake project file for building the same manual test app.

**Important Symbols / Configuration**
- `QT += widgets`: pulls widget stack (and implied GUI/core deps).
- `TEMPLATE = app`: build an executable.
- `TARGET = touchGraphicsItem`: output name.
- `SOURCES += main.cpp`: single source unit.
- `INCLUDEPATH += .`: local include path.

**Dependencies**
- qmake-based Qt build environment.
- Qt Widgets module.

**Integration Role**
- Legacy/parallel build definition to support qmake workflows alongside CMake in qtbase manual tests.

**Risks**
- Potential config drift with CMake definition over time (module/link differences, flags).
- qmake path may be less maintained in newer Qt-centric CMake workflows.

**Study Notes**
- Direct one-to-one mapping with `CMakeLists.txt`; useful for understanding cross-build-system parity in Qt test assets.

