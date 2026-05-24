# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qspan/CMakeLists.txt

Source group: `group-016078-6784228e6e18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qspan/CMakeLists.txt`

- **Purpose:** Defines the `tst_qspan` auto-test target for Qt Core `QSpan`.
- **Important configuration/symbols:** Uses `qt_internal_add_test(tst_qspan ...)` with source `tst_qspan.cpp`; sets `QTEST_THROW_ON_FAIL` and `QTEST_THROW_ON_SKIP` so test failures/skips throw; `NO_BATCH` is explicitly set (`QTBUG-121815` note).
- **Build-mode behavior:** If not in standalone-test build and not building Qt itself, it bootstraps a minimal CMake project and requires `Qt6BuildInternals` with `STANDALONE_TEST`.
- **Dependencies:** Qt build internals CMake package and Qt test infrastructure macros.
- **Integration role:** Entry point for registering/running this unit test in both in-tree Qt builds and standalone test builds.
- **Risks:** Build behavior depends on top-level flags (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`); wrong mode can fail package discovery.
- **Study notes:** The preprocessor guard in test code (`#error` if `QTEST_THROW_ON_FAIL` missing) is enforced by these `DEFINES`, so this CMake file is functionally required for test compilation.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qspan/tst_qspan.cpp`

- **Purpose:** Comprehensive compile-time and runtime verification of `QSpan` traits, conversions, container interop, slicing behavior, and Qt-container detach semantics.
- **Important symbols/configuration:**  
  - `NotNothrowMovable` plus many `static_assert`s validate that `QSpan` remains nothrow-movable/trivially copyable/destructible regardless of payload move traits.  
  - Conversion `static_assert`s cover fixed/dynamic extents, const-correctness, `std::span` interop (gated by `__cpp_lib_span`/`__cpp_lib_concepts`), and initializer-list construction rules.  
  - Test class `tst_QSpan` with slot-based cases (`fromArray`, `fromStdArray`, `fromStdVector`, `fromQList`, `fromInitList`, detach checks, zero-extent/default-ctor checks).  
  - Helpers: `check_identical`, `check_nonempty_span`, `check_empty_span[_incl_subspans]`, `check_null_span`, `from_container_impl`, `from_variable_size_container_impl`, `as_const_void`.
- **Dependencies:** `QSpan`, `QList`, `QTest`, STL (`array`, `vector`, `algorithm`, optional `span`), and internal `QSpanPrivate::adl_size/adl_data/range_reference_t`; uses `as_bytes`/`as_writable_bytes`.
- **Integration role:** Guards API/ABI expectations for `QSpan` behavior and interop in Qt Core; includes regression checks for specific bugs (comments reference `QTBUG-132133`, `QTBUG-121815` indirectly via build).
- **Risks:**  
  - Heavy compile-time assertion surface can break with compiler/library feature macro differences.  
  - Uses internal `QSpanPrivate` helpers, so internal refactors may require synchronized test updates.  
  - `std::span` assertions are conditional; coverage varies by standard library/compiler capabilities.
- **Study notes:**  
  - Clear distinction between `is_convertible` vs `is_constructible` for fixed-size `std::span` conversions is explicitly tested.  
  - Zero-extent spans are tested to preserve data pointer identity even when empty.  
  - `constQSpansDontDetachQtContainers()` encodes important Qt implicit-sharing behavior expectations: const span view should avoid detaching, mutable span should detach.

