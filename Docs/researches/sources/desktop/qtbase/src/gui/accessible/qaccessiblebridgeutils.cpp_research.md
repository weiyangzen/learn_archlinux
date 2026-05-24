# Research: sources/desktop/qtbase/src/gui/accessible/qaccessiblebridgeutils.cpp

Source group: `group-014282-25e2a44cad96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessible.cpp`
- **Purpose:** Core implementation for Qt accessibility runtime: interface lookup/caching, event dispatch, activation observers, text-boundary helpers, default interface behavior, and shared action-localization logic.
- **Important symbols/config:** `QAccessible::queryAccessibleInterface`, `QAccessible::updateAccessibility`, `QAccessible::isActive/setActive/setRootObject`, global loaders (`acLoader`), global registries (`qAccessibleFactories`, `qAccessiblePlugins`, observers), `QAccessible::qAccessibleTextBoundaryHelper`, `QAccessibleEvent::uniqueId/accessibleInterface`.
- **Dependencies:** `QAccessibleCache`, `QAccessiblePlugin`, `QPlatformAccessibility`, `QFactoryLoader`, `QMetaObjectPrivate`, `QTextBoundaryFinder`, `QTextCursor`, Qt logging.
- **Integration role:** Central bridge between app-side accessible objects and platform backends; everything else (cache, plugins, platform adapters, object wrappers) plugs into this dispatch/control path.
- **Risks:** Interface resolution during object construction can cache overly generic interfaces (explicitly documented); global mutable state + post routines require lifecycle discipline; boundary parsing is complex and offset-sensitive (`-1/-2` conventions); event child-index misuse logs warnings and can drop events.
- **Study notes:** This file defines most behavioral contracts (not just declarations). Read together with `qaccessible_base.h` (types) and `qaccessiblecache.cpp` (lifetime/ID semantics).

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessible.h`
- **Purpose:** Public API declarations for accessibility interfaces and event classes layered on top of `QAccessible` enums/types.
- **Important symbols/config:** `QAccessibleInterface` and specialized interfaces (`Text`, `Value`, `Action`, `Table`, etc.); concrete event classes (`QAccessibleText*Event`, `QAccessibleValueChangeEvent`, etc.); `QAccessibleInterface_iid`.
- **Dependencies:** Includes `qaccessible_base.h`; relies on QtCore/QtGui object/value/container types.
- **Integration role:** Primary contract for accessible implementations and AT-facing event construction in higher-level widgets/app code.
- **Risks:** Uses `reinterpret_cast` in `interface_cast` helpers (implementers must return correct sub-interface); `QAccessibleEvent` union (`m_child`/`m_uniqueId`) depends on correct constructor/use pattern.
- **Study notes:** Constructor assertions enforce that specialized event types must use specialized subclasses.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessible_base.h`
- **Purpose:** Base type container for `QAccessible` enums, state bitfield, factory/update handler typedefs, and static control APIs.
- **Important symbols/config:** `Event`, `Role`, `State`, `Text`, `RelationFlag`, `InterfaceType`, `TextBoundaryType`, `Attribute`, `AnnouncementPoliteness`; `QT_CONFIG(accessibility)` gate.
- **Dependencies:** Minimal QtCore object defs + C string ops for state initialization/comparison.
- **Integration role:** Canonical ABI/API definitions consumed by `qaccessible.h` and implementation files; aligns Qt roles/events with MSAA/IA2 identifiers.
- **Risks:** Bitfield layout and `memcmp` equality rely on representation guarantees (`static_assert` present); enum compatibility matters for platform mappings.
- **Study notes:** `State` is intentionally compact and cross-backend-oriented; reserved bits preserve future expansion room.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessiblebridge.cpp`
- **Purpose:** Minimal implementation file for bridge and bridge-plugin base classes (mostly lifecycle + docs).
- **Important symbols/config:** `QAccessibleBridge::~QAccessibleBridge`, `QAccessibleBridgePlugin` ctor/dtor.
- **Dependencies:** `qaccessiblebridge.h`, `QT_CONFIG(accessibility)`.
- **Integration role:** Defines plugin-side extension point for non-default accessibility backends.
- **Risks:** No logic-heavy risk here; risk is mainly in downstream bridge implementations.
- **Study notes:** Useful as API intent documentation rather than behavior source.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessiblebridge.h`
- **Purpose:** Public declarations for accessibility backend bridge interface and plugin interface.
- **Important symbols/config:** `QAccessibleBridge` (`setRootObject`, `notifyAccessibilityUpdate`), `QAccessibleBridgePlugin::create`, IID `QAccessibleBridgeFactoryInterface_iid`.
- **Dependencies:** Qt plugin/factory headers; forward declarations for interface/event.
- **Integration role:** Contract that `QPlatformAccessibility` uses to fan out events to loaded bridge implementations.
- **Risks:** Bridge implementers must preserve event/object lifetime assumptions from core.
- **Study notes:** Kept intentionally small to stabilize plugin ABI.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessiblebridgeutils.cpp`
- **Purpose:** Utility helpers for bridge layers: action availability/execution and stable accessible identifier generation.
- **Important symbols/config:** `effectiveActionNames`, `performEffectiveAction`, `accessibleId`.
- **Dependencies:** `QAccessibleActionInterface`, `QAccessibleValueInterface`, QVariant numeric conversion/meta-type checks.
- **Integration role:** Gives bridges uniform behavior even when objects expose value interfaces but omit explicit increase/decrease actions.
- **Risks:** Fallback step-size heuristic `(max-min)/10` is intentionally arbitrary; numeric conversion failures silently return false.
- **Study notes:** `accessibleId` prefers explicit `Identifier`, otherwise builds parent-chain dotted ID from `objectName`/class names.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessiblebridgeutils_p.h`
- **Purpose:** Private header exposing bridge utility functions to internal Qt code.
- **Important symbols/config:** Declarations for `effectiveActionNames`, `performEffectiveAction`, `accessibleId`; private API warning.
- **Dependencies:** Private gui global header + `qaccessible.h`.
- **Integration role:** Internal sharing point for platform bridge implementations.
- **Risks:** Private header can change without compatibility guarantees.
- **Study notes:** Not for application use; version-coupled with Qt internals.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessiblecache.cpp`
- **Purpose:** Runtime cache for mapping objects/interfaces/IDs and handling destruction/event sequencing.
- **Important symbols/config:** Singleton `QAccessibleCache::instance`, maps `idToInterface/interfaceToId/objectToId`, `acquireId`, `insert`, `deleteInterface`, `objectDestroyed`, `sendObjectDestroyedEvent`.
- **Dependencies:** `qaccessiblecache_p.h`, `QGuiApplicationPrivate`, logging categories.
- **Integration role:** Ensures stable IDs for AT clients and centralizes cleanup/event emission on object/interface teardown.
- **Risks:** Complex destruction ordering; duplicate entries per object/metaobject are intentional and must be handled correctly; ID space wrap-around logic must avoid collisions.
- **Study notes:** Key design point is metaobject-aware `QMultiHash` to handle pre/post-construction interface specialization.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessiblecache_mac.mm`
- **Purpose:** macOS-specific cache extension mapping Qt accessible IDs to Cocoa accessibility elements.
- **Important symbols/config:** `insertElement`, `removeAccessibleElement`, `elementForId`; Objective-C retain/release/invalidate behavior.
- **Dependencies:** `qaccessiblecache_p.h`, ObjC runtime declarations via `QT_DECLARE_NAMESPACED_OBJC_INTERFACE`.
- **Integration role:** Synchronizes Qt-side interface lifecycle with native macOS accessibility element lifecycle.
- **Risks:** Manual retain/release + invalidation ordering can cause stale native elements if misused.
- **Study notes:** Called from generic cache deletion path under `Q_OS_APPLE`.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessiblecache_p.h`
- **Purpose:** Private declarations for cache internals and `QAccessibleObjectDestroyedEvent`.
- **Important symbols/config:** `QAccessibleCache` methods/state; multi-constructor destroyed event variants (object, interface, raw ID).
- **Dependencies:** Qt private global headers, QObject/QHash, `qaccessible.h`.
- **Integration role:** Internal API boundary used by core accessibility runtime and platform-specific cache code.
- **Risks:** Private ABI only; raw-ID destroyed events rely on correct upstream ID validity.
- **Study notes:** `objectToId` stores `(Id, QMetaObject*)` pairs, not just object pointer.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessiblehelper.cpp`
- **Purpose:** Shared helper implementations for accelerator text cleanup and QTextCursor-based text boundary extraction.
- **Important symbols/config:** `qt_accStripAmp`, `qt_accTextBeforeOffsetHelper`, `qt_accTextAfterOffsetHelper`, `qt_accTextAtOffsetHelper`.
- **Dependencies:** `qaccessiblehelper_p.h`, `QTextCursor`, `QAccessible::qAccessibleTextBoundaryHelper`.
- **Integration role:** Reusable logic for accessible text providers to keep offset/boundary behavior consistent.
- **Risks:** Offset positioning assumptions are strict; callers must supply valid cursor/document context.
- **Study notes:** `qt_accStripAmp` preserves escaped ampersands (`&&`) while removing mnemonic marker.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessiblehelper_p.h`
- **Purpose:** Private header declaring internal accessibility helper functions.
- **Important symbols/config:** Exported helper signatures for text boundary and mnemonic processing.
- **Dependencies:** `QString`, `qaccessible.h`, QtGui globals.
- **Integration role:** Internal utility interface for accessible implementations across modules.
- **Risks:** Private header instability across Qt versions.
- **Study notes:** Directly pairs with `qaccessiblehelper.cpp`; not intended as public extension API.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessibleobject.cpp`
- **Purpose:** Base accessible object wrapper for `QObject`, plus application-root accessible implementation.
- **Important symbols/config:** `QAccessibleObject` validity/object/childAt defaults; `QAccessibleApplication` child enumeration via top-level windows, focus child, app text/role/state.
- **Dependencies:** `QGuiApplication`, `QWindow`, `QPointer`, `QAccessible::queryAccessibleInterface`.
- **Integration role:** Default accessible fallback and root node when queried object is `qApp`.
- **Risks:** `childAt` linearly scans children (performance for large trees); relies on child interfaces being valid/live.
- **Study notes:** `QAccessibleApplication` ignores popup windows in top-level enumeration.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessibleobject.h`
- **Purpose:** Declarations for `QAccessibleObject` and `QAccessibleApplication`.
- **Important symbols/config:** Overridden core interface methods, protected destructor for base object class.
- **Dependencies:** `qaccessible.h`, QtGui globals.
- **Integration role:** Shared base for non-widget accessible implementations and root app accessible.
- **Risks:** Inheritors must still implement navigation/state/role/text semantics correctly.
- **Study notes:** `QAccessibleObject` intentionally supplies only minimal default behavior.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessibleplugin.cpp`
- **Purpose:** Base class implementation for accessibility interface plugins.
- **Important symbols/config:** `QAccessiblePlugin` ctor/dtor; documented `create(key, object)` contract.
- **Dependencies:** `qaccessibleplugin.h`, `qaccessible.h`.
- **Integration role:** Plugin-side source for object-class-specific accessible interface providers consumed by `QAccessible::queryAccessibleInterface`.
- **Risks:** Logic risk is in concrete plugin implementations, not this base.
- **Study notes:** Loaded lazily through `QFactoryLoader` in core.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qaccessibleplugin.h`
- **Purpose:** Public declaration of accessibility plugin interface.
- **Important symbols/config:** IID `QAccessibleFactoryInterface_iid`, pure virtual `create`.
- **Dependencies:** Qt factory interface headers + `qaccessible.h`.
- **Integration role:** ABI contract for loading class-keyed accessibility providers.
- **Risks:** Key matching is case-sensitive; plugin/key mismatches lead to missing accessibility wrappers.
- **Study notes:** Thin API designed for dynamic extension without hard dependency on widget classes.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qplatformaccessibility.cpp`
- **Purpose:** QPA-layer coordinator that loads bridge plugins and forwards root/events to active bridges; tracks global accessibility active state notifications.
- **Important symbols/config:** global `bridgeloader` and `bridges`; `notifyAccessibilityUpdate`, `setRootObject`, `initialize`, `cleanup`, `setActive`, `clearActiveNotificationState`.
- **Dependencies:** `QFactoryLoader`, `QAccessibleBridgePlugin`, `QAccessible::queryAccessibleInterface`, optional-state tracking for observer notifications.
- **Integration role:** Platform integration pivot between Qt core accessibility events and concrete bridge backends.
- **Risks:** `initialize()` uses static non-atomic guard (`// ### not atomic`), so thread-safety depends on call context; bridge list is global mutable state.
- **Study notes:** Observer notifications are de-duplicated via `m_activeNotificationState` and can be forced by `clearActiveNotificationState`.

## FILE: `sources/desktop/qtbase/src/gui/accessible/qplatformaccessibility.h`
- **Purpose:** QPA API declaration for platform accessibility integration class.
- **Important symbols/config:** virtual lifecycle and forwarding methods (`initialize`, `cleanup`, `setRootObject`, `notifyAccessibilityUpdate`), active-state API.
- **Dependencies:** `qaccessible.h`, `std::optional`.
- **Integration role:** Interface implemented/used by platform integration to expose AT backend capabilities.
- **Risks:** Marked as QPA/private-style API; source/binary compatibility for app code is not guaranteed.
- **Study notes:** Stores only global active and “notification already sent” state; backend-specific logic lives in subclasses/plugins.

