# Research: sources/desktop/qtbase/src/corelib/kernel/qobject_impl.h

Source group: `group-014223-450bc84e15bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/src/corelib/kernel/qobject.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/corelib/kernel/qobject.cpp)
- **Purpose**: Core runtime implementation of `QObject`: lifecycle, parent/child ownership, thread affinity moves, event dispatch entrypoints, signal-slot connect/disconnect/emit, queued call packaging, dynamic properties, and debug/introspection helpers.
- **Important symbols/config**: `QObjectPrivate::ConnectionData`, `Connection`, `doActivate()`, `queued_activate()`, `QMetaObjectPrivate::connect/disconnect`, `QObject::moveToThread`, `QObject::deleteLater`, `QMetaCallEvent`/`QQueuedMetaCallEvent`, `signalSlotLock()` mutex pool, tracepoints (`Q_TRACE_POINT`), logging categories (`lcConnect`, `lcConnectSlotsByName`), `QAbstractDeclarativeData` hooks.
- **Dependencies**: Strongly coupled to `qobject_p.h`, `qmetaobject_p.h`, `QThreadData/QThreadPrivate`, `QCoreApplication` posted-event machinery, `QAbstractEventDispatcher` timers, meta-type system (`QMetaType`) for queued argument copying.
- **Integration role**: This is the behavioral engine behind APIs declared in `qobject.h`; all string-based/PMF/functor connect paths converge here, and all signal emission eventually runs through `QMetaObject::activate`.
- **Risks**: High concurrency complexity (ordered dual-locking, orphan connection reclamation, lock dropping around user code), cross-thread misuse warnings (`setParent`, timers, `moveToThread`), queued connection failure for unregistered arg types, destructor-time disconnect cascades, and reentrancy hazards in `connectNotify`/`disconnectNotify`.
- **Study notes**: Trace key flows end-to-end:  
  1. connect: `QObject::connect* -> QMetaObjectPrivate::connect -> QObjectPrivate::addConnection`  
  2. emit: `QMetaObject::activate -> doActivate -> direct call or queued_activate`  
  3. teardown: `QObject::~QObject -> remove/disconnect loops -> cleanOrphanedConnections`.

### [sources/desktop/qtbase/src/corelib/kernel/qobject.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/corelib/kernel/qobject.h)
- **Purpose**: Public `QObject` interface and inline/template surface: object model API, event/filter hooks, connect/disconnect overloads, child discovery helpers, property APIs, thread/timer APIs, and `QSignalBlocker`.
- **Important symbols/config**: `QObjectData` bitfields (`isWidget`, `blockSig`, `deleteLaterCalled`, etc.), `QObject` signals (`destroyed`, `objectNameChanged`), PMF/functor `connect` templates, `disconnectImpl/connectImpl`, `QT_CORE_REMOVED_SINCE(...)` compatibility gates, `QT_NO_CONTEXTLESS_CONNECT`, `QT_CONFIG(regularexpression)`.
- **Dependencies**: `qobjectdefs.h` meta machinery, `qobject_impl.h` compile-time type helpers, `QBindingStorage`/bindable property support, `QMetaMethod/QMetaObject` introspection interfaces.
- **Integration role**: ABI/API contract layer; most heavy logic is delegated to `qobject.cpp` and `QObjectPrivate`, while templates enforce compile-time argument compatibility and `Q_OBJECT` presence.
- **Risks**: API subtleties: context-less functor connect is direct-connection prone; `setProperty` returning `false` for dynamic properties is intentional but easy to misread; thread-sensitive methods (`moveToThread`, timer APIs) must follow affinity rules.
- **Study notes**: Separate “inline policy” from “runtime mechanics”: headers enforce types and route calls; implementation file handles locking, event queues, and connection storage.

### [sources/desktop/qtbase/src/corelib/kernel/qobject_impl.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/corelib/kernel/qobject_impl.h)
- **Purpose**: Internal template utilities for PMF/functor connects, specifically compile-time generation of queued-connection type ID arrays.
- **Important symbols/config**: `QtPrivate::TypesAreDeclaredMetaType`, `ConnectionTypes<List<...>>`, `QMetaTypeId2<Arg>::Defined` gate.
- **Dependencies**: Qt private template meta-programming types (`List<>`, `QMetaTypeId2`, `QMetaTypeIdHelper`) from the `QtPrivate` ecosystem.
- **Integration role**: Supplies `types` arrays used by header-level `connect` templates (`qobject.h` / `qobject_p.h`) so queued/blocking-queued calls can marshal arguments safely.
- **Risks**: If any argument type is not declared as a metatype, `types()` yields `nullptr`; queued delivery then depends on runtime fallback/registration path and may fail with connect-time/runtime warnings.
- **Study notes**: Small file but critical: it is the compile-time bridge between C++ signatures and Qt meta-type transport.

### [sources/desktop/qtbase/src/corelib/kernel/qobject_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/corelib/kernel/qobject_p.h)
- **Purpose**: Private/internal `QObject` infrastructure declarations: `QObjectPrivate`, extra state, internal connect/disconnect APIs, queued meta-call event types, dynamic meta-object interfaces, and test/QML hooks.
- **Important symbols/config**: `QObjectPrivate::ExtraData`, `threadData`/`connections` atomics, `QSignalSpyCallbackSet`, `QAbstractDeclarativeData` function pointers, `QAbstractMetaCallEvent` + `QMetaCallEvent` + `QQueuedMetaCallEvent`, `QDynamicMetaObjectData`, `QObjectPrivateVersion` enum/versioning macro logic.
- **Dependencies**: Private QtCore headers (`qglobal_p.h`, `qproperty_p.h`, functional tools), public `QObject` API, event system, QML/declarative integration points.
- **Integration role**: Structural contract for `qobject.cpp`; defines data layout and helper classes used by core runtime and by nearby internals (widgets/application/file dialog per header warning).
- **Risks**: Explicitly non-stable private API; version-sensitive details (Qt 6/7 branches), atomic/thread ordering assumptions, and event object ownership/lifetime rules (especially blocking queued calls with `QLatch`) are easy to misuse outside intended internals.
- **Study notes**: Read alongside `qobject.cpp`: declarations here map directly to connection lifecycle, thread moves, and queued call memory management implementations there.

