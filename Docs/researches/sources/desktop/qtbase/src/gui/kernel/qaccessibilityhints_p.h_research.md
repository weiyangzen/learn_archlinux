# Research: sources/desktop/qtbase/src/gui/kernel/qaccessibilityhints_p.h

Source group: `group-014350-89d2d60aef2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/kernel/qaccessibilityhints.cpp`
- Purpose: Implements `QAccessibilityHints` runtime behavior and private state updates for accessibility preferences (contrast, motion).
- Important symbols/config: `QAccessibilityHintsPrivate::updateContrastPreference`, `updateMotionPreference`, `get`; emits `contrastPreferenceChanged` and `motionPreferenceChanged` only on value change.
- Dependencies: `QObject`/event system, d-pointer macros (`Q_D`, `Q_Q`), enums `Qt::ContrastPreference` and `Qt::MotionPreference`.
- Integration role: Backend-facing mutators in private class feed public read-only properties used via `QStyleHints::accessibility`.
- Risks: Silent no-op if same value can hide redundant platform updates by design; `event()` currently pass-through, so future custom events must be added carefully.
- Study notes: Pattern is canonical Qt private/public split; signal emission is edge-triggered, not level-triggered.

## `sources/desktop/qtbase/src/gui/kernel/qaccessibilityhints.h`
- Purpose: Public API surface for platform accessibility hints in QtGui.
- Important symbols/config: `Q_PROPERTY` entries with revisions (`contrastPreference` since 6.10, `motionPreference` since 6.12); signals for both properties.
- Dependencies: `QtGui` global exports and `QObject`.
- Integration role: Consumer-facing object likely exposed through style hints; applications read preferences and subscribe to change signals.
- Risks: No setters in public API, so external mutation impossible by design; behavior depends on platform integration updating private side.
- Study notes: API is intentionally minimal and read-mostly.

## `sources/desktop/qtbase/src/gui/kernel/qaccessibilityhints_p.h`
- Purpose: Internal storage and update helpers for `QAccessibilityHints`.
- Important symbols/config: `QAccessibilityHintsPrivate` fields default to `NoPreference`; static `get()` accessor; “not part of API” warning.
- Dependencies: `QObjectPrivate` internals and public header.
- Integration role: Bridge where platform/style internals can push preference changes and trigger public signals.
- Risks: Private ABI may change; direct internal consumers must track Qt version.
- Study notes: Defaults indicate safe fallback when OS preference is unavailable.

## `sources/desktop/qtbase/src/gui/kernel/qaction.cpp`
- Purpose: Core implementation of `QAction` state, signaling, shortcuts, visibility/enabled logic, activation behavior, and menu/text metadata.
- Important symbols/config: `QAPP_CHECK` guard for app initialization; `QActionPrivate::sendDataChanged`; shortcut registration via `QShortcutMap`; `activate(ActionEvent)` semantics; tri-state-ish menu visibility flags (`iconVisibleInMenu`, `shortcutVisibleInContextMenu` with `-1` default policy).
- Dependencies: `QGuiApplicationPrivate`, `QShortcutMap` (conditional on `QT_CONFIG(shortcut)`), `QActionGroup`, `QCoreApplication` events, `QPointer` safety guards.
- Integration role: Central command abstraction used by menus/toolbars/widgets and action groups; propagates `QEvent::ActionChanged` to associated objects.
- Risks: Behavior depends on app lifecycle and platform shortcut map; subtle enabled/visible/group interactions can cause unexpected non-triggering; event-path shortcut handling assumes shortcut ID ownership.
- Study notes: Key design is state changes funnel through `sendDataChanged()` + targeted notifier signals, with reentrancy guarded by `QPointer`.

## `sources/desktop/qtbase/src/gui/kernel/qaction.h`
- Purpose: Public `QAction` interface and Qt property model.
- Important symbols/config: Large `Q_PROPERTY` surface (checkable/checked/enabled/visible/text/icon/etc.); `MenuRole`, `Priority`, `ActionEvent`; templated deprecated helpers for widget associations.
- Dependencies: QtGui types (`QIcon`, `QKeySequence`, `QFont`) and core object/property system.
- Integration role: Uniform command object used across widgets/menus/toolbars and for keyboard shortcuts.
- Risks: Many property interactions are nontrivial (e.g., checked only meaningful when checkable); template helpers rely on runtime casts.
- Study notes: API keeps binary compatibility while nudging users away from widget-specific deprecated accessors.

## `sources/desktop/qtbase/src/gui/kernel/qaction_p.h`
- Purpose: Internal storage/algorithms for `QAction`.
- Important symbols/config: Bitfield-packed flags (`enabled`, `visible`, `checkable`, etc.), shortcut IDs/context, group pointer, `setEnabled(bool,bool)` and `setVisible(bool)` logic.
- Dependencies: `QObjectPrivate`, optional `qshortcutmap_p.h`, `QPointer`.
- Integration role: Encapsulates mutable state and platform-facing shortcut registration details.
- Risks: Bitfield-heavy state can be fragile during future extension; private header is version-volatile.
- Study notes: Separation lets public `QAction` stay stable while internal policy evolves.

## `sources/desktop/qtbase/src/gui/kernel/qactiongroup.cpp`
- Purpose: Implements grouping semantics for multiple actions, especially exclusivity and signal aggregation.
- Important symbols/config: `_q_actionChanged/_Triggered/_Hovered` slots; `ExclusionPolicy` handling; propagation of group enabled/visible states to actions.
- Dependencies: `QAction`, `QActionPrivate`, QObject signal/slot wiring.
- Integration role: Mediator layer for coordinated action behavior (radio-like action sets, centralized triggered/hovered notifications).
- Risks: Current checked action tracking depends on change signals; misuse with external direct state manipulation could produce transient inconsistencies.
- Study notes: `ExclusiveOptional` vs `Exclusive` is the key nuance for UX semantics.

## `sources/desktop/qtbase/src/gui/kernel/qactiongroup.h`
- Purpose: Public API for grouping `QAction` instances.
- Important symbols/config: `ExclusionPolicy` enum class, properties (`exclusionPolicy`, `enabled`, `visible`), add/remove/action-list methods.
- Dependencies: `QAction`, `QObject`, Qt property system.
- Integration role: Public control surface for shared behavior across related actions.
- Risks: Group-wide setters can override expectations unless action-specific explicit flags are understood.
- Study notes: API intentionally thin; heavy behavior is in cpp/private layer.

## `sources/desktop/qtbase/src/gui/kernel/qactiongroup_p.h`
- Purpose: Private state container for action groups.
- Important symbols/config: `actions`, `current`, flags `enabled/visible`, default policy `Exclusive`; internal slot declarations.
- Dependencies: `QObjectPrivate`, `QPointer`, QtGui private exports.
- Integration role: Maintains group membership and current checked action efficiently.
- Risks: Internal-only hooks (`emitSignal` virtual) imply subclass/platform specialization points not visible publicly.
- Study notes: Default exclusivity in private state matches documented public default.

## `sources/desktop/qtbase/src/gui/kernel/qclipboard.cpp`
- Purpose: Implements clipboard read/write wrappers over platform clipboard abstraction, plus convenience text/image/pixmap helpers.
- Important symbols/config: `Mode` handling (`Clipboard`, `Selection`, `FindBuffer`); subtype-aware `text(QString&, Mode)` with encoding detection via `QStringConverter`; `emitChanged()` fan-out signals.
- Dependencies: `QGuiApplicationPrivate::platformIntegration()->clipboard()`, `QPlatformClipboard`, `QMimeData`, image/pixmap QVariant conversion.
- Integration role: High-level app API bridging to QPA clipboard backend and platform mode capabilities.
- Risks: `mimeData()` pointer lifetime can invalidate on clipboard changes; unsupported mode writes delete payload asynchronously; platform-dependent mode support.
- Study notes: Ownership transfer is explicit (`setMimeData` takes ownership); consumers should prefer change signals over frequent polling.

## `sources/desktop/qtbase/src/gui/kernel/qclipboard.h`
- Purpose: Public clipboard API declaration.
- Important symbols/config: `Mode` enum, getters/setters for text/mime/image/pixmap, ownership/support queries, change signals.
- Dependencies: QObject; forward declarations for data/image classes; compile-time guard `QT_NO_CLIPBOARD`.
- Integration role: Single shared clipboard interface (friend-gated construction by application internals).
- Risks: Private constructor/destructor enforce singleton usage pattern; mode semantics vary by platform.
- Study notes: API is straightforward wrapper surface; behavior nuances are in platform backend and cpp.

## `sources/desktop/qtbase/src/gui/kernel/qcursor.cpp`
- Purpose: Implements cursor value type, global cursor position APIs, custom bitmap/pixmap cursor creation, streaming, and shared cursor-data table lifecycle.
- Important symbols/config: `QCursorData` global table `qt_cursorTable`; static `initialize/cleanup`; `pos/setPos` through `QPlatformCursor` with high-DPI conversion; equality for bitmap cursors by cache keys.
- Dependencies: QPA (`QPlatformCursor`, screen handle), `QGuiApplicationPrivate`, `QHighDpi`, `QBitmap/QPixmap/QImage`, optional datastream/debug.
- Integration role: Core cursor abstraction consumed across GUI stack; unifies standard shapes and custom resources.
- Risks: Docs explicitly warn pre-`QGuiApplication` cursor usage may crash; platform differences in cursor availability/behavior; bitmap validation failures fallback to arrow with warning.
- Study notes: Shared-data/refcount pattern minimizes per-instance overhead; custom cursor hot-spot logic accounts for device pixel ratio.

## `sources/desktop/qtbase/src/gui/kernel/qcursor.h`
- Purpose: Public `QCursor` API (or stub under `QT_NO_CURSOR`).
- Important symbols/config: Constructors for shape/bitmap/pixmap, static global pos setters/getters, move support, `Q_DECLARE_SHARED`, stream/debug operators.
- Dependencies: QtGui point/windowdefs/bitmap types, optional datastream/debug.
- Integration role: Application-facing cursor value type and global cursor control.
- Risks: Feature-guarded dual-definition (`QT_NO_CURSOR`) means consumers must handle builds without cursor support.
- Study notes: Interface balances value semantics with internal shared data.

## `sources/desktop/qtbase/src/gui/kernel/qcursor_p.h`
- Purpose: Private cursor data definition backing `QCursor`.
- Important symbols/config: `QCursorData` fields (`cshape`, bitmaps, pixmap, hotspot, atomic ref), static initialization APIs, `setBitmap(...)`.
- Dependencies: Qt private globals, `QAtomicInt`, pixmap/bitmap types.
- Integration role: Internal shared representation used by all `QCursor` instances.
- Risks: Private ABI not stable; global table coupling requires careful init/cleanup order.
- Study notes: Minimal struct-like design optimized for frequent copy/use of `QCursor`.

## `sources/desktop/qtbase/src/gui/kernel/qdnd.cpp`
- Purpose: Implements singleton drag manager (`QDragManager`) coordinating active drag operation with platform drag backend.
- Important symbols/config: `QDragManager::self`, `drag(QDrag*)`, `setCurrentTarget`, `m_platformDrag`, `m_object` tracked via `QPointer`.
- Dependencies: `QGuiApplicationPrivate` platform integration, `QPlatformDrag`, `QDrag` internals.
- Integration role: Central orchestrator between `QDrag::exec()` and platform drag execution; updates drag target and emits `targetChanged`.
- Risks: Reentrancy/state guard logs warning on concurrent drag; behavior depends on platform drag ownership (`ownsDragObject`) and source validity.
- Study notes: Explicit singleton lifecycle tied to app shutdown (`closingDown()` check).

## `sources/desktop/qtbase/src/gui/kernel/qdnd_p.h`
- Purpose: Private declarations for drag-and-drop internals (`QDragPrivate`, `QDragManager`).
- Important symbols/config: Drag payload fields (`QMimeData*`, pixmap, hotspot, action sets, custom cursor map); `QT_REQUIRE_CONFIG(draganddrop)`.
- Dependencies: core/gui types plus `QObjectPrivate`, `QPointer`, QPA-facing forward declarations.
- Integration role: Shared internal contract between `qdrag.cpp` and manager/platform code.
- Risks: Raw `QMimeData*` ownership in private state requires strict lifecycle discipline.
- Study notes: Data model clearly separates supported/default/executed drop actions.

## `sources/desktop/qtbase/src/gui/kernel/qdrag.cpp`
- Purpose: Public `QDrag` implementation: payload setup, visual cursor/pixmap settings, drag execution, platform cursor overrides.
- Important symbols/config: `exec(...)` default-action transform priority Move→Copy→Link; safety warning if no mimedata; custom per-action cursor map; static `cancel()`.
- Dependencies: `QDragManager`, `QGuiApplicationPrivate`, QPA drag backend, `QPointer` for self-deletion safety.
- Integration role: User-facing drag operation object that delegates actual operation to singleton manager/platform backend.
- Risks: `QDrag` must be heap/parent-managed for ownership model; event-loop/platform differences (Windows blocking behavior noted in docs); null mimedata blocks drag.
- Study notes: `exec` stores `supported_actions/default_action/executed_action`, making post-run inspection possible.

## `sources/desktop/qtbase/src/gui/kernel/qdrag.h`
- Purpose: Public class declaration for initiating and controlling drag-and-drop transfers.
- Important symbols/config: MIME payload setters/getters, pixmap/hotspot, `exec` overloads, per-action drag cursor, `cancel`, signals `actionChanged`/`targetChanged`.
- Dependencies: QObject, drag-and-drop config gate.
- Integration role: Primary API used by widgets/windows to initiate DnD with MIME data.
- Risks: API correctness depends on caller setting `QMimeData` and supported actions before `exec`.
- Study notes: Header is compact; behavioral complexity is delegated to manager/platform implementation.

