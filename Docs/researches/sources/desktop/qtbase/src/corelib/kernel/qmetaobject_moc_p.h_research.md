# Research: sources/desktop/qtbase/src/corelib/kernel/qmetaobject_moc_p.h

Source group: `group-014220-57115c6757f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/kernel/qmetacontainer.h`

- **Purpose:** Defines Qt’s runtime container introspection layer for generic sequence/associative operations through function-pointer interfaces (`QMetaContainerInterface`, `QMetaSequenceInterface`, `QMetaAssociationInterface`).
- **Important symbols/configuration:**
  - Capability enums: `IteratorCapability`, `AddRemoveCapability`.
  - Interface structs store operation callbacks (`sizeFn`, iterator create/destroy/copy/advance/diff, value/key/mapped access, insert/erase).
  - Template adapters: `QMetaContainerForContainer<C>`, `QMetaSequenceForContainer<C>`, `QMetaAssociationForContainer<C>`.
  - Public wrappers: `QMetaContainer`, `QMetaSequence`, `QMetaAssociation`.
  - Compile-time feature detection via `QContainerInfo::*_v`.
- **Dependencies:** `qcontainerinfo.h`, `qmetatype` interface pointers (`QtPrivate::QMetaTypeInterface`), STL iterator traits and algorithms (`std::advance`, `std::distance`), Qt flags/macros.
- **Integration role:** Bridges concrete C++ containers to Qt meta APIs (notably QVariant/QMetaType-oriented iterable access) without hardcoding container types.
- **Risks/edge cases:**
  - Iterators are heap-allocated via `new`/`delete`; misuse can leak or type-mismatch if wrong interface used.
  - Many operations intentionally become no-ops/null callbacks when container capability is absent; callers must check `can*` methods.
  - Some add/remove lambdas silently ignore unsupported positions (`AtBegin`/`AtEnd`) instead of signaling failure.
- **Study notes:** Track call path from `QMetaSequence::fromContainer<T>()` / `QMetaAssociation::fromContainer<T>()` to generated static `Meta*::value` interfaces; capability checks explain which runtime methods are safe.

---

## `sources/desktop/qtbase/src/corelib/kernel/qmetaobject.cpp`

- **Purpose:** Core implementation of Qt meta-object runtime: method/property/enum lookup, invocation, signature normalization, constructor instantiation, and reflection metadata access.
- **Important symbols/configuration:**
  - Helpers for string/type decoding: `stringDataView`, `typeFromTypeInfo`, `typeNameFromTypeInfo`, `parse_scope`.
  - Private engines: `QMetaMethodPrivate`, `QMetaMethodInvoker::invokeImpl`, `QMetaObjectPrivate::*` lookup/match functions.
  - Invocation APIs: `QMetaObject::invokeMethodImpl`, `QMetaMethod::invokeImpl`, queued/direct/blocking logic.
  - Version/config guards: `QT_VERSION` branches, deprecated compatibility (`QVector` normalization warning), `QT_CONFIG(thread)` paths, `Q_QDOC` docs-only branches.
- **Dependencies:** `qmetaobject_p.h`, `qmetatype(_p).h`, `qobject(_p).h`, `qthread(_p).h`, `qcoreapplication.h`, queued event classes, moc normalization helper (`qmetaobject_moc_p.h`).
- **Integration role:** Runtime glue between moc-generated static metadata tables and dynamic behavior (signal-slot invocation, property read/write/reset, enum conversion, class introspection).
- **Risks/edge cases:**
  - Blocking queued invocation can deadlock on same-thread receiver (warned in code).
  - Queued invocations require copyable/registered types; unresolved types or return values in queued mode fail.
  - Behavior varies by metaobject revision (`revision` checks influence type/metaType handling).
  - Signature/type matching depends on normalization and unresolved-type name comparisons; subtle mismatch failures are possible.
- **Study notes:** For control flow, follow `QMetaObject::invokeMethodImpl` and `QMetaMethodInvoker::invokeImpl` first, then lookup functions (`indexOf*`, `methodMatch`), then property/enum conversion paths.

---

## `sources/desktop/qtbase/src/corelib/kernel/qmetaobject.h`

- **Purpose:** Public API declarations for reflection types `QMetaMethod`, `QMetaEnum`, `QMetaProperty`, `QMetaClassInfo`.
- **Important symbols/configuration:**
  - `Q_METAMETHOD_INVOKE_MAX_ARGS` = 10.
  - New templated invoke overloads and legacy `QGenericArgument` overloads guarded by `QT_VERSION`.
  - Data layout structs (`QMetaMethod::Data`, `QMetaEnum::Data`, `QMetaProperty::Data`) mirror moc metadata table packing.
  - Enum and property query APIs (`isFlag`, `isScoped`, `isBindable`, `notifySignalIndex`, etc.).
- **Dependencies:** `qobjectdefs.h`, `qvariant.h`, `qmetatype` usage through API, QtPrivate invoke helpers.
- **Integration role:** Stable frontend ABI/API used by Qt apps and tools; implementation lives in `qmetaobject.cpp` and private helpers in `qmetaobject_p.h`.
- **Risks/edge cases:**
  - Mixed old/new invocation APIs can confuse behavior around type registration and argument matching.
  - Some methods are version-sensitive/deprecated and may differ across Qt 6→7 transitions.
- **Study notes:** Pair each public method with its `qmetaobject.cpp` implementation; this header is the map of supported reflective operations and compatibility boundaries.

---

## `sources/desktop/qtbase/src/corelib/kernel/qmetaobject_moc_p.h`

- **Purpose:** Internal shared helper for type normalization used by both moc and runtime code.
- **Important symbols/configuration:**
  - Inclusion guard enforces prior include of `qmetaobject_p.h` or moc `utils.h`.
  - `normalizeTypeInternal(const char*, const char*)` and `normalizeTypeInternal(QByteArrayView, QByteArray&)`.
  - Delegates to `QtPrivate::qNormalizeType(...)`.
- **Dependencies:** `qbytearray.h`, `qmetatype.h`, `qglobal_p.h`, and private parsing routine in QtPrivate.
- **Integration role:** Ensures consistent normalization rules between generated metadata and runtime signature/type comparisons.
- **Risks/edge cases:**
  - Internal-only API; signature/behavior can change without compatibility guarantees.
  - If included in wrong order, hard compile error by design.
- **Study notes:** Treat as the normalization bridge: runtime `QMetaObjectPrivate::normalizedSignature()` calls into this logic, aligning with moc output.

---

## `sources/desktop/qtbase/src/corelib/kernel/qmetaobject_p.h`

- **Purpose:** Private meta-object internals: metadata table schema, lookup/matching utilities, invocation failure model, and QObject connect/disconnect helpers.
- **Important symbols/configuration:**
  - `QMetaObjectPrivate` struct describes moc table offsets/counts (`methodData`, `propertyData`, etc.) and `OutputRevision`.
  - `QArgumentType`/`QArgumentTypeArray` used for method signature argument matching.
  - `QMetaMethodInvoker::InvokeFailReason` encodes match/invoke failure categories.
  - Utility parsers: `normalizedSignature`, `decodeMethodSignature`, `parameterTypeNamesFromSignature`.
  - Conditional QObject connection internals under `#ifndef QT_NO_QOBJECT`.
- **Dependencies:** `qobjectdefs.h`, `qmetaobject.h`, `qmutex.h`, `qtmocconstants.h`, `qtools_p.h`, `qobject_p.h` (when QObject enabled).
- **Integration role:** Shared private contract between moc-generated data layout and runtime implementation in `qmetaobject.cpp`; also supports QObject signal/slot plumbing.
- **Risks/edge cases:**
  - Private ABI/API: not stable for external consumers.
  - Tight coupling to metadata integer layout means revision mismatches can break interpretation.
  - Name/type matching paths rely on consistent normalization and metatype resolution.
- **Study notes:** Start with `QMetaObjectPrivate` field meanings and `indexOfMethodRelative`/`methodMatch`; these are central to almost all reflective lookups and invocation routing.

