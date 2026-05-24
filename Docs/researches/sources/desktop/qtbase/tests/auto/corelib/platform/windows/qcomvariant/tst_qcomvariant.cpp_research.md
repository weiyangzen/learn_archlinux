# Research: sources/desktop/qtbase/tests/auto/corelib/platform/windows/qcomvariant/tst_qcomvariant.cpp

Source group: `group-015332-86c4bf2757ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/platform/windows/qcomvariant/CMakeLists.txt`

**Purpose**
- Declares and wires a Windows platform auto-test target `tst_qcomvariant` for Qt Core private COM-variant utilities.

**Important symbols/configuration**
- Conditional bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets local `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test registration:
  - `qt_internal_add_test(tst_qcomvariant ...)`
  - Source: `tst_qcomvariant.cpp`
  - Link dependency: `Qt::CorePrivate`

**Dependencies**
- Qt internal test infrastructure (`Qt6BuildInternals`, `qt_internal_add_test`).
- Private Qt Core APIs via `Qt::CorePrivate` (non-public, internal ABI scope).

**Integration role**
- Integrates this test into Qt’s internal test suite, especially for Windows COM interop behavior in `QComVariant`.

**Risks**
- Uses private/internal build and library APIs; fragile outside Qt’s internal build context.
- Platform specificity is implicit by path/content (Windows COM), so portability is limited.

**Study notes**
- `Qt::CorePrivate` link is a strong signal this test validates private implementation contracts, not public Qt API behavior.
- The standalone guard pattern is common for making tests runnable both in-tree and standalone.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/platform/windows/qcomvariant/tst_qcomvariant.cpp`

**Purpose**
- Verifies `QComVariant` construction, ownership, release, and destruction semantics for COM `VARIANT` values on Windows, including `BSTR` and `IUnknown`.

**Important symbols/configuration**
- Test class: `tst_qcomvariant` with QtTest slots.
- Init hook:
  - `initTestCase()` calls external `SetOaNoCache()` to disable OLE Automation caching behavior before tests.
- Helper stub:
  - `struct IUnknownStub : QComObject<IUnknown>` with `refCount()` helper to inspect COM refcount transitions.
- Key APIs under test:
  - `QComVariant` constructors from `bool`, `int`, `long`, `double`, `QBStr`, `QString`, and `ComPtr<IUnknown>`.
  - `QComVariant::release()`
  - Address-of operator `&var` behavior (expects clear/reset).
  - Destructor cleanup behavior.
- Assertions cover `VARIANT.vt` tags (`VT_EMPTY`, `VT_BOOL`, `VT_INT`, `VT_I4`, `VT_R8`, `VT_BSTR`, `VT_UNKNOWN`) and payload fields.

**Dependencies**
- Qt Test (`<QTest>` and `QTEST_MAIN`).
- Qt private Windows COM wrappers:
  - `<private/qcomvariant_p.h>`
  - `<private/qcomobject_p.h>`
  - `<QtCore/private/qcomptr_p.h>`
- Windows COM/OLE types and functions (`VARIANT`, `IUnknown`, `VariantClear`).
- Microsoft WRL smart pointer (`Microsoft::WRL::ComPtr`).

**Integration role**
- Regression/contract test for Qt’s internal COM bridge layer in `qtbase/corelib/platform/windows`.
- Confirms ownership/refcount correctness when wrapping COM interfaces and BSTRs, reducing leak/use-after-free risk in Qt’s COM-facing internals.

**Risks**
- Refcount assertions are sensitive to hidden COM runtime behavior; `SetOaNoCache()` suggests environment-dependent flakiness mitigation.
- Heavy reliance on private headers makes this tightly coupled to internal implementation changes.
- Address-of operator test encodes specific side effects (clearing variant) that could break if semantics are intentionally refactored.

**Study notes**
- Null vs empty string behavior is explicitly differentiated:
  - `QString{}` -> `VT_BSTR` with `nullptr`
  - `QString{""}` -> `VT_BSTR` with empty BSTR
- `release()` test confirms transfer of ownership out of `QComVariant`; destructor must not clear detached `VARIANT`.
- The `IUnknown` tests are the core lifetime checks: construct increments to 2 refs, clear/destruct returns to 1.

