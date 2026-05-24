# Research: sources/desktop/qtbase/src/gui/accessible/linux/qspi_struct_marshallers.cpp

Source group: `group-014283-e9fdf95bd279`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/atspiadaptor.cpp`
- **Purpose:** Core AT-SPI bridge implementation (`QDBusVirtualObject`) that maps Qt `QAccessibleInterface` objects/events to AT-SPI DBus interfaces, methods, and signals.
- **Important symbols/config:** `AtSpiAdaptor`, `notify()`, `handleMessage()`, `introspect()`, `accessibleInterface()/componentInterface()/textInterface()/...`; many `sendObject_*`/`sendWindow_*` bitfields drive event emission; compatibility defines for older AT-SPI (`ATSPI_COORD_TYPE_PARENT`, live politeness constants).
- **Dependencies:** Qt accessibility stack (`QAccessible*` interfaces/events), QtDBus, `QAtSpiDBusConnection`, `QSpiApplicationAdaptor`, constant/state mappers, struct marshallers, match-rule matcher.
- **Integration role:** Main request dispatcher for incoming DBus calls; main publisher of outgoing AT-SPI events from Qt accessibility notifications; owns app-level adaptor for focus/window/key event flow.
- **Risks:** `updateEventListeners()` only sets flags, never visibly clears stale ones before recompute; synchronous `registerApplication()` wait may block; destruction event uses `childIndex = -1` (explicit FIXME); partial AT-SPI coverage (many events/methods unimplemented); relies on negative `QAccessible::Id` encoding in object path.
- **Study notes:** Read with `atspiadaptor_p.h` first, then trace lifecycle: ctor -> listener registration -> `handleMessage()` dispatch -> `notify()` event fan-out.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/atspiadaptor_p.h`
- **Purpose:** Private interface contract for `AtSpiAdaptor`.
- **Important symbols/config:** Interface handler methods per AT-SPI facet, static helpers for path/state/geometry/attribute mapping, extensive event subscription bitfields, `QT_REQUIRE_CONFIG(accessibility)`.
- **Dependencies:** `QDBusVirtualObject`, AT-SPI headers, private DBus/marshalling/matcher headers.
- **Integration role:** Defines the internal API surface used by bridge and generated DBus adaptors.
- **Risks:** Very large class surface and many bitfields increase maintenance complexity; private header stability explicitly not guaranteed.
- **Study notes:** Use as method index when navigating large `.cpp`.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/dbusconnection.cpp`
- **Purpose:** Establishes and manages connection to the accessibility bus (`org.a11y.Bus`) and emits enabled-state changes.
- **Important symbols/config:** `QAtSpiDBusConnection`, env overrides `AT_SPI_BUS_ADDRESS` and `QT_LINUX_ACCESSIBILITY_ALWAYS_ON`; optional XCB-native address fallback.
- **Dependencies:** Session bus, generated `OrgA11yStatusInterface` + DBus properties interface, `QDBusServiceWatcher`, `QGuiApplication` platform integration.
- **Integration role:** Gatekeeper for bridge activation; `enabledChanged(bool)` drives creation/activation of AT-SPI bridge components.
- **Risks:** Async callback timing/order sensitivity; root/X11 fallback is platform-specific; `serviceUnregistered()` exists but connection to watcher unregistration is not shown in this snippet.
- **Study notes:** Trace `checkEnabledState()` paths for startup race handling.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/dbusconnection_p.h`
- **Purpose:** Private declaration for accessibility DBus connection manager.
- **Important symbols/config:** `enabledChanged` signal, slots for bus address discovery/state checks/error handling, internal members for watcher/interfaces/connection.
- **Dependencies:** QtCore/QtDBus + generated bus/properties adaptors.
- **Integration role:** Shared service object consumed by `QSpiAccessibleBridge`.
- **Risks:** Private API; subtle lifecycle coupling with generated DBus interface objects.
- **Study notes:** Pair with `.cpp` to understand when `m_enabled` flips versus when bus is actually connected.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/qspi_constant_mappings.cpp`
- **Purpose:** Converts between Qt accessibility state/relation models and AT-SPI bit/enum representations.
- **Important symbols/config:** `spiStatesFromQState`, `spiStateSetFromSpiStates`, `spiStatesFromSpiStateSet`, `qAccessibleRelationToAtSpiRelation`.
- **Dependencies:** `QAccessible::State`, AT-SPI constants.
- **Integration role:** Used by adaptor request handlers and match logic to expose AT-SPI-compatible state and relations.
- **Risks:** Partial mapping by design (many Qt flags ignored); relation mapping direction is intentionally inverted and easy to regress.
- **Study notes:** Keep spec-side checks for AT-SPI state semantics when extending mappings.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/qspi_constant_mappings_p.h`
- **Purpose:** Private constants/helpers for AT-SPI DBus naming and state bit operations.
- **Important symbols/config:** missing-interface defines (`ATSPI_DBUS_INTERFACE_EVENT_WINDOW/FOCUS`), object path constants, `RoleNames`, `setSpiStateBit/unsetSpiStateBit`.
- **Dependencies:** AT-SPI constants, marshaller types, `QAccessible`.
- **Integration role:** Shared glue header for adaptor/bridge/matcher code.
- **Risks:** Hardcoded DBus strings/constants must remain aligned with AT-SPI consumers.
- **Study notes:** Central place for cross-file AT-SPI constant assumptions.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/qspi_struct_marshallers.cpp`
- **Purpose:** DBus marshalling/unmarshalling operators for custom QSpi structs and metatype registration.
- **Important symbols/config:** `operator<<` / `operator>>` for cache item/object ref/action/event listener/relation/device event/match rule; `qSpiInitializeStructTypes()`.
- **Dependencies:** QtDBus metatype system, AT-SPI constants, custom structs.
- **Integration role:** Required serialization layer for AT-SPI method args/results and signals.
- **Risks:** `QSpiMatchRule` field order between marshal/unmarshal is nontrivial and easy to misalign with DBus signature; any mismatch breaks collection queries silently.
- **Study notes:** Verify tuple ordering against introspection signatures before changing struct fields.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/qspi_struct_marshallers_p.h`
- **Purpose:** Defines QSpi DBus payload structs/aliases and metatype declarations.
- **Important symbols/config:** `QSpiObjectReference`, cache/action/listener/relation/text-range/device-event/match-rule structs, extern metatype decls.
- **Dependencies:** QtCore containers, QtDBus argument/object-path types.
- **Integration role:** Shared type contract across adaptor, bridge, cache, device-event control.
- **Risks:** ABI/layout and DBus schema coupling; comments indicate some performance debt (`QSpiObjectReference` not CoW).
- **Study notes:** Use as canonical schema reference for AT-SPI DBus payloads in this module.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/qspiaccessiblebridge.cpp`
- **Purpose:** Platform accessibility bridge entry point that activates AT-SPI support and wires core components.
- **Important symbols/config:** `QSpiAccessibleBridge`, `enabledChanged()`, `updateStatus()`, large static `RoleMapping map[]`, `initializeConstantMappings()`.
- **Dependencies:** `QAtSpiDBusConnection`, `AtSpiAdaptor`, `QSpiDBusCache`, `DeviceEventControllerAdaptor`, Qt platform integration/private GUI internals.
- **Integration role:** Orchestrator: when enabled, registers DBus objects, initializes type mappings, forwards Qt accessibility updates to `AtSpiAdaptor`.
- **Risks:** One-time setup path only shown for activation (teardown/deactivation behavior minimal here); role-map completeness relies on assert and duplicate-role exception logic.
- **Study notes:** Startup path is essential: connection enabled -> `setActive(true)` -> `updateStatus()` alloc/register components.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/qspiaccessiblebridge_p.h`
- **Purpose:** Private declaration of bridge class and role-mapping storage.
- **Important symbols/config:** `QSpiAccessibleBridge : QObject, QPlatformAccessibility`, `SpiRoleMapping`, `notifyAccessibilityUpdate()` override.
- **Dependencies:** Qt platform accessibility API, DBus connection type, hash map.
- **Integration role:** Defines the object Qt platform integration uses as Linux AT-SPI accessibility backend.
- **Risks:** Private API and mixed QObject/platform base behavior can complicate lifecycle assumptions.
- **Study notes:** Best read with `.cpp` to see activation and singleton lookup patterns (`instance()`).

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/qspiapplicationadaptor.cpp`
- **Purpose:** Application-level event filter that forwards window activation and keyboard events toward AT-SPI device event controller.
- **Important symbols/config:** `sendEvents(bool)`, `eventFilter()`, `QSpiDeviceEvent` filling, `NotifyListenersSync` callback, queued `QKeyEvent` replay/drop behavior.
- **Dependencies:** Qt event system, DBus, AT-SPI device event controller interface, optional XCB keymask constants.
- **Integration role:** Bridges runtime user input/window focus to AT-SPI listeners; connected to `AtSpiAdaptor::windowActivated`.
- **Risks:** Key event interception is timing-sensitive; callback timeout and queue handling can affect input latency; some key-name mappings are ad hoc (e.g., keypad variants).
- **Study notes:** Important control flow: intercept -> DBus sync notify -> if consumed, drop queued key; else repost to app.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/qspiapplicationadaptor_p.h`
- **Purpose:** Private declaration for app event adaptor.
- **Important symbols/config:** `windowActivated` signal, event-filter override, queued `(QObject*, QKeyEvent*)` buffer.
- **Dependencies:** QtCore queue/pointer, QtDBus connection/message/error types.
- **Integration role:** Lightweight helper owned by `AtSpiAdaptor` for app-level event forwarding.
- **Risks:** Manual event object lifetime management via raw pointer queue.
- **Study notes:** Keep in mind this class is only active when listeners are present (`sendEvents(true)`).

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/qspidbuscache.cpp`
- **Purpose:** Exposes AT-SPI cache DBus object and related signals.
- **Important symbols/config:** `QSpiDBusCache`, `AddAccessible`, `RemoveAccessible`, `GetItems()` currently returns empty array.
- **Dependencies:** DBus cache adaptor, struct marshallers.
- **Integration role:** Registered by bridge at `/org/a11y/atspi/cache`; currently mostly stubbed.
- **Risks:** Empty `GetItems()` and minimal cache maintenance may reduce AT-SPI client performance/compat vs expectations.
- **Study notes:** Comments explicitly document intentional partial implementation.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/qspidbuscache_p.h`
- **Purpose:** Private cache interface declaration.
- **Important symbols/config:** methods/signals mirroring AT-SPI cache API (`GetItems`, add/remove signals).
- **Dependencies:** QObject + marshaller types.
- **Integration role:** Type contract for cache adaptor registration and signal emission.
- **Risks:** Private API and intentionally incomplete behavior.
- **Study notes:** Small file; mostly structural.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/qspimatchrulematcher.cpp`
- **Purpose:** Evaluates AT-SPI `QSpiMatchRule` against Qt accessible nodes for collection queries.
- **Important symbols/config:** `QSpiMatchRuleMatcher` ctor decodes role bitsets and interface names; `matchRoles/states/interfaces/attributes`; supports `MATCH_ALL/ANY/NONE/EMPTY`.
- **Dependencies:** `AtSpiAdaptor::getAttributes/accessibleInterfaces/getRole`, state conversion helpers, AT-SPI collection enums.
- **Integration role:** Used by `AtSpiAdaptor::collectionInterface(GetMatches)` during descendant traversal.
- **Risks:** Correctness depends on DBus-unmarshalled match-rule field ordering and exact interface-name normalization (`org.a11y.atspi.` prefix); potential perf cost from repeated interface/attribute extraction.
- **Study notes:** Newer file (2025) that formalizes collection matching previously missing; good candidate for focused tests.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/qspimatchrulematcher_p.h`
- **Purpose:** Private matcher declaration and stored rule representation.
- **Important symbols/config:** stores states/attrs/role-set/interface-list + match types; `match(QAccessibleInterface&)`.
- **Dependencies:** marshaller rule type, `QAccessible`, AT-SPI constants, STL `unordered_set`.
- **Integration role:** Utility class consumed by collection handler logic.
- **Risks:** Any AT-SPI enum/schema evolution must be mirrored in field decoding/match semantics.
- **Study notes:** Keep header/data layout aligned with marshalling and constructor logic in `.cpp`.

