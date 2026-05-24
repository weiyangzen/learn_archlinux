# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qvarlengtharray/tst_qvarlengtharray.cpp

Source group: `group-016084-5dbf2429b95d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/tools/qvarlengtharray/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qvarlengtharray` in this test directory.
- **Important symbols/config**: Single entry `tst_qvarlengtharray`.
- **Dependencies**: None.
- **Integration role**: Keeps generated binary artifacts out of source control for the `QVarLengthArray` autotest.
- **Risks**: Minimal; if build output name changes, stale binaries could stop being ignored.
- **Study notes**: Confirms this folder is intended to build a standalone test binary with that exact name.

### `sources/desktop/qtbase/tests/auto/corelib/tools/qvarlengtharray/CMakeLists.txt`
- **Purpose**: Defines build logic for the `tst_qvarlengtharray` Qt autotest.
- **Important symbols/config**:
  - Conditional standalone setup when not building as part of full Qt (`QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`).
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qvarlengtharray SOURCES tst_qvarlengtharray.cpp)`.
- **Dependencies**:
  - CMake >= 3.16 (in standalone path).
  - Qt internal CMake APIs (`qt_internal_add_test`), `Qt6BuildInternals`.
- **Integration role**: Hooks this test into Qt’s test infrastructure (both in-tree and standalone modes).
- **Risks**:
  - Relies on internal Qt build macros/components; external consumers cannot treat this as generic CMake.
- **Study notes**: Very standard Qt autotest scaffold; all behavior lives in the single `.cpp` source.

### `sources/desktop/qtbase/tests/auto/corelib/tools/qvarlengtharray/tst_qvarlengtharray.cpp`
- **Purpose**: Comprehensive regression + behavior test suite for `QVarLengthArray` across value categories (primitive/movable/complex/non-copyable), memory transitions (stack prealloc ↔ heap), iterator semantics, and API surface.
- **Important symbols/config**:
  - Test class: `tst_QVarLengthArray` with many `private slots`.
  - Lifecycle/move instrumentation types:
    - `Tracker`, `ValueTracker<T>` for destruction/move-count sanity.
    - `MyBase`, `MyPrimitive`, `MyMovable`, `MyComplex` + static counters for relocation/copy/move correctness.
    - `Q_DECLARE_TYPEINFO(..., Q_PRIMITIVE_TYPE / Q_RELOCATABLE_TYPE / Q_COMPLEX_TYPE)` drives type-trait-dependent expectations.
  - Data-driven test: `insert_data()` + `insert()`.
  - Exception-safety test gated by `#ifdef QT_NO_EXCEPTIONS`.
  - Deprecated API coverage for `prepend()` under `QT_DEPRECATED_SINCE(6, 3)`.
  - Regression markers: comments referencing prior bugs (including `QTBUG-109745`, `QTBUG-110412`).
  - Entry point: `QTEST_APPLESS_MAIN(tst_QVarLengthArray)`.
- **Dependencies**:
  - QtTest (`QCOMPARE`, `QVERIFY`, `QFETCH`, etc.).
  - QtCore containers/types (`QVarLengthArray`, `QString`, `QVariant`), scope helpers (`qScopeGuard`, `QScopedValueRollback`), type info/meta type.
  - C++ stdlib (`std::move`, `std::vector`, `std::unique_ptr`, algorithms, iterators).
- **Integration role**:
  - Acts as a guardrail for container correctness in Qt Core.
  - Validates ABI/behavior-sensitive details: capacity behavior, relocation semantics, strong exception safety, iterator validity patterns, initializer-list/CTAD ergonomics, and move-only compatibility.
- **Risks / fragile areas**:
  - Some assertions are implementation-sensitive (e.g., default prealloc capacity `256`, exact count/move expectations); internal refactors may require test updates.
  - Tests around type traits and move/copy counters are subtle; changes in move strategy can break expectations without functional regressions.
  - Deprecated-path coverage may age out when old APIs are removed.
- **Study notes**:
  - Good map of `QVarLengthArray` guarantees: stack preallocation, `reserve/squeeze` behavior, insert/erase/remove family, and move semantics.
  - `reallocTest<T>()` is the key deep-dive: it encodes expected behavior differences for primitive vs relocatable vs complex types during reallocation and copying.
  - `copesWithCopyabilityOfMoveOnlyVector()` documents an important template edge case: nominally copyable container types that are effectively non-copyable depending on contained move-only type.

