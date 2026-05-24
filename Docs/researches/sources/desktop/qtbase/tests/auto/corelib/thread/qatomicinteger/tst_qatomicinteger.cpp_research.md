# Research: sources/desktop/qtbase/tests/auto/corelib/thread/qatomicinteger/tst_qatomicinteger.cpp

Source group: `group-016006-0713b0cac381`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/thread/qatomicinteger/CMakeLists.txt`

- **Purpose:** Generates a matrix of `QAtomicInteger` auto-tests, one test target per integer type, all reusing the same source (`tst_qatomicinteger.cpp`) with per-target preprocessor defines.
- **Key configuration/symbols:**
  - Standalone test bootstrap path:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `types` list drives coverage: `char`, fixed-width char types, signed/unsigned integral types, Qt pointer-sized and 64-bit aliases.
  - Per-target defines:
    - `QATOMIC_TEST_TYPE=<type>` selects the tested template argument.
    - `tst_QAtomicIntegerXX=tst_QAtomicInteger_<type>` renames the QObject test class per target to avoid symbol collisions.
- **Dependencies:** Qt internal CMake API (`qt_internal_add_test`), Qt6 build internals package when building standalone.
- **Integration role:** This file is the parameterization layer that turns one test implementation into many architecture/type-specific validation binaries.
- **Risks/notes:**
  - Type list must stay consistent with platform support expectations in source; drift can cause frequent skips/failures.
  - Relies on macro-based class renaming; if renamed symbols diverge from source expectations, moc/test main wiring breaks.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/thread/qatomicinteger/tst_qatomicinteger.cpp`

- **Purpose:** Validates `QAtomicInteger<T>` API behavior across many integral `T` instantiations and memory-order variants (Relaxed/Acquire/Release/Ordered), including operators and compare-exchange forms.
- **Important symbols/configuration:**
  - Compile-time support guards:
    - Hard errors for missing `Q_ATOMIC_INT8/16/32_IS_SUPPORTED`; 64-bit required on 64-bit pointers.
  - Type support map macros:
    - `TYPE_SUPPORTED_<type>` and `QATOMIC_TYPE_SUPPORTED(...)` gate unsupported type runs.
    - Unsupported configured type falls back to `TEST_TYPE=int` plus `QATOMIC_TEST_NOT_SUPPORTED`; `initTestCase()` then `QSKIP(...)`.
  - Type machinery:
    - `using U = std::make_unsigned_t<T>` for overflow-safe non-atomic arithmetic in expectations.
    - `LargeInt` selected via `LargeIntTemplate<TypeIsUnsigned>` to hold test values safely.
- **Dependencies:** Qt Test (`QTest`, `QCOMPARE`, `QVERIFY`, `QFETCH`, data-driven rows), `QAtomicInt`/`QAtomicInteger`, C++ type traits and limits, C integer limit macros.
- **Integration role:** Core behavioral conformance test for Qt Core threading atomics; likely catches backend/compiler/architecture regressions in atomic ops and semantics.
- **Risk areas:**
  - **Single-threaded validation only:** confirms return values/state transitions, not inter-thread ordering effects under contention.
  - **Coverage bias:** memory-order APIs are exercised functionally but without synchronization scenarios that would expose weak-order bugs.
  - **Macro/type coupling:** correctness depends on CMake-provided `QATOMIC_TEST_TYPE` and class rename define; misconfiguration could silently skip intended type coverage.
- **Study notes:**
  - `static_checks()` intentionally mixes runtime no-op calls and compile-time template instantiation of wait-free trait values.
  - `addData()` is careful to add boundary rows conditionally using `numeric_limits<T>` and signedness checks.
  - Arithmetic tests explicitly avoid UB in expectation code by using unsigned conversions, while relying on atomics’ defined two’s-complement wrap behavior.

