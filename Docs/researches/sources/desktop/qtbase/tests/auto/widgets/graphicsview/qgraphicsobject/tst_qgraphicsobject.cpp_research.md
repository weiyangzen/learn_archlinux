# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsobject/tst_qgraphicsobject.cpp

Source group: `group-016725-f9988496d990`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsobject/CMakeLists.txt`

- **Purpose:** Defines the `tst_qgraphicsobject` auto-test target for Qt Widgets/Graphics View behavior around `QGraphicsObject`.
- **Important configuration/symbols:**
  - Conditional bootstrap block for standalone test builds:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qgraphicsobject ...)` registers one source file: `tst_qgraphicsobject.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::Widgets`.
- **Dependencies:** Uses Qt internal test infrastructure plus private Core API via `Qt::CorePrivate` (not just public Qt modules).
- **Integration role:** Build-system entry point that wires this test into Qt’s internal test suite and also supports standalone invocation.
- **Risks:** Reliance on internal build macros/components (`Qt6BuildInternals`, `qt_internal_add_test`) and private module linkage can break with internal refactors.
- **Study notes:** Track this file when test discoverability/build failures occur; most runtime semantics are in the `.cpp`, but this file controls whether the test is even built.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsobject/tst_qgraphicsobject.cpp`

- **Purpose:** Verifies `QGraphicsObject` property-change signaling and deletion-state behavior, especially that signals emit only on actual value changes.
- **Important symbols/tests:**
  - `tst_QGraphicsObject` test class with slots: `pos`, `x`, `y`, `z`, `opacity`, `enabled`, `visible`, `deleted`.
  - `MyGraphicsObject`: minimal concrete `QGraphicsObject` (empty `boundingRect`/`paint`) used for property tests.
  - `QSignalSpy` checks emitted counts for `xChanged`, `yChanged`, `zChanged`, `opacityChanged`, `enabledChanged`, `visibleChanged`.
  - Property API coverage via `setProperty(...)`/`property(...)` for `"pos"`, `"x"`, `"y"`, `"z"`, `"opacity"`, `"enabled"`, `"visible"`.
  - `DeleteTester`: destructor inspects `QObjectPrivate::get(...)->wasDeleted` (private API) for self and parent object.
  - `deleted()` test: deletes parent item and validates child/parent deletion flags during destruction ordering.
- **Dependencies:** `QTest`, `QSignalSpy`, Graphics View classes, and private header `private/qobject_p.h`.
- **Integration role:** Regression guard for QObject/GraphicsItem bridge semantics (`QGraphicsObject`) in Qt Widgets; catches API behavior drift in signal emission and object teardown internals.
- **Risks:**
  - Uses private internals (`QObjectPrivate::wasDeleted`), making test sensitive to internal implementation changes.
  - Signal-count assertions assume current emission policy and immediate/synchronous behavior.
  - Focuses on object-level properties; does not validate scene/view rendering/event-path interactions.
- **Study notes:**
  - This is a canonical reference for expected “emit only on change” semantics in `QGraphicsObject`.
  - The deletion test documents subtle lifetime expectations for parent/child graphics objects during cascading delete.

