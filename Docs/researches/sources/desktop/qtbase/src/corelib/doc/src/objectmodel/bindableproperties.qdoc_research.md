# Research: sources/desktop/qtbase/src/corelib/doc/src/objectmodel/bindableproperties.qdoc

Source group: `group-014193-1995865cc0a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/doc/src/objectmodel/bindableproperties.qdoc`
- **Purpose**: Conceptual guide for Qt 6 bindable properties in C++, including correct binding formulation and safe mutation patterns.
- **Important symbols/configuration**: `QProperty`, `QObjectBindableProperty`, `QObjectComputedProperty`, `QBindable`, `setBinding()`, `value()`, `onValueChanged()`, `subscribe()`, `Q_PROPERTY(... BINDABLE ...)`, `markDirty`.
- **Dependencies**: Relies on Qt property/meta-object ecosystem; interacts with `Q_PROPERTY` and `NOTIFY`; assumes lambda/function-based bindings and dependency tracking.
- **Integration role**: Bridges QML-style reactive binding semantics into C++ object code and documents how class API design (getters/setters/virtual overrides) must adapt.
- **Risks**:
  - Non-bindable values inside bindings are not tracked unless manually dirtied.
  - Not thread-safe; cross-thread reads/writes and object thread moves are explicitly unsafe.
  - Binding self-read/write causes evaluation loops or undefined behavior patterns.
  - Non-trivial setters/getters and transitional writes can violate invariants and trigger observers at bad times.
  - `co_await` inside binding call chains is disallowed.
- **Study notes**: Treat bindable property accessors as trivial pass-throughs; compute intermediate results off-property; ensure dependency object lifetimes outlive bindings.

### `sources/desktop/qtbase/src/corelib/doc/src/objectmodel/metaobjects.qdoc`
- **Purpose**: High-level overview of Qt meta-object system foundations and runtime introspection/casting capabilities.
- **Important symbols/configuration**: `QObject`, `Q_OBJECT`, `moc`, `QMetaObject`, `QObject::metaObject()`, `QMetaObject::className()`, `QObject::inherits()`, `QObject::setProperty()/property()`, `QMetaObject::newInstance()`, `qobject_cast`.
- **Dependencies**: Depends on generated moc code and QObject inheritance; ties directly to signals/slots and property system docs.
- **Integration role**: Defines the mechanism enabling reflection, dynamic properties, translation hooks, and signal-slot plumbing across module boundaries.
- **Risks**:
  - Omitting `Q_OBJECT` in subclasses silently degrades behavior to nearest ancestor meta-type.
  - String/introspection features unavailable or misleading without moc-generated metadata.
- **Study notes**: `qobject_cast` is preferred for QObject hierarchies when RTTI or plugin/dylib boundaries are concerns.

### `sources/desktop/qtbase/src/corelib/doc/src/objectmodel/object.qdoc`
- **Purpose**: Introductory “Object Model” page framing why Qt extends C++ object semantics for GUI/component systems.
- **Important symbols/configuration**: `QObject`, signals/slots, properties, events, timers, object trees, `QPointer`, dynamic cast link to meta-object docs.
- **Dependencies**: Conceptually depends on meta-object system (`moc`) and other core concept pages (events, ownership, i18n, custom types).
- **Integration role**: Serves as umbrella orientation page connecting foundational Qt runtime features.
- **Risks**:
  - Treating `QObject`-derived types as value types is incorrect (copy/assign disabled).
  - Identity concerns (name, parent tree, connections, dynamic properties) complicate naive cloning assumptions.
- **Study notes**: Core mental model is “QObject = identity object,” not plain C++ value object.

### `sources/desktop/qtbase/src/corelib/doc/src/objectmodel/objecttrees.qdoc`
- **Purpose**: Explains QObject parent-child ownership model and destruction behavior, including QWidget/QQuickItem nuances.
- **Important symbols/configuration**: `QObject::children()`, parent constructor argument, `QObject::dumpObjectTree()`, `QObject::dumpObjectInfo()`, `QQuickItem` visual parent vs object parent.
- **Dependencies**: Depends on QObject destructor semantics; references widget/quick classes and stack vs heap construction patterns.
- **Integration role**: Documents default memory-management strategy used pervasively in Qt UI/application architecture.
- **Risks**:
  - Stack allocation with late parent assignment can trigger double-destruction scenarios.
  - Confusing visual parent with QObject parent in Qt Quick can break ownership/layout expectations.
- **Study notes**: Safe pattern is consistent parent assignment at construction; be cautious with local-scope QObject trees.

### `sources/desktop/qtbase/src/corelib/doc/src/objectmodel/properties.qdoc`
- **Purpose**: Comprehensive specification of Qt property declaration, metadata attributes, runtime access, dynamic properties, and bindable integration.
- **Important symbols/configuration**: `Q_PROPERTY`, `READ/WRITE/RESET/NOTIFY`, `MEMBER`, `BINDABLE`, `REQUIRED`, `CONSTANT`, `FINAL/VIRTUAL/OVERRIDE`, `REVISION`, `DESIGNABLE/SCRIPTABLE/STORED/USER`, `Q_ENUM`, `Q_FLAG`, `Q_DECLARE_METATYPE`, `Q_CLASSINFO`, `QObject::setProperty()/property()`, `QMetaProperty`.
- **Dependencies**: Meta-object system + QVariant/QMetaType support; optional QML-facing semantics via revisions/required/bindable.
- **Integration role**: Authoritative contract page for how C++ APIs become introspectable, bindable, and tool/QML-consumable.
- **Risks**:
  - `setProperty()` returning `false` is ambiguous when creating dynamic properties.
  - Direct `MEMBER` mutation bypasses NOTIFY emission behavior expected by bindings.
  - `FINAL/VIRTUAL/OVERRIDE/REQUIRED` are not fully moc-enforced (tooling/runtime semantics may differ from compile-time assumptions).
  - Generated `WRITE default` from `BINDABLE` does not auto-emit `NOTIFY` unless explicitly wired.
- **Study notes**: Prefer accessor-based APIs for diagnostics/perf; register custom property types for QVariant transport and dynamic/meta usage.

### `sources/desktop/qtbase/src/corelib/doc/src/objectmodel/signalsandslots.qdoc`
- **Purpose**: Primary conceptual and practical guide to Qt signal-slot communication, connection styles, behavior, and pitfalls.
- **Important symbols/configuration**: `signals`, `slots`, `emit`, `QObject::connect()/disconnect()`, function-pointer syntax, `SIGNAL`/`SLOT` macros, `Qt::UniqueConnection`, queued connections, `qOverload`, `Q_SIGNALS/Q_SLOTS/Q_EMIT`, `QT_NO_KEYWORDS`, `QT_NO_SIGNALS_SLOTS_KEYWORDS`, `QObject::sender()`.
- **Dependencies**: Requires `QObject` + `Q_OBJECT` + moc-generated code; interacts with threading model via connection type/context object.
- **Integration role**: Defines Qt’s decoupled event/dataflow mechanism used by widgets, models, and app components.
- **Risks**:
  - Missing moc integration yields vtable/link errors and no runtime signal metadata.
  - String-based connect checks signatures only at runtime.
  - Lambda/functor captures can outlive dependencies if context/lifetimes are wrong.
  - Emissions during destruction (base destructor phase) can hit partially destroyed derived state.
  - Duplicate connections unless using `Qt::UniqueConnection`.
- **Study notes**: Prefer function-pointer connect syntax + explicit context object; disambiguate overloads with `qOverload`/`static_cast`; use `Q_SIGNALS/Q_SLOTS` in library APIs for keyword-compatibility.

