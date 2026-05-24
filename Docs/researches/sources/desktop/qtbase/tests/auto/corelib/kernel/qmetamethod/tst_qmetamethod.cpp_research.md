# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qmetamethod/tst_qmetamethod.cpp

Source group: `group-015284-ccef0fe2cabe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetamethod/CMakeLists.txt`

**Purpose**
- Defines and wires the `tst_qmetamethod` auto-test target for Qt Core meta-object/method behavior.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` creates a local test project and pulls `Qt6BuildInternals` with `STANDALONE_TEST`.
- Test target:
  - `qt_internal_add_test(tst_qmetamethod ...)`
  - Source: `tst_qmetamethod.cpp`
  - Link dep: `Qt::TestPrivate`

**Dependencies**
- Qt build internals CMake macros (`qt_internal_add_test`).
- `Qt::TestPrivate` (private Qt test APIs/macros used in the test source).

**Integration role**
- Build-system entry point that makes this test runnable both in-tree and standalone-style test contexts.

**Risks**
- Uses private test library (`Qt::TestPrivate`), so it is intentionally coupled to Qt internals and may require updates when internal test APIs change.

**Study notes**
- The standalone guard pattern is common in Qt tests; useful reference for adding new auto tests with dual build modes.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetamethod/tst_qmetamethod.cpp`

**Purpose**
- Comprehensive validation of `QMetaMethod` reflection behavior across methods, slots, signals, constructors, gadgets, type metadata, revisions, constness, equality, and index roundtrips.

**Important symbols/configuration**
- Test class: `tst_QMetaMethod` with focused slots:
  - Data/behavior matrix: `method_data()` + `method()`
  - Invalid/equality semantics: `invalidMethod()`, `comparisonOperators()`, `compareCompiles()`
  - Signal reflection: `fromSignal()`, `fromSignalOfNullSignalIsInvalid()`
  - Gadget invocation path: `gadget()`
  - Version/type APIs: `revision()`, `returnMetaType()`, `parameterMetaType()`, `parameterTypeName()`
  - Qualifier/index checks: `isConst()`, `methodIndexes_data()`, `methodIndexes()`
- Fixture object: `MethodTestObject` with many `Q_INVOKABLE`, slots, signals, and overloaded constructors to stress signature/type handling.
- Custom types:
  - `CustomType` (`Q_DECLARE_METATYPE`)
  - `CustomUnregisteredType` (explicitly tested with Qt 6 auto-registration behavior).
- Additional metaobject subjects:
  - `MyGadget` (`Q_GADGET`, `invokeOnGadget` path)
  - `MyTestClass` (`Q_REVISION(42)` slot and signal with pointer return).
- Entry point: `QTEST_MAIN(tst_QMetaMethod)` and MOC include.

**Dependencies**
- Qt Test framework (`QTest`, `QCOMPARE`, `QFETCH`, data rows).
- Private test helper macros (`QtTest/private/qcomparisontesthelper_p.h`, `QT_TEST_EQUALITY_OPS`).
- Qt meta-object/type system (`QObject`, `QMetaObject`, `QMetaMethod`, `QMetaType`, `QTypeRevision`).

**Integration role**
- Acts as a regression/specification test for Qt Core’s introspection layer.
- Encodes expected compatibility semantics for method signatures, normalized types, type IDs, name extraction, and constructor/method indexing.

**Risks**
- High brittleness to meta-object behavior changes:
  - Signature/type-name normalization differences are tolerated only if semantically equivalent; stricter changes can fail many rows.
  - Relies on private test macros and some Qt-version-conditioned behavior (`QT6_ONLY`/`QT7_ONLY` path around constructor `typeName()`).
- `methodIndexes()` assumes `QMetaObject::method(index)` and `QMetaMethod::methodIndex()` roundtrip consistently for tested constructor/method cases; future indexing model changes could break expectations.

**Study notes**
- `method_data()` is the core map of expected reflection outputs; extending coverage usually means adding rows there.
- The file demonstrates best-practice checks for semantic equivalence (via `QMetaType::fromName`) rather than bytewise equality only.
- Good reference for testing both QObject and Q_GADGET invocation/reflection paths in one suite.

