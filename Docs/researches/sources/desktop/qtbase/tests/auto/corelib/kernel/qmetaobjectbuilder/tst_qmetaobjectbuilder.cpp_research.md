# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qmetaobjectbuilder/tst_qmetaobjectbuilder.cpp

Source group: `group-015286-2b31b4e31cb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetaobjectbuilder/CMakeLists.txt`

**Purpose**
- Defines the `tst_qmetaobjectbuilder` autotest target for Qt Core’s private `QMetaObjectBuilder` API.

**Important symbols / configuration**
- Conditional standalone setup:
  - If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it bootstraps a minimal test project (`cmake_minimum_required(3.16)`, `project(...)`, `find_package(Qt6BuildInternals ... STANDALONE_TEST)`).
- `qt_internal_add_test(tst_qmetaobjectbuilder ...)`:
  - Source: `tst_qmetaobjectbuilder.cpp`
  - Link: `Qt::CorePrivate` (explicitly testing private Qt internals).

**Dependencies**
- Qt build internals (`Qt6BuildInternals`, standalone test component).
- Qt private Core target (`Qt::CorePrivate`), so this test is tightly coupled to internal ABI/API.

**Integration role**
- Hooks this unit test into Qt’s internal test suite, validating runtime meta-object construction behavior.

**Risks**
- Since it links private APIs, it is brittle to internal refactors.
- Standalone-vs-in-tree build branching can hide environment-specific failures.

**Study notes**
- This file is minimal but signals intent: internal, non-public contract testing for meta-object builder behavior.


## `sources/desktop/qtbase/tests/auto/corelib/kernel/qmetaobjectbuilder/tst_qmetaobjectbuilder.cpp`

**Purpose**
- Comprehensive behavioral test suite for `QMetaObjectBuilder` and related builder helpers (`QMetaMethodBuilder`, `QMetaPropertyBuilder`, `QMetaEnumBuilder`), including cloning static meta-objects and using generated dynamic meta-objects with real `QObject` flows.

**Important symbols / test structure**
- Test class: `tst_QMetaObjectBuilder` with many focused slots (`create`, `method`, `property`, `enumerator`, `copyMetaObject`, `usage_*`, etc.).
- Utility types:
  - `MetaObjectPtr` (`unique_ptr<QMetaObject>` with `free` deleter) for dynamic meta-object lifetime.
  - `MetaObjectComparison` + `sameMetaObject`/`sameProperty`/`sameMethod`/`sameEnumerator` for deep equivalence checks.
  - `checkForSideEffects(...)` verifies isolated mutation of builder member groups.
- Fixture/meta-object sources:
  - `SomethingOfEverything`: dense class containing classinfo, properties, enums/flags (32/64-bit), methods, slots, signals, revisions, virtual/override property markers.
  - `TestMetaPropertyFlags`: reproduces enum/flag metadata edge case (`QTBUG-101426` with `QEXPECT_FAIL`).
  - `TestObject`: manually meta-enabled QObject using builder-generated meta-object + custom `qt_static_metacall`, validating real invocation, property access, connect/disconnect, and constructor instantiation.

**Dependencies**
- Qt test/runtime APIs: `QTest`, `QSignalSpy`, QObject/metaobject system.
- Private API: `<private/qmetaobjectbuilder_p.h>`.
- Low-level meta internals accessed directly (`mo->d.stringdata`, `mo->d.relatedMetaObjects`), which indicates white-box testing.
- Meta type registration/type system (`QMetaType`, `qRegisterMetaType`, enum meta interfaces).

**Integration role**
- Acts as regression/contract coverage for Qt’s dynamic meta-object generation path:
  - Signature normalization and indexing.
  - Notify signal maintenance under method/signal removal and reordering.
  - Property/enumerator flags and 64-bit enum handling.
  - Cloning fidelity from static moc-generated meta-objects.
  - Runtime interoperability with `QObject::connect`, `QMetaMethod::invoke`, `newInstance`, and property read/write.

**Risks / known gaps visible in file**
- Explicit known failure retained: `QTBUG-101426` (`isFlagType()` mismatch after clone).
- A disabled test (`tooLongParameterNamesList`, `QTBUG-139845`) suggests unresolved/assert-prone path.
- White-box checks against internal `QMetaObject` layout are sensitive to internal representation changes.
- `TestObject` requires manual sync between built meta-object and `qt_metacall` switch cases; drift can produce runtime `qFatal`.
- Some comparisons depend on method/signal ordering assumptions (e.g., signal grouping).

**Study notes**
- Best entry points for understanding behavior:
  - Mutation APIs: `method()`, `property()`, `enumerator()`, `notifySignal()`.
  - Correctness under transformation: `copyMetaObject()`, `enumCloning()`, `removeNotifySignal()`, `signalAdditionOrderDoesNotMatter()`.
  - Runtime proof: `usage_signal/property/slot/method/constructor/connect/templateConnect`.
- File doubles as executable spec for expected semantics of `QMetaObjectBuilder`, especially around index stability and side-effect boundaries.

