# Research: sources/desktop/qtbase/tests/auto/other/qsharedpointer_and_qwidget/tst_qsharedpointer_and_qwidget.cpp

Source group: `group-016446-93135874a4df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/other/qsharedpointer_and_qwidget/CMakeLists.txt`

**Purpose**
- Declares and wires the `tst_qsharedpointer_and_qwidget` Qt auto-test target.
- Supports both in-tree Qt builds and standalone test builds.

**Important symbols / configuration**
- Guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` enables standalone bootstrap path.
- Standalone path sets `cmake_minimum_required(VERSION 3.16)`, `project(...)`, and `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
- `qt_internal_add_test(...)` registers test source `tst_qsharedpointer_and_qwidget.cpp`.
- Linked modules: `Qt::Gui`, `Qt::Widgets`.

**Dependencies**
- Build-time: CMake, Qt internal CMake API (`qt_internal_add_test`), `Qt6BuildInternals` for standalone mode.
- Runtime/test-time: Qt Widgets/Gui stack (GUI object lifecycle behavior under test).

**Integration role**
- Thin build glue for one focused regression/safety test under `qtbase/tests/auto/other`.
- Ensures this test participates in Qt’s standard auto-test infrastructure with consistent linkage.

**Risks**
- Uses Qt internal CMake function; external consumers cannot reuse this file as a generic CMake recipe.
- Missing linkage or wrong test bootstrap flags would silently exclude/break this test in certain build modes.

**Study notes**
- This file is mostly pattern-based Qt test scaffolding; the meaningful behavior is in the `.cpp`.
- Compare with sibling test `CMakeLists.txt` files to understand common standalone-vs-in-tree test setup conventions.

---

## `sources/desktop/qtbase/tests/auto/other/qsharedpointer_and_qwidget/tst_qsharedpointer_and_qwidget.cpp`

**Purpose**
- Verifies interactions between Qt object lifetime mechanisms for `QWidget` across:
  - `QPointer` (QObject-aware weak tracking),
  - `QSharedPointer` / `QWeakPointer` (reference-counted ownership),
  - QObject parent-child deletion semantics.

**Important symbols / configuration**
- Test class: `tst_QSharedPointer_and_QWidget : QObject` with private slots for scenarios.
- Internal hygiene hook:
  - `QtSharedPointer::internalSafetyCheckCleanCheck()` called from `cleanup()` via `safetyCheck()`.
  - Active only under `#ifdef QT_BUILD_INTERNAL`.
- Test cases:
  - `weak_externalDelete()`: raw delete invalidates `QPointer`.
  - `weak_parentDelete()`: deleting parent invalidates child `QPointer`.
  - `weak_parentDelete_setParent()`: setting parent post-construction still yields correct invalidation.
  - `strong_weak()`: clearing `QSharedPointer` invalidates both `QPointer` and `QWeakPointer`.
  - `strong_sharedptrDelete()`: shared-owned child with raw parent; clearing shared ptr deletes child safely; later parent delete must not crash.
- Entry point: `QTEST_MAIN(...)` and MOC include.

**Dependencies**
- Qt Widgets: `QWidget`, `QPushButton` include (button is unused in this file).
- Qt test framework: `QTest`, `QVERIFY`.
- Smart/guard pointers from QtCore/QtWidgets include graph.

**Integration role**
- Acts as a regression/safety test for mixed ownership patterns common in Qt GUI code.
- Confirms QObject destruction notifications propagate correctly to weak references under multiple deletion paths.

**Risks**
- Mixing `QSharedPointer` ownership with QObject parent ownership can be fragile; test checks one safe path but does not cover all custom-deleter/aliasing cases.
- Relies on internal safety check only in internal builds; some refcount hygiene issues may be less visible in external build configurations.
- Unused `QPushButton` include may indicate stale include hygiene (minor maintenance noise).

**Study notes**
- Key conceptual takeaway: `QPointer` tracks QObject lifetime independent of reference counting; `QWeakPointer` tracks shared ownership lifetime.
- The `strong_sharedptrDelete()` case is the most integration-relevant scenario for avoiding double-delete crashes in parented widget trees.

