# Research: sources/desktop/qtbase/tests/auto/corelib/global/qcheckedint/tst_qcheckedint.cpp

Source group: `group-015075-ad619923f2a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qcheckedint/CMakeLists.txt`
- **Purpose**: Declares and wires the `tst_qcheckedint` auto-test target in QtBase.
- **Key configuration**:
  - Conditional standalone bootstrap:
    - If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets `cmake_minimum_required(3.16)`, creates a local `project(tst_qcheckedint)`, and imports `Qt6BuildInternals` with `STANDALONE_TEST`.
  - Main test registration via `qt_internal_add_test(tst_qcheckedint SOURCES tst_qcheckedint.cpp)`.
- **Dependencies**:
  - CMake 3.16+ (standalone path).
  - Qt internal build infra (`Qt6BuildInternals`, `qt_internal_add_test`).
- **Integration role**:
  - Connects this test into Qt’s automated CoreLib/global test suite, while still allowing out-of-tree standalone execution.
- **Risks / notes**:
  - Uses Qt-internal CMake APIs; external consumers should not treat this as stable public build logic.
  - Build behavior differs slightly between in-tree and standalone modes.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qcheckedint/tst_qcheckedint.cpp`
- **Purpose**: Verifies runtime and compile-time behavior of `QtPrivate::QCheckedIntegers::QCheckedInt` for safe integer arithmetic and overflow/error detection.
- **Important symbols**:
  - `tst_QCheckedInt` test object with slots: `init`, `unary`, `addition`, `subtraction`, `multiplication`, `division`.
  - Global flag: `static bool checkedIntErrorDetected`.
  - `TestPolicy::check(bool ok, ...)`: flips global flag on failure instead of aborting; `qFatal` if flag wasn’t reset correctly between checks.
  - `using CheckedInt = ...QCheckedInt<int, SafeCheckImpl<int>, TestPolicy>;` custom policy-injected checked int.
  - `QScopedValueRollback rb(checkedIntErrorDetected);` ensures flag restoration at scope exit.
  - Compile-time helper: `checkedIntTypeProperties<T>()` with `static_assert` on layout/trivial traits and constexpr arithmetic.
- **Behavior covered**:
  - Unary ops (`++`, `--`, unary `+/-`) including `INT_MAX`/`INT_MIN` boundaries.
  - `+=`, `-=`, `*=`, `/=` and binary forms with normal and overflow/error paths.
  - Division error on `/ 0`.
  - Compile-time properties for `int`, `long`, `long long`.
- **Dependencies**:
  - `QTest` framework and `QTEST_APPLESS_MAIN`.
  - Internal/private header: `QtCore/qcheckedint_impl.h`.
  - `QtCore/qscopedvaluerollback.h`, `<climits>`, `<type_traits>`.
- **Integration role**:
  - Serves as regression/contract tests for Qt internal checked-integer machinery used in CoreLib safety-critical arithmetic paths.
- **Risks / gaps**:
  - Uses internal/private API (`qcheckedint_impl.h`), so semantics may change with internal refactors.
  - Global mutable flag is process-local and not thread-safe (acceptable for this single-threaded test style).
  - Post-failure value state is mostly not asserted; tests focus on error detection rather than object recovery guarantees.
  - Compile-time block skipped for some compilers (`MSVC <= 1952`, `GHS`), reducing constexpr coverage there.
- **Study notes**:
  - This test demonstrates policy-based error handling for checked arithmetic (non-throwing, signal via callback/policy).
  - Good place to inspect expected overflow boundaries and which operations are intended to trap versus pass.

