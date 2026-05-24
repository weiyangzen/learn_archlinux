# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qmetaproperty/tst_qmetaproperty.cpp

Source group: `group-015287-2de1117af777`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetaproperty/CMakeLists.txt`

**Purpose**
- Defines the `tst_qmetaproperty` auto-test target for Qt Core meta-property behavior.

**Important symbols/configuration**
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ...`: bootstrap path for building this test outside the normal Qt superbuild.
- `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`: pulls Qt test build helpers for standalone mode.
- `qt_internal_add_test(tst_qmetaproperty SOURCES tst_qmetaproperty.cpp)`: registers the single-source test executable.

**Dependencies**
- CMake `>=3.16` in standalone path.
- Qt internal CMake API (`qt_internal_add_test`) and `Qt6BuildInternals`.

**Integration role**
- Connects the C++ test file into Qt’s `tests/auto` infrastructure so it runs with the rest of `corelib/kernel` regression coverage.

**Risks**
- Uses internal Qt build macros; external/non-Qt build environments cannot consume this directly.
- Standalone/superbuild condition branches can hide config issues if one path is less exercised.

**Study notes**
- The file is intentionally minimal; most behavior is controlled by Qt’s shared test macros and the C++ test body.


## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetaproperty/tst_qmetaproperty.cpp`

**Purpose**
- Regression/behavior test suite for `QMetaProperty` and related meta-object/meta-type interactions: property flags, enum/flag detection, conversion, gadget support, lazy type registration, and notify-signal introspection.

**Important symbols/configuration**
- Test class: `tst_QMetaProperty : Base` with many `Q_PROPERTY` variants (`CONSTANT`, `FINAL`, `MEMBER`, `RESET`, inherited `NOTIFY`, `QFlags` types).
- Core test slots:
  - `hasStdCppSet`, `isConstant`, `isFinal`, `qflags`
  - `gadget` (`Q_GADGET` + `readOnGadget/writeOnGadget/resetOnGadget`)
  - `readAndWriteWithLazyRegistration`
  - `mapProperty`, `conversion`
  - `metaEnums_data/metaEnums`, `enumsFlags`
  - `notifySignalIndex`
- Supporting types:
  - `CustomType` + `Q_DECLARE_METATYPE`
  - `TypeLazyRegistration`, `CustomReadObject/CustomWriteObject`
  - `MyClass` and `EnumFlagsTester` to exercise enum/flags combinations (`Q_ENUM`, `Q_FLAG`, `Q_NAMESPACE`, `Q_ENUM_NS`, `Q_FLAG_NS`, scoped/unscoped enums, signed/unsigned/64-bit flags).
- Known expected failure:
  - `QEXPECT_FAIL("prop2", ...)` documents unresolved behavior for plain `QFlags<E>` meta-enum lookup.

**Dependencies**
- Qt Test (`QTest`, `QVERIFY`, `QCOMPARE`, data-driven rows).
- Qt meta-object/meta-type system (`QObject`, `QMetaObject`, `QMetaProperty`, `QMetaType`, `QMetaMethod`, `QVariant`).
- Container/type helpers (`QMap`, `QString`, `QFlags`, namespace enum macros).

**Integration role**
- Acts as fine-grained conformance and regression coverage for property reflection semantics used by tooling and runtime APIs (including Qt Designer-relevant int-to-enum/flags assignment).
- Verifies both positive behavior and known limitations (documented by `QEXPECT_FAIL` and comments like `NOK`).

**Risks**
- Some assertions rely on subtle registration order and one-time process behavior (`executedOnce` guard), which can mask repeated-run scenarios.
- Coverage includes intentionally failing/known-bad cases; if assumptions change, tests can become stale or misleading.
- Enum/flags behavior across macro combinations is complex; minor macro/config changes can create broad test fallout.

**Study notes**
- Good reference for practical differences between:
  - `Q_ENUM`/`Q_FLAG` vs plain enum/flags declarations
  - namespace-aware registration (`Q_NAMESPACE`, `Q_ENUM_NS`, `Q_FLAG_NS`)
  - property `metaType().flags().testFlag(QMetaType::IsEnumeration)` vs `property.enumerator().isValid()`
- Demonstrates conversion and reset semantics when writing `QVariant()` to properties, including resettable properties and default-constructed target values.

