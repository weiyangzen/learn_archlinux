# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qarraydata/tst_qarraydata.cpp

Source group: `group-016039-e17a46beeec6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qarraydata/CMakeLists.txt`

- **Purpose**: Defines the `tst_qarraydata` auto-test target in QtBase, with support for both in-tree Qt builds and standalone test builds.
- **Important symbols/configuration**:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`: bootstrap path for standalone execution.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`: pulls Qt test infra in standalone mode.
  - `qt_internal_add_test(tst_qarraydata ...)`: registers the test; enables `EXCEPTIONS`; sources are `simplevector.h` and `tst_qarraydata.cpp`.
- **Dependencies**:
  - CMake >= 3.16 (only in standalone path).
  - Qt6 build internals + Qt test macros.
- **Integration role**:
  - Build-system entrypoint wiring this test into Qt’s test suite.
  - Ensures exception-related test cases are compiled when exception support exists.
- **Risks**:
  - Behavior depends on build flags (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`), so misconfigured CI can skip intended setup path.
- **Study notes**:
  - This file is orchestration only; core behavior is in `simplevector.h` + `tst_qarraydata.cpp`.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qarraydata/simplevector.h`

- **Purpose**: Minimal vector-like test helper built directly on `QArrayDataPointer<T>`/`QTypedArrayData<T>` to exercise low-level Qt array storage semantics (detach, reserve, insert/erase, shared/raw-data cases).
- **Important symbols/configuration**:
  - `SimpleVector<T>`: wrapper exposing STL-like API with Qt storage backend.
  - Core backend aliases: `Data = QTypedArrayData<T>`, `DataPointer = QArrayDataPointer<T>`.
  - Mutating ops: `reserve`, `resize`, `append`, `prepend`, `insert`, `erase`, `clear`, `detach`.
  - Sharing/null/static probes: `isNull`, `isStatic`, `isShared`, `isSharedWith`.
  - Raw-data constructor path: `fromRawData(...)`.
  - Self-range protection in `insert`: uses `QtPrivate::q_points_into_range` + `QVarLengthArray` copy.
- **Dependencies**:
  - QtCore internals: `qarraydata.h`, `qarraydatapointer.h`, `qvarlengtharray.h`.
  - `<algorithm>` and comparison helpers.
- **Integration role**:
  - Serves as deterministic harness type for `tst_qarraydata.cpp` so tests target QArray internals without full container abstraction noise (`QList`, etc.).
- **Risks**:
  - It is a test utility, not production container; semantics intentionally mirror internals and may rely on Qt-private behavior.
  - Detach-on-non-const-access means iterator/reference stability differs from some STL expectations.
  - Negative-position insert rules (`position += size + 1`) are custom and easy to misuse outside tests.
- **Study notes**:
  - Good map of Qt COW behavior: const access keeps sharing; mutation detaches.
  - `reserve` and `resize` show how `CapacityReserved` and `detachCapacity()` affect allocation strategy.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qarraydata/tst_qarraydata.cpp`

- **Purpose**: Comprehensive regression and behavior test suite for `QArrayData`, `QTypedArrayData`, and `QArrayDataPointer` covering allocation, alignment, growth, detach/share semantics, relocation, self-referential operations, literals, move behavior, and exception safety.
- **Important symbols/configuration**:
  - Test class: `tst_QArrayData` (`Q_OBJECT`, many `private slots`).
  - Macro `RUN_TEST_FUNC(...)`: wraps helper lambdas/functions and forces explicit `QFAIL` context on failure.
  - Fixture/helper types:
    - `Deallocator`: RAII cleanup of allocated `QArrayData*`.
    - `CountedObject` + `LeakChecker`: lifecycle/copy/assignment tracking and leak checks.
    - `ResetOnDtor`: destructor-side mutation check for raw-data scenarios.
    - `MyMovableQString` / `MyComplexQString`: relocatable vs non-relocatable move behavior.
    - `ThrowingType` + `ThrowingTypeWatcher`: exception-path relocate/destroy correctness.
  - Data-driven tests via `QTest::addColumn/newRow/QFETCH`, including growth direction (`GrowsAtEnd` / `GrowsAtBeginning`).
  - Conditional exception tests guarded by `#ifndef QT_NO_EXCEPTIONS`.
- **Dependencies**:
  - Qt Test framework (`QTest`, QCOMPARE/QVERIFY/QSKIP/etc.).
  - QtCore internals (`qarraydata.h`, `QArrayDataPointer`, `QTypedArrayData`).
  - STL utilities: `array`, `vector`, `tuple`, `set`, `memory`, `stdexcept`, algorithms.
- **Integration role**:
  - Acts as guardrail suite for low-level storage primitives that underpin Qt containers.
  - Validates both API contracts and tricky internal invariants (capacity/free-space accounting, overlap-safe appends/inserts, detach behavior, exception cleanup).
- **Risks**:
  - Some checks are implementation-sensitive (growth heuristics/allocation counts, moved-from details), so refactors may trigger fragile failures.
  - Disabled/commented assertions indicate historical ambiguity in copy-assignment side effects during insert/rotate paths.
  - Exception tests assume specific destruction counts per relocation path; allocator/move algorithm changes can require expectation updates.
- **Study notes**:
  - Read in this order for fastest understanding:
    1. `simpleVector`, `simpleVectorReserve` (COW + reserve semantics),
    2. `allocate/reallocate/alignment/typedData` (memory model),
    3. `arrayOps*` (bulk operation semantics across trivial/complex/non-relocatable types),
    4. `dataPointerAllocate`, `selfEmplace*`, `relocateWithExceptions` (edge cases).
  - The suite is effectively executable documentation for Qt array storage invariants.

