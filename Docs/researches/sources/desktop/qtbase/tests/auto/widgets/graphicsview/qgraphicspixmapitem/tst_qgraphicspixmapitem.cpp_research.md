# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicspixmapitem/tst_qgraphicspixmapitem.cpp

Source group: `group-016726-d60daa4a8399`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicspixmapitem/.gitignore`

- **Purpose**: Ignores the built test executable `tst_qgraphicspixmapitem` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qgraphicspixmapitem`.
- **Dependencies**: Depends on local build producing that binary name.
- **Integration role**: Keeps generated test artifacts out of source control for this specific auto-test.
- **Risks**: If build output name changes, stale artifacts may stop being ignored.
- **Study notes**: Typical per-test `.gitignore` pattern in Qt test trees.

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicspixmapitem/CMakeLists.txt`

- **Purpose**: Defines and wires the `tst_qgraphicspixmapitem` unit test target.
- **Important symbols/config**:
  - Standalone gate: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Standalone setup: `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
  - Test declaration: `qt_internal_add_test(tst_qgraphicspixmapitem ...)`.
  - Source: `tst_qgraphicspixmapitem.cpp`.
  - Linked libs: `Qt::Gui`, `Qt::Widgets`.
- **Dependencies**: Qt test infrastructure (`qt_internal_add_test`), Qt GUI/Widgets modules, CMake >= 3.16 for standalone mode.
- **Integration role**: Registers this test in QtBase’s auto-test pipeline; also supports running as an isolated standalone test project.
- **Risks**: Internal helper usage (`qt_internal_add_test`) is tied to Qt build internals; less portable outside Qt’s own build setup.
- **Study notes**: Useful example of dual-mode test CMake (in-tree vs standalone).

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicspixmapitem/tst_qgraphicspixmapitem.cpp`

- **Purpose**: Auto-tests `QGraphicsPixmapItem` API behavior (defaults, setters/getters, geometry/shape queries, obscuring, and extension hooks).
- **Important symbols/config**:
  - Test class: `tst_QGraphicsPixmapItem` with QtTest data-driven slots (`*_data` + test methods).
  - Helper subclass: `SubQGraphicsPixmapItem` exposes protected `extension`, `setExtension`, `supportsExtension`.
  - Meta-type registrations: `Q_DECLARE_METATYPE(QPainterPath)`, `QGraphicsPixmapItem::ShapeMode`, `Qt::TransformationMode`, custom `Extension`.
  - Entry point: `QTEST_MAIN(tst_QGraphicsPixmapItem)`.
- **Dependencies**:
  - QtTest (`QTest`, `QCOMPARE`, `QFETCH`, row-driven datasets).
  - Graphics/View types: `QGraphicsPixmapItem`, `QGraphicsScene`, `QGraphicsItem`, `QPainterPath`, `QPixmap`.
- **Integration role**:
  - Verifies baseline contract of `QGraphicsPixmapItem` in Qt Widgets test suite.
  - Guards regressions in geometry (`boundingRect`, `contains`), visibility interaction (`isObscuredBy` with z-order), and property APIs (`shapeMode`, `transformationMode`, `offset`, `pixmap`).
- **Risks / gaps**:
  - Several tests are intentionally shallow/placeholders (`opaqueArea`, `shape` non-null behavior not deeply asserted).
  - `contains`/`isObscuredBy` correctness is sensitive to pixmap alpha initialization; mitigated by explicit `pixmap.fill()`.
  - `opaqueArea()` test fetches `pixmap` but constructs default item; this only validates null/default behavior.
  - Extension tests only check default no-op behavior (`UserExtension` unsupported).
- **Study notes**:
  - Key nuance: default `ShapeMode` (`MaskShape`) + platform-dependent pixmap format can cause nondeterminism without filling pixels.
  - `isObscuredBy` scenario centers items via negative half-size offsets and uses `zValue` to model front/back overlap.
  - Good reference for exposing protected Qt API methods via thin test subclass wrappers.

