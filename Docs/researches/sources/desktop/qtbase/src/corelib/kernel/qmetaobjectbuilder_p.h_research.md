# Research: sources/desktop/qtbase/src/corelib/kernel/qmetaobjectbuilder_p.h

Source group: `group-014221-a1035c759f05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/kernel/qmetaobjectbuilder.cpp`
- **Purpose:** Runtime builder for `QMetaObject` instances, including methods/signals/slots/constructors/properties/enums/class-info/related metaobjects, plus serialization into moc-compatible memory layout.
- **Important symbols/configuration:** `QMetaObjectBuilder`, `QMetaMethodBuilder`, `QMetaPropertyBuilder`, `QMetaEnumBuilder`, `QMetaStringTable`; `AddMember` bitmask filtering in `addMetaObject()`; `buildMetaObject<Prepare|Construct>()`; `MetaObjectFlags`; `QMetaObjectPrivate::OutputRevision == 13` assertion.
- **Dependencies:** Private Qt internals (`qmetaobject_p.h`, `qobject_p.h`), `QMetaType::fromName`, moc data layout conventions, `QMetaObjectPrivate` constants (`IntsPerMethod`, etc.).
- **Integration role:** Bridge between dynamic/runtime metadata construction and the static moc metaobject ABI; also supports cloning from existing `QMetaObject`.
- **Risks:** Heavy reliance on private ABI details and revision checks; index coupling (especially property notify-signal indices); unresolved type handling via string indirection; manual packed-buffer/alignment logic can regress silently if moc/private layout changes.
- **Study notes:** Track the two-pass build flow (`Prepare` size calculation then `Construct` write), and signal/method split (signals stored separately then emitted first to match moc ordering).

### `sources/desktop/qtbase/src/corelib/kernel/qmetaobjectbuilder_p.h`
- **Purpose:** Private declaration surface for runtime metaobject construction helpers used by Qt internals/moc-related flows.
- **Important symbols/configuration:** Public-facing private API types: `QMetaObjectBuilder`, `QMetaMethodBuilder`, `QMetaPropertyBuilder`, `QMetaEnumBuilder`, `QMetaStringTable`; `AddMember` flag set and `StaticMetacallFunction` typedef.
- **Dependencies:** `qmetaobject_p.h` private structures/flags, `qiterable`/`qvariant` ecosystem types through included headers.
- **Integration role:** Contract header for code in `qmetaobjectbuilder.cpp`; exposes fluent mutators while explicitly warning it is unstable private API.
- **Risks:** Not source/binary stable across Qt versions; consumers outside Qt internals risk breakage.
- **Study notes:** Compare header API with `.cpp` behavior changes (notably Qt 6.12 method/signal split semantics and newer property/enum flags).

### `sources/desktop/qtbase/src/corelib/kernel/qmetasequence.cpp`
- **Purpose:** Implements type-erased sequential-container operations for `QMetaSequence` (capability checks and guarded dispatch to container interface function pointers).
- **Important symbols/configuration:** Capability predicates (`canAddValueAtBegin`, `canSetValueAtIndex`, etc.), mutators/accessors (`addValue*`, `removeValue*`, `valueAt*`, `insert/erase*`), sortable semantics based on add/remove capability flags.
- **Dependencies:** `QMetaSequenceInterface` function pointers/capability bits from `QtMetaContainerPrivate`; `QMetaType` for element type.
- **Integration role:** Runtime container abstraction used by QVariant/iterable machinery, allowing generic manipulation without concrete container type knowledge.
- **Risks:** Operations are no-ops when capabilities are absent (easy to misuse if callers skip checks); iterator invalidation rules are delegated to underlying containers and not encoded in API guarantees.
- **Study notes:** This file is mostly thin wrappers; correctness lives in interface registration/backends rather than here.

### `sources/desktop/qtbase/src/corelib/kernel/qmetasequence.h`
- **Purpose:** Declares iterable wrappers and iterator adapters around `QMetaSequence`, including QVariant-based read/write element access.
- **Important symbols/configuration:** `QtMetaContainerPrivate::SequentialIterator/SequentialConstIterator`; `Sequence` (aliased as iterable facade) with typed iterator categories; `at()/setAt()/append()/prepend()/removeFirst()/removeLast()`; deprecated synthesized indexed access path guarded by `QT_VERSION < 7.0.0`.
- **Dependencies:** `QIterable`, `QIterator/QConstIterator`, `QVariant::Reference/Pointer`, `QVariantTypeCoercer`, `QMetaSequence`.
- **Integration role:** User-facing generic iteration/edit surface for containers stored in `QVariant`, mapped onto meta-container backend.
- **Risks:** `at()` may synthesize index access via iterator traversal on unsupported containers (deprecated, potential performance/behavior surprises); runtime coercion can fail/lose fidelity for incompatible element types.
- **Study notes:** Key design is lazy type erasure plus typed iterator tags, enabling STL-style iteration while routing element IO through `QVariant`.

### `sources/desktop/qtbase/src/corelib/kernel/qmetatype.cpp`
- **Purpose:** Core meta-type runtime engine: dynamic/custom type registry, type lookup, creation/destruction helpers, conversion and view pipelines, enum/metaobject-aware conversion logic, and stream/debug support.
- **Important symbols/configuration:** `QMetaTypeCustomRegistry` (aliases + dynamic type ids); `registerHelper`/`unregisterMetaType`; `QMetaType::convert`, `view`, `canConvert`, `canView`; conversion registries (`customTypesConversionRegistry`, `customTypesMutableViewRegistry`); static type-name map (`createStaticTypeToIdMap`).
- **Dependencies:** Broad QtCore stack (`QVariant`, `QMetaObject`, `QMetaSequence`, `QMetaAssociation`, JSON/CBOR/date/time/url types), thread safety via `QReadWriteLock`, private type interfaces (`QtPrivate::QMetaTypeInterface`).
- **Integration role:** Central dispatch layer connecting QVariant marshalling, signal/slot queued type handling, iterable adaptation, enum string/number conversion, and custom conversion extension points.
- **Risks:** Large conversion matrix is high-maintenance; behavior differences between `convert` and `canConvert` (possible runtime conversion failure even when capability exists); custom registry aliasing/unregister flows are concurrency-sensitive; many deprecated compatibility paths remain.
- **Study notes:** For debugging type-conversion issues, follow this order: builtin conversion path -> custom converter registry -> enum/path-special handling -> iterable conversions -> metaobject cast fallback.

