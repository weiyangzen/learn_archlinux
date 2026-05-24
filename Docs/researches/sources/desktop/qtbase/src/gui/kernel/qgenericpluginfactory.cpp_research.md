# Research: sources/desktop/qtbase/src/gui/kernel/qgenericpluginfactory.cpp

Source group: `group-014351-62e047dd0e9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/kernel/qevent.cpp`
- **Purpose:** Main implementation file for Qt GUI event types (`QInputEvent`, pointer/mouse/touch/keyboard/input-method/drag-drop/scroll/etc.), plus debug string formatting for events.
- **Important symbols/configuration:** `Q_IMPL_POINTER_EVENT` clone helper; many `QT_CONFIG(...)` and `QT_DEPRECATED_SINCE(...)` branches; `Q_IMPL_EVENT_COMMON` hooks; static layout assertions (`QMutableTouchEvent` vs `QTouchEvent`, etc.) guarding ABI assumptions.
- **Dependencies:** Public/private event headers, `QPointingDevicePrivate`, `QGuiApplicationPrivate`, platform integration (`qpa/qplatformintegration.h`, drag manager), `QShortcutPrivate`, logging/debug helpers.
- **Integration role:** Core event construction and state transitions used by event dispatch in QtGui; pointer grabbing APIs bridge to device-private active point state; debug `operator<<` is central for runtime diagnostics.
- **Risks:** Heavy ABI/layout coupling via bitfields/static_asserts; many deprecated constructors default global position from `QCursor::pos()` (historical behavior mismatch risk); pointer grabber lookups can fail if point not in active set; timestamp/velocity correctness depends on call order (`setTimestamp` after point updates).
- **Study notes:** Track modern API migration (`position()/scenePosition()/globalPosition()`), then follow `QGuiApplicationPrivate::process*Event` paths to see where these constructors and mutators are invoked.

### `sources/desktop/qtbase/src/gui/kernel/qevent.h`
- **Purpose:** Public declaration surface for QtGui event classes and APIs.
- **Important symbols/configuration:** Inheritance spine `QEvent -> QInputEvent -> QPointerEvent -> QSinglePointEvent`; extensive deprecation shims; event-specific state fields (including packed bitfields in `QSinglePointEvent`); feature-gated classes via `QT_CONFIG(...)`.
- **Dependencies:** QtCore event/types + QtGui device/point/region/window defs; optional `QKeySequence` for shortcuts.
- **Integration role:** Defines binary and source contracts consumed by widgets, Qt Quick, platform plugins, and application code.
- **Risks:** Protected/internal fields are size-sensitive; mixed legacy/new coordinate APIs can cause subtle bugs if old accessors are used; some semantics differ by platform (context menu trigger timing, wheel phase support).
- **Study notes:** Use this as the authoritative API map; compare with `qevent.cpp` for behavior and with `qevent_p.h` for internal mutation helpers.

### `sources/desktop/qtbase/src/gui/kernel/qevent_p.h`
- **Purpose:** Private extensions for event storage/mutation not exposed in public API.
- **Important symbols/configuration:** `QEventStorage<Event>` (stack-like optional event holder with placement-new); `QMutableTouchEvent`; `QMutableSinglePointEvent`.
- **Dependencies:** Private QtGui global header, public `qevent.h`, `QWindow`.
- **Integration role:** Enables internal event copying/editing without always heap-cloning; provides controlled mutation of protected members in event subclasses.
- **Risks:** Explicit warning: storing by concrete template type can slice polymorphic events; private API with no compatibility guarantee across Qt versions.
- **Study notes:** Useful for understanding internal event pipeline optimizations and why mutable wrappers exist despite mostly immutable public event interfaces.

### `sources/desktop/qtbase/src/gui/kernel/qeventpoint.cpp`
- **Purpose:** Implementation of `QEventPoint` state accessors and `QMutableEventPoint` mutation/update logic.
- **Important symbols/configuration:** Logging categories `qt.pointer.velocity`, `qt.pointer.eventpoint.detach`; explicit-sharing semantics; velocity computation in `setTimestamp()` using simple Kalman-like smoothing.
- **Dependencies:** `qeventpoint_p.h`, `qpointingdevice_p.h`.
- **Integration role:** Central per-contact state model for all pointer/touch/tablet flows; bridges transient event points with persistent device active-point storage.
- **Risks:** Copy-on-write detach discipline is critical (shared data can leak unintended mutations); timestamp assumptions in milliseconds; normalized coordinates divide by virtual geometry width (behavior depends on geometry validity).
- **Study notes:** Read `QMutableEventPoint::update()` and `setTimestamp()` closely; they encode lifecycle invariants (press/last/global position and velocity).

### `sources/desktop/qtbase/src/gui/kernel/qeventpoint.h`
- **Purpose:** Public `QEventPoint` API declaration with properties and compatibility accessors.
- **Important symbols/configuration:** Rich property set (positions, timestamps, pressure/rotation/ellipse/velocity, acceptance); `State` enum and flags; deprecated `QTouchEvent::TouchPoint`-compat methods.
- **Dependencies:** `QVector2D`, `QPointingDevice`, shared-data and metatype support.
- **Integration role:** Standard value object passed inside `QPointerEvent` and used by Qt Quick/widget input handling.
- **Risks:** API appears value-like but uses shared private data; callers can misread acceptance semantics (point-level acceptance meaningful mostly in Qt Quick).
- **Study notes:** Pair with private header to understand which fields are persistent across events versus per-dispatch localization.

### `sources/desktop/qtbase/src/gui/kernel/qeventpoint_p.h`
- **Purpose:** Private data layout and mutator utilities backing `QEventPoint`.
- **Important symbols/configuration:** `QEventPointPrivate` (all mutable state, timestamps, positions, grab/target/window refs); `QMutableEventPoint` setters + `update()/detach()/setTimestamp()`.
- **Dependencies:** Private QtGui global, public `qevent.h`, logging categories.
- **Integration role:** Internal contract for event synthesis/localization and device-state synchronization.
- **Risks:** Private ABI not stable; many direct field setters mean invariants rely on caller discipline; stores raw/weak object references (`QPointer`) that can null asynchronously.
- **Study notes:** This file is the quickest way to see full event-point state model in one place.

### `sources/desktop/qtbase/src/gui/kernel/qgenericplugin.cpp`
- **Purpose:** Minimal implementation of `QGenericPlugin` base class constructor/destructor and docs.
- **Important symbols/configuration:** Abstract `create()` contract (implemented by concrete plugins, exported via `Q_PLUGIN_METADATA`).
- **Dependencies:** `qgenericplugin.h`.
- **Integration role:** Base class used by generic plugin loading infrastructure (input/driver-style plugin families).
- **Risks:** None in code path itself; behavior entirely delegated to subclasses and factory loader.
- **Study notes:** Mostly documentation glue; real loading logic is in `QGenericPluginFactory` and `QFactoryLoader`.

### `sources/desktop/qtbase/src/gui/kernel/qgenericplugin.h`
- **Purpose:** Public declaration for generic plugin interface.
- **Important symbols/configuration:** IID macro `QGenericPluginFactoryInterface_iid`; abstract `QObject* create(const QString&, const QString&)`.
- **Dependencies:** Qt plugin/factory interface headers.
- **Integration role:** Contract that plugin binaries implement so factory loader can instantiate backend objects by key/spec.
- **Risks:** `create()` returns raw `QObject*` with type interpretation by caller; key/spec validation is plugin-defined.
- **Study notes:** Check plugin metadata JSON keys and factory key matching behavior to understand runtime selection.

### `sources/desktop/qtbase/src/gui/kernel/qgenericpluginfactory.cpp`
- **Purpose:** Runtime plugin discovery and instantiation for generic plugins.
- **Important symbols/configuration:** Global loader `gpLoader` with IID + `"/generic"` path, case-insensitive matching; `qLoadPlugin` usage; key list dedup from loader key map.
- **Dependencies:** `QFactoryLoader` private API, `QGenericPlugin`, `QGuiApplication` include context.
- **Integration role:** Entry point apps/framework code call to enumerate plugin keys and instantiate plugin-backed objects.
- **Risks:** Key normalization (`toLower`) can hide collisions; dedup uses linear `contains` loop; depends on plugin metadata correctness.
- **Study notes:** Follow `QFactoryLoader::keyMap()` and `qLoadPlugin` templates for full loading/error behavior.

### `sources/desktop/qtbase/src/gui/kernel/qgenericpluginfactory.h`
- **Purpose:** Public static facade for generic plugin operations.
- **Important symbols/configuration:** `keys()` and `create()` static APIs.
- **Dependencies:** Basic QtGui/QtCore string list types.
- **Integration role:** Thin public API layer over factory implementation; used by consumers that need available plugin drivers and instance creation.
- **Risks:** No type-safe return beyond `QObject*`; caller must cast/validate.
- **Study notes:** Combine with implementation file to see that it is intentionally lightweight and loader-backed.

