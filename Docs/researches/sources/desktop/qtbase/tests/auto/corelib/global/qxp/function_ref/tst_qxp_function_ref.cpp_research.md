# Research: sources/desktop/qtbase/tests/auto/corelib/global/qxp/function_ref/tst_qxp_function_ref.cpp

Source group: `group-015093-c3d90c66cbe0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qxp/function_ref/CMakeLists.txt`

### Purpose
Builds and registers the `tst_qxp_function_ref` Qt auto-test for `qxp::function_ref` behavior in `Qt::Core`.

### Important symbols/configuration
- Conditional standalone bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets a local test project and pulls `Qt6BuildInternals` with `STANDALONE_TEST`.
- `qt_internal_add_test(tst_qxp_function_ref ...)`
  - `EXCEPTIONS` explicitly enabled.
  - `SOURCES`: `tst_qxp_function_ref.cpp`
  - `LIBRARIES`: `Qt::Core`

### Dependencies
- Qt internal CMake API: `qt_internal_add_test`
- `Qt6BuildInternals` (standalone mode)
- Runtime/test framework linkage via `Qt::Core` (and implicitly Qt Test through source includes)

### Integration role
Connects this test into QtBase’s test harness in both in-tree Qt builds and standalone test execution paths.

### Risks
- Relies on Qt internal build functions; external consumers cannot reuse this CMake as-is.
- Standalone/in-tree branch logic can mask config issues if one path is less exercised.

### Study notes
- This file is minimal by design; most semantic coverage is in the C++ test body.
- `EXCEPTIONS` is notable because many Qt builds tune exception behavior; this test opts in explicitly.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qxp/function_ref/tst_qxp_function_ref.cpp`

### Purpose
Validates type traits, callable binding, overload selection, noexcept propagation, constexpr/constinit behavior, void-return adaptation, and CTAD for `qxp::function_ref`.

### Important symbols/configuration
- Header under test: `#include <QtCore/qxpfunctional.h>`
- Trait checks:
  - Macro `CHECK(in, out)` verifies `q20::remove_cvref_t`.
  - `is_noexcept_function_ref_helper_v` / `is_noexcept_function_ref_v` detect whether deduced `qxp::function_ref` signature is `noexcept`.
- Test class/suites (`Q_OBJECT`, private slots):
  - `basics()`: trivially copyable guarantees; lambda/function pointer binding; invocation semantics.
  - `constOverloads()`: distinguishes `function_ref<int() const>` vs mutable form using overloaded `operator()`.
  - `constExpr()`: checks constexpr constructor usefulness with `Q_CONSTINIT static function_ref`.
  - `voidReturning()`: verifies conversion from value-returning callables to `void(...)` function_ref wrappers.
  - `ctad()`: deduction outcomes for function and function-pointer inputs, with noexcept preserved.
- Free functions (`i_f_i_nx`, `v_f_i_nx`, etc.) provide noexcept/non-noexcept and return-type matrix.
- `QTEST_APPLESS_MAIN(tst_qxp_function_ref)` keeps tests app-less (core-only).

### Dependencies
- Qt Core experimental/aux namespace utilities (`qxp`, `q20`)
- Qt Test framework (`QTest`, `QCOMPARE`, test macro entrypoint)
- C++ type traits (`std::is_same_v`, `std::is_trivially_copyable_v`)
- Compiler support for `constexpr`, `noexcept`, `Q_CONSTINIT`

### Integration role
Acts as behavioral guardrail for `qxp::function_ref` API contracts in Qt Core, especially signature correctness and zero-overhead/value-semantics expectations (trivially copyable, reference semantics to callables).

### Risks
- Lifetime risk is intrinsic to `function_ref`: tests mainly use static/local variables and immediate calls, so dangling-reference misuse patterns are not stress-tested.
- Several important negative/ambiguous cases are disabled with `#if 0` (constructor-constraint diagnostics, lambda CTAD gaps), so known spec/implementation limitations are documented but unguarded.
- `Q_CONSTINIT static` state (`invoked`) is shared within each test scope; generally reset, but such patterns can hide ordering sensitivity if extended.

### Study notes
- Good map of intended signature deduction rules: function pointers deduce full signature including `noexcept`; lambdas intentionally do not use CTAD here.
- Const-overload test clarifies design intent: const-qualified function_ref should bind const-call operator path.
- `voidReturning()` confirms permissive adaptation from non-void callable returns to `void` target signature, which is a subtle but practical usability contract.

