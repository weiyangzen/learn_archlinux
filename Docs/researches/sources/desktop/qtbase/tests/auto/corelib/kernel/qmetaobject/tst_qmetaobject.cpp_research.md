# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qmetaobject/tst_qmetaobject.cpp

Source group: `group-015285-d2039559c0cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetaobject/.gitignore`

- **Purpose**: Ignores local test binary artifact `tst_qmetaobject`.
- **Important symbols/configuration**: Single entry `tst_qmetaobject`.
- **Dependencies**: None.
- **Integration role**: Keeps repository clean during local/CI test builds.
- **Risks**: Only ignores one binary name; if output naming changes, new artifacts may leak into status.
- **Study notes**: Confirms target executable base name expected by this test directory.

---

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetaobject/CMakeLists.txt`

- **Purpose**: Defines build of `qmetaobject` auto-tests in normal and compatibility modes.
- **Important symbols/configuration**:
  - `tst_qmetaobject_SOURCES`: `tst_qmetaobject.cpp`, `forwarddeclared.h/.cpp`.
  - `qt_internal_add_test(tst_qmetaobject ...)` links `Qt::CorePrivate`.
  - `qt_internal_add_test(tst_qmetaobject_compat ...)` adds `USE_COMPAT_Q_ARG=1` and `NO_BATCH`.
  - Standalone-test guard loads `Qt6BuildInternals` with `STANDALONE_TEST`.
- **Dependencies**: Qt internal test CMake API, `Qt::CorePrivate`.
- **Integration role**: Runs same source against modern variadic invoke API and legacy `Q_ARG` compatibility path.
- **Risks**: Dual-build drift risk (one target may pass while the other regresses); compat test is intentionally Qt 6-only.
- **Study notes**: Compatibility behavior is explicitly tested as a separate executable, not runtime branch-only.

---

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetaobject/forwarddeclared.cpp`

- **Purpose**: Provides concrete definition/storage for a type that is forward-declared in headers.
- **Important symbols/configuration**:
  - Defines `struct MyForwardDeclaredType {}` privately in `.cpp`.
  - Static singleton instance `t`.
  - Exposes `getForwardDeclaredType()` and `getForwardDeclaredPointer()`.
- **Dependencies**: `forwarddeclared.h`.
- **Integration role**: Supports metaobject tests that pass pointer/reference to incompletely declared types.
- **Risks**: Global static lifetime assumptions; test-only but relevant for queued invoke/type registration edge cases.
- **Study notes**: Intent is to ensure APIs work without requiring full type definition in call sites.

---

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetaobject/forwarddeclared.h`

- **Purpose**: Declares an intentionally incomplete type and accessor functions.
- **Important symbols/configuration**:
  - `struct MyForwardDeclaredType;` (forward declaration only).
  - `getForwardDeclaredType()` returns const reference.
  - `getForwardDeclaredPointer()` returns pointer.
- **Dependencies**: None beyond C++ declarations.
- **Integration role**: Shared contract for tests verifying `QMetaObject::invokeMethod` with forward-declared parameter/return pointer types.
- **Risks**: If consumers accidentally require complete type, compile behavior changes and test value is reduced.
- **Study notes**: Header is minimal by design; completeness lives only in `.cpp`.

---

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetaobject/tst_qmetaobject.cpp`

- **Purpose**: Comprehensive regression/behavior test suite for Qt metaobject system APIs (`QMetaObject`, `QMetaMethod`, `QMetaProperty`, enum/flag reflection, invoke/connect/newInstance paths).
- **Important symbols/configuration**:
  - `USE_COMPAT_Q_ARG` branch remaps `Q_ARG/Q_RETURN_ARG` to legacy forms; hard-fails on Qt 7+.
  - `Q_DECLARE_METATYPE(const QMetaObject *)`, runtime registrations (`qRegisterMetaType`).
  - Extensive helper classes:
    - `QtTestObject`: many slots/signals/constructors for invoke/connect coverage.
    - Namespace classes with `Q_ENUM`, `Q_FLAG`, old `Q_ENUMS/Q_FLAGS`, inheritance variants.
    - Forward-declared-type slots/signals.
  - Test groups cover:
    - `invokeMethod` forms: string-based, PMF/pointer-based, functor/lambda/free-function/bind.
    - Connection types: direct, queued, blocking queued (including cross-thread).
    - Return args, references, overloads, null targets, error/warning paths.
    - `newInstance` constructor reflection.
    - Type/signature normalization (`normalizedSignature`, `normalizedType`).
    - Property metadata (`notify`, `constant`, `final`, `virtual`, `override`, metatype).
    - Internal/private API checks via `QMetaObjectPrivate` (`signalOffset`, `absoluteSignalCount`, `signalIndex`, `firstMethod`).
    - Enum/flags conversion and debug stream formatting at multiple verbosities.
- **Dependencies**:
  - Public Qt APIs: `QTest`, `QSignalSpy`, `QObject`, `QMetaObject`, threading/event loop types.
  - Optional compile-time features: `sortfilterproxymodel`, `proxymodel`.
  - Private API: `<private/qmetaobject_p.h>` and `Qt::CorePrivate` linkage.
  - Local forward-declared helper header.
- **Integration role**: Acts as a high-signal guardrail for ABI/API behavior in Qt Core metaobject internals and compatibility surfaces, including legacy migration behavior (QVector/QList normalization, compat `Q_ARG`).
- **Risks**:
  - Large duplicated test bodies (`...NoMacro` variants) increase maintenance drift risk.
  - Warning-string exact matches are brittle to diagnostics wording changes.
  - Private API assertions tie this test to internal layout/semantics, increasing churn sensitivity.
  - Cross-thread blocking tests can be flaky if event/thread timing assumptions shift.
- **Study notes**:
  - Read by functional clusters (`invoke*`, normalization, enum/flags, property/meta-method) rather than top-to-bottom.
  - Pay attention to comments marking historical behavior changes (e.g., Qt 6.5 forward-declared pointer in queued calls).
  - The file intentionally verifies both success and expected-failure/warning paths; failures in warning expectations can indicate behavioral regressions, not just message text drift.

