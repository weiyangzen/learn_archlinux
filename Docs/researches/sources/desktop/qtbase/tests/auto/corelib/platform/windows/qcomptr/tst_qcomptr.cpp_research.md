# Research: sources/desktop/qtbase/tests/auto/corelib/platform/windows/qcomptr/tst_qcomptr.cpp

Source group: `group-015331-359d4759124d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/platform/windows/qcomptr/CMakeLists.txt`

**Purpose**
Defines the `tst_qcomptr` auto test target for Qt Core’s Windows COM pointer utilities.

**Important symbols/configuration**
- Conditional standalone setup:
  - If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it bootstraps a minimal test project with CMake 3.16 and `Qt6BuildInternals` (`STANDALONE_TEST` component).
- `qt_internal_add_test(tst_qcomptr ...)`:
  - Source: `tst_qcomptr.cpp`
  - Linkage: `Qt::CorePrivate` (test depends on private Qt Core internals, not public API).

**Dependencies**
- CMake
- Qt internal test infrastructure (`Qt6BuildInternals`, `qt_internal_add_test`)
- Qt private core library target (`Qt::CorePrivate`)

**Integration role**
Acts as the build-system entrypoint that wires this Windows platform COM test into Qt’s auto-test framework, both in-tree and standalone.

**Risks**
- Private API coupling (`Qt::CorePrivate`) can break when internals change.
- Standalone/in-tree conditional paths can drift if test infra conventions evolve.

**Study notes**
- This is a narrow test target definition; behavior lives entirely in `tst_qcomptr.cpp`.
- Good file to trace when test discovery/build fails in standalone CI modes.

---

## `sources/desktop/qtbase/tests/auto/corelib/platform/windows/qcomptr/tst_qcomptr.cpp`

**Purpose**
Validates `ComPtr` behavior in Qt’s Windows COM support (`qcomptr_p.h`/`qcomobject_p.h`), especially object creation, pointer comparisons, `nullptr` comparisons, and ordering semantics across interface types.

**Important symbols/configuration**
- Test interfaces/classes:
  - `IMyInterface : IUnknown` with fixed GUID via `MIDL_INTERFACE(...)`.
  - Optional `__CRT_UUID_DECL(IMyInterface, ...)` for toolchains needing CRT UUID declaration.
  - `IMyInterfaceImpl : QComObject<IMyInterface>`
  - `IUnknownImpl : QComObject<IUnknown>` with global lifetime counter (`s_instanceCount`) in ctor/dtor.
  - `IDispatchImpl : QComObject<IDispatch>` implementing required methods returning `E_FAIL`.
- Tested API patterns:
  - `makeComObject<T>()`
  - `ComPtr<T>` copy/comparison/ordering
  - `Get()`, `AddRef()`, `Release()`
- Qt test harness:
  - `QTEST_MAIN(tst_qcomptr)`, `QCOMPARE_EQ`, `QCOMPARE_NE`, `QVERIFY`.

**Dependencies**
- Qt Test (`<QtTest/qtest.h>`)
- Qt Core private COM wrappers (`qcomptr_p.h`, `qcomobject_p.h`)
- Windows COM types/interfaces (`IUnknown`, `IDispatch`, HRESULT-related signatures)

**Integration role**
Provides regression-style coverage for Qt private COM smart pointer semantics on Windows toolchains (notably MinGW behavior called out in comments and linked bug context).

**Risks**
- Private-header test: sensitive to internal refactors.
- Commented-out “intentionally fails to compile” blocks indicate compile-time type-safety scenarios are documented but not enforced in runtime test flow.
- Global mutable `s_instanceCount` is simple but assumes serial test execution and no hidden object retention.
- Some test names are slightly ambiguous vs exact assertion meaning (`comparison_returnsTrue_whenComparingNotNullWithNullptr` checks `!=`).

**Study notes**
- `makeComObject_createsComObject()` is key for ownership/refcount sanity and destruction verification.
- Comparison tests intentionally cover:
  - same-instance equality
  - different-instance inequality (same and different interfaces)
  - `nullptr` interoperability
  - `<` operator parity with raw pointer ordering
- MinGW/operator support concerns are explicitly documented in comments; useful when triaging platform-specific failures.

