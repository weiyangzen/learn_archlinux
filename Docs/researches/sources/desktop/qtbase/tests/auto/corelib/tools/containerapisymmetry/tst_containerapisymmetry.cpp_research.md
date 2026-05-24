# Research: sources/desktop/qtbase/tests/auto/corelib/tools/containerapisymmetry/tst_containerapisymmetry.cpp

Source group: `group-016037-150e87d83110`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/containerapisymmetry/.gitignore`

- **Purpose**: Ignores the built test binary `tst_containerapisymmetry`.
- **Important symbols/config**: Single ignore entry `tst_containerapisymmetry`.
- **Dependencies**: None (Git metadata behavior only).
- **Integration role**: Keeps build artifacts from polluting source control in this test directory.
- **Risks**: Minimal; if binary naming changes, stale artifacts may no longer be ignored.
- **Study notes**: Confirms this directory is expected to produce a standalone test executable with that exact name.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/containerapisymmetry/CMakeLists.txt`

- **Purpose**: Defines the Qt autotest target for container API symmetry checks.
- **Important symbols/config**:
  - Standalone fallback path gated by `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_containerapisymmetry ...)`.
  - Source: `tst_containerapisymmetry.cpp`.
  - Link dependency: `Qt::TestPrivate`.
- **Dependencies**: CMake (min 3.16 in standalone mode), Qt build internals, Qt test private APIs.
- **Integration role**: Registers this directory’s test into Qt’s internal test harness and supports both in-tree and standalone test builds.
- **Risks**: Uses private test library (`Qt::TestPrivate`), so internals/API shifts may break builds across Qt refactors.
- **Study notes**: Very thin target wrapper; essentially all behavior is in the `.cpp` test source.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/containerapisymmetry/tst_containerapisymmetry.cpp`

- **Purpose**: Large conformance/symmetry test suite comparing Qt container APIs/semantics against STL-like expectations across construction, mutation, erasure, comparison, and associative operations.
- **Important symbols/config**:
  - Test class: `tst_ContainerApiSymmetry` with many `private Q_SLOTS` cases.
  - Lifecycle leak guard: `init()` / `cleanup()` snapshot and verify `Movable::instanceCount` and `Complex::instanceCount`.
  - Custom value types:
    - `Movable` (`Q_RELOCATABLE_TYPE`) and `Complex` for copy/move/lifetime behavior.
    - `DuplicateStrategyTestType` with `i` (equality key) and `j` (instance identity) for duplicate-insertion semantics.
    - `LessOnly` for ordering without `<=>`.
  - Duplicate strategy traits:
    - Marker types `ContainerAcceptsDuplicateValues`, `ContainerRejectsDuplicateValues`, `ContainerOverwritesDuplicateValues`.
    - `ContainerDuplicatedValuesStrategy<...>` specializations for STL + Qt containers.
  - Core template test helpers:
    - `ranged_ctor_non_associative_impl`, `ranged_ctor_associative_impl`.
    - `resize_impl`, `assign_impl`, `front_back_impl`.
    - `erase_impl`, `erase_if_impl`, `erase_if_associative_impl`.
    - `member_erase_impl`, `member_erase_associative_impl`, `member_erase_set_impl`.
    - `keyValueRange_impl` (including ranges/view checks when available).
    - `opEqNaN_impl`, `try_emplace_impl`, `insert_or_assign_impl`.
    - `comparisonTest_impl` using `QTestPrivate::testAllComparisonOperatorsCompile` and `QT_TEST_ALL_COMPARISON_OPS`.
  - Compatibility guards:
    - `#ifdef __cpp_lib_ranges` and stronger gate `__cpp_lib_ranges > 202110L`.
    - `#ifdef __GLIBCXX__` workaround for GCC bug 83981 in `wrap_resize`.
    - C++17 vs C++20 behavior notes for partial ordering and object lifetime.
  - Qt test entry: `QTEST_APPLESS_MAIN(tst_ContainerApiSymmetry)`.
- **Dependencies**:
  - Qt Core/Test types: `QList`, `QSet`, `QMap`, `QHash`, `QVarLengthArray`, `QString`, `QByteArray`, `QDateTime`, `QTimeZone`, `QTest`, `QDebug`.
  - Qt private helper: `qcomparisontesthelper_p.h`.
  - STL containers/algorithms/iterators/ranges.
  - `q20vector.h` shim for `q20::erase` / `q20::erase_if`.
- **Integration role**:
  - Acts as regression coverage for Qt container API parity and well-defined differences versus STL behavior.
  - Validates overload sets and return types expected by modern C++ generic code (iterators, `assign`, `erase`, key/value range iteration, comparison categories).
  - Guards behavior across language standard/library variations.
- **Risks**:
  - Heavy templated matrix may hide failures behind compiler/STL feature variability.
  - Some expectations explicitly depend on standards defect resolutions (e.g., LWG 2844) and may differ on older standard libraries.
  - Conditional branches for C++17/C++20 and ranges can leave untested paths per toolchain.
  - Uses private Qt test internals; susceptible to internal API churn.
- **Study notes**:
  - This file is best read as reusable behavioral “spec blocks” via helper templates, then mapped to slot instantiations.
  - Duplicate-handling and associative insertion semantics are intentionally nuanced; comments describe where Qt and STL are expected to diverge.
  - `keyValueRange_impl` is a high-value area for modern range/view semantics and mutability guarantees.


