# Research: sources/desktop/qtbase/src/widgets/kernel/qgesturerecognizer.cpp

Source group: `group-014845-73268889057c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/kernel/qformlayout.cpp`

- **Purpose**: Full implementation of `QFormLayout` behavior: row storage, sizing, wrapping policy, geometry assignment, visibility toggling, row insertion/removal, and ownership/lifecycle of embedded `QLayoutItem`s.
- **Important symbols/config**:
  - `QtPrivate::FixedColumnMatrix<T,2>` stores rows as `(label, field)` cells.
  - `QFormLayoutItem` wraps a `QLayoutItem` plus cached size/HFW/layout metadata (`fullRow`, `isVisible`, `sideBySide`, `layoutWidth`, etc.).
  - Sentinel defaults: `DefaultFieldGrowthPolicy = 255`, `DefaultRowWrapPolicy = 255` (style-driven fallback).
  - Core private methods: `updateSizes()`, `setupVerticalLayoutData()`, `setupHorizontalLayoutData()`, `recalcHFW()`, `arrangeWidgets()`.
- **Dependencies**:
  - Qt layout internals: `QLayoutPrivate`, `QLayoutStruct`, `qGeomCalc`, `qSmartSpacing`.
  - `QStyle::combinedLayoutSpacing()` and style hints for default policies/alignment.
  - Widget/layout ownership helpers (`adoptLayout`, `addChildWidget`, `QWidgetItem` creation).
- **Integration role**:
  - Bridges public `QFormLayout` API (`addRow`, `insertRow`, `takeRow`, spacing/policy setters) to cached layout computation and paint-time geometry.
  - Works with parent widget style and layout direction (`fixedAlignment`, `visualRect`) for platform-consistent form appearance.
- **Risks / edge cases**:
  - **Ownership sensitivity**: `takeRow()` vs `removeRow()` semantics are subtle; wrong use can leak or double-delete in callers.
  - **Complex spacing logic**: split-row recalculation (`spacingHelper`) is easy to regress for wrap transitions and hidden rows.
  - **Cache invalidation correctness**: many cached fields (`sizesDirty`, `dirty`, HFW cache fields) must stay coherent; missing `invalidate()` causes stale geometry.
  - **Visibility model**: layout rows can be “hidden” via recursive widget hiding for child layouts; focus/visibility interactions may surprise integrators.
- **Study notes**:
  - Start at `setGeometry()` to trace full layout pass.
  - Compare `WrapAllRows`, `WrapLongRows`, `DontWrapRows` paths in `updateSizes()` + `setupVerticalLayoutData()`.
  - Track lifetime via `ownershipCleanedItem()` and destructor cleanup order.

---

## `sources/desktop/qtbase/src/widgets/kernel/qformlayout.h`

- **Purpose**: Public API contract for form-style two-column layout management in Widgets.
- **Important symbols/config**:
  - Enums: `FieldGrowthPolicy`, `RowWrapPolicy`, `ItemRole`.
  - `TakeRowResult` for non-destructive row extraction.
  - `Q_PROPERTY` exposure for style/policy/alignment/spacing.
- **Dependencies**:
  - Inherits `QLayout`; relies on d-pointer `QFormLayoutPrivate`.
  - Uses `QT_REQUIRE_CONFIG(formlayout)` build gate.
- **Integration role**:
  - Defines API used by apps/designer tooling for row-oriented widget+label composition.
  - Declares overrides (`setGeometry`, `sizeHint`, HFW, item access) integrating with generic Qt layout system.
- **Risks / edge cases**:
  - API includes both destructive (`removeRow`) and non-destructive (`takeRow`) operations; misuse can cause ownership confusion.
  - `setItem` warns against child widget/layout insertion path mismatch.
- **Study notes**:
  - Map each header method to cpp implementation for ownership and invalidation behavior.
  - Keep `ItemRole` semantics in mind: `SpanningRole` maps to field column internally.

---

## `sources/desktop/qtbase/src/widgets/kernel/qgesture.cpp`

- **Purpose**: Runtime implementation for gesture objects (`QGesture` and standard subclasses) plus `QGestureEvent` dispatch helpers and debug streaming.
- **Important symbols/config**:
  - Metatype exports for gesture enums/flags.
  - `QGesture` core properties: type, state, hotspot, cancel policy.
  - Standard gesture classes: `QPanGesture`, `QPinchGesture`, `QSwipeGesture`, `QTapGesture`, `QTapAndHoldGesture`.
  - `QTapAndHoldGesturePrivate::Timeout` static default `700ms`.
  - `QGestureEvent` acceptance API at gesture-object and gesture-type granularity.
- **Dependencies**:
  - Private state classes from `qgesture_p.h`.
  - Optional Graphics View mapping via `QT_CONFIG(graphicsview)`.
  - Debug formatting via `QtDebugUtils`.
- **Integration role**:
  - Data carrier layer used by recognizers/manager for event delivery to widgets/graphics objects.
  - Encapsulates gesture-step values consumed by app event handlers.
- **Risks / edge cases**:
  - `QGestureEvent::setAccepted(Qt::GestureType, ...)` calls `setAccepted(false)` on the event first; aggregate acceptance semantics can be non-obvious.
  - Swipe direction logic derives from `swipeAngle`; boundary angles (0/90/180/270) have explicit no-direction branches.
  - Gesture object lifetime is framework-owned; app-side caching pointers is unsafe.
- **Study notes**:
  - Read alongside `qgesturemanager.cpp` to understand state transitions and actual event propagation.
  - For behavior questions, check recognizers in `qstandardgestures_p.*` (not included here).

---

## `sources/desktop/qtbase/src/widgets/kernel/qgesture.h`

- **Purpose**: Public widgets gesture API declarations (gesture types + gesture events).
- **Important symbols/config**:
  - `QT_NO_GESTURES` compile guard.
  - `QGesture` base + cancel policy enum.
  - Subclass-specific properties for pan/pinch/swipe/tap/tap-and-hold.
  - `QGestureEvent` API for querying gesture list and per-gesture acceptance.
- **Dependencies**:
  - Core Qt object/event/meta headers; Widgets export macros.
  - Metatype declarations for enum/flag interoperability.
- **Integration role**:
  - Front-door API for apps to inspect gesture data in `QEvent::Gesture` / `GestureOverride` handlers.
  - Connects recognizer output with user code via typed objects/properties.
- **Risks / edge cases**:
  - Some values are exposed only through private properties (`velocity`, pan velocities), which can confuse expectations about stable public API.
  - `QGestureEvent` stores target-widget map as private plumbing; consumers cannot directly drive routing except through acceptance.
- **Study notes**:
  - Correlate public properties with private storage fields in `qgesture_p.h`.
  - Track friend declarations (`QGestureManager`, recognizers) for mutation paths.

---

## `sources/desktop/qtbase/src/widgets/kernel/qgesture_p.h`

- **Purpose**: Private/internal data layout for gesture objects and per-gesture recognizer state.
- **Important symbols/config**:
  - `QGesturePrivate`: type/state/hotspot/cancel-policy bitfields.
  - Specialized privates:
    - `QPanGesturePrivate`: offsets, velocities, acceleration, point count.
    - `QPinchGesturePrivate`: center points, scale/rotation accumulators, sequence state.
    - `QSwipeGesturePrivate`: swipe state machine + timer-based velocity support.
    - `QTapAndHoldGesturePrivate`: timer + static `Timeout`.
- **Dependencies**:
  - `QObjectPrivate`, timers (`QBasicTimer`, `QElapsedTimer`), and public gesture classes.
- **Integration role**:
  - Mutable backend touched by recognizers and gesture manager during event filtering.
  - Keeps recognition progress without exposing unstable details in public API.
- **Risks / edge cases**:
  - Private API is version-unstable by design; external code must not depend on it.
  - Bitfield widths (`gestureCancelPolicy : 2`) constrain future enum extension.
- **Study notes**:
  - Essential for debugging recognizer behavior; pair with recognizer implementations.
  - Observe defaults (`scaleFactor=1`, `Timeout=700`) to understand initial event values.

---

## `sources/desktop/qtbase/src/widgets/kernel/qgesturemanager.cpp`

- **Purpose**: Core gesture orchestration engine: recognizer registration, event filtering, gesture state transitions, target resolution, conflict handling, delivery, cancellation, recycling.
- **Important symbols/config**:
  - Logging category: `qt.widgets.gestures`.
  - OS-specific recognizer setup (`Q_OS_MACOS`, `Q_OS_OHOS`, default).
  - `panTouchPoints()` env override via `QT_PAN_TOUCHPOINTS`.
  - State sets: `m_activeGestures`, `m_maybeGestures`; caches/maps for owners, targets, recognizers.
- **Dependencies**:
  - Recognizers (`qstandardgestures_p.h`, platform recognizers), widget internals, application event pipeline, optional Graphics View.
- **Integration role**:
  - Central bridge between low-level input events and high-level `QGestureEvent` delivered to widgets.
  - Handles propagation semantics (`GestureOverride`, accept/ignore, `DontStartGestureOnChildren`, cancel-in-context).
- **Risks / edge cases**:
  - Complex state transitions (`Maybe`/`Started`/`Updated`/`Finished`/`Canceled`) are regression-prone.
  - Recognizer unregister path keeps obsolete/deleted recognizer bookkeeping; mistakes here can leak or use-after-free.
  - Target detection via hotspot/top-level lookup can fail, producing undelivered gestures.
  - Conflict routing depends on parent gesture contexts and acceptance; subtle behavior across nested widgets.
- **Study notes**:
  - Primary entry points: `filterEvent(...)`, `filterEventThroughContexts(...)`, `deliverEvents(...)`.
  - Follow lifecycle of one gesture through `getState -> recognize -> state sets -> deliver -> recycle`.

---

## `sources/desktop/qtbase/src/widgets/kernel/qgesturemanager_p.h`

- **Purpose**: Private declaration of `QGestureManager`, its state containers, and internal helper API.
- **Important symbols/config**:
  - `ObjectGesture` key type (`QObject*` + `Qt::GestureType`) with strict weak ordering.
  - Caches/maps for recognizers, active/maybe sets, target/owner associations, obsolete recognizer cleanup.
  - `instance(ForceCreation|DontForceCreation)` and `gesturePending()` utilities.
- **Dependencies**:
  - Widget private headers and `QGestureRecognizer`.
  - Optional graphics object filtering entry point.
- **Integration role**:
  - Defines internal contract used by `QApplication`/event system for gesture processing.
- **Risks / edge cases**:
  - Pointer-based map keys require careful cleanup on object teardown.
  - `QPointer<QWidget>` targets mitigate dangling widget pointers but still require consistent map maintenance.
- **Study notes**:
  - Read with cpp for actual invariants around `m_deletedRecognizers`/`m_obsoleteGestures`.

---

## `sources/desktop/qtbase/src/widgets/kernel/qgesturerecognizer.cpp`

- **Purpose**: Base-class implementation and framework registration helpers for gesture recognizers.
- **Important symbols/config**:
  - Default `create()` returns generic `QGesture`.
  - Default `reset()` clears state/hotspots via `QGesturePrivate`.
  - Static integration methods:
    - `registerRecognizer()` delegates to `QGestureManager`.
    - `unregisterRecognizer()` guards on app/gesture-manager existence.
- **Dependencies**:
  - `QGestureManager` singleton and `QApplicationPrivate`.
  - Private gesture internals for reset behavior.
- **Integration role**:
  - Extension point for custom recognizers; standard recognizers derive from this contract.
- **Risks / edge cases**:
  - Custom recognizers must implement robust `recognize()` state machine; bad return flags destabilize manager behavior.
  - Unregister behavior is app-lifecycle dependent (no-op before app manager exists).
- **Study notes**:
  - Pair with `qgesturerecognizer.h` enum flags and manager transition code.
  - For custom gesture design, this file documents minimal lifecycle hooks (`create`, `recognize`, `reset`).

---

## `sources/desktop/qtbase/src/widgets/kernel/qgesturerecognizer.h`

- **Purpose**: Public abstract interface for gesture recognition plugins/components.
- **Important symbols/config**:
  - `ResultFlag` bitmask splits into state mask (`Ignore`, `MayBeGesture`, `TriggerGesture`, `FinishGesture`, `CancelGesture`) and hint mask (`ConsumeEventHint`).
  - Pure virtual `recognize(...)` contract.
- **Dependencies**:
  - `Qt::GestureType`, `QGesture`, `QEvent`, `QObject`.
  - `QT_NO_GESTURES` build gate.
- **Integration role**:
  - Defines how recognizers communicate recognition progress to `QGestureManager`.
- **Risks / edge cases**:
  - Mixed state/hint bitmask encoding is compact but error-prone; implementers must return valid combinations.
- **Study notes**:
  - Keep `ResultState_Mask` vs `ResultHint_Mask` semantics explicit when reading recognizer implementations.

---

## `sources/desktop/qtbase/src/widgets/kernel/qgridlayout.cpp`

- **Purpose**: Full implementation of `QGridLayout` engine: item placement, row/column constraints, spacing resolution, spanning distribution, HFW support, and geometry assignment.
- **Important symbols/config**:
  - `QGridBox` wraps `QLayoutItem` with row/column and span (`torow/tocol`).
  - `QGridLayoutPrivate` stores `rowData/colData` (`QLayoutStruct` chains), stretch/min arrays, and `things`.
  - Caching flags/fields: `needRecalc`, `has_hfw`, `hfw_width/height/minheight`.
  - Major helpers: `setupLayoutData`, `setupSpacings`, `distributeMultiBox`, `setupHfwLayoutData`, `distribute`.
- **Dependencies**:
  - Qt layout internals: `QLayoutPrivate`, `qlayoutengine_p.h` (`qGeomCalc`, size calculations).
  - Style spacing via `QStyle::combinedLayoutSpacing`.
  - Platform branch for macOS `effectiveMargins()` correction.
- **Integration role**:
  - Foundational general-purpose grid layout used widely by widgets/dialog UIs.
  - Supports standard layout API and interacts with alignment, RTL, and size-policy expansion.
- **Risks / edge cases**:
  - Multi-span distribution and spacing heuristics are mathematically dense and sensitive to off-by-one/span bugs.
  - Cached layout invalidation (`needRecalc`) must be triggered on every structural/property change.
  - Reverse/origin corner + RTL visual reversal adds coordinate complexity.
  - HFW path uses two-pass logic; costly and easy to regress with custom items.
- **Study notes**:
  - Trace: `add*()` -> `setupLayoutData()` -> `setGeometry()`/`distribute()`.
  - Compare behavior with `QFormLayout` for spacing/HFW differences.

---

## `sources/desktop/qtbase/src/widgets/kernel/qgridlayout.h`

- **Purpose**: Public API declaration for grid-based widget/layout placement.
- **Important symbols/config**:
  - Spacing, stretch, minimum row/column size controls.
  - Item insertion APIs with spanning and alignment.
  - Query APIs: counts, `itemAtPosition`, `cellRect`, `getItemPosition`.
  - Geometry/HFW overrides from `QLayout`.
- **Dependencies**:
  - Inherits `QLayout`; d-pointer `QGridLayoutPrivate`.
- **Integration role**:
  - Core high-level layout API used directly by applications and by Qt Designer-generated code.
- **Risks / edge cases**:
  - Overloads mixing row/column spans and `-1` sentinel extension can be misused if bounds assumptions are wrong.
  - `cellRect()` validity depends on geometry pass having run.
- **Study notes**:
  - Map each public setter to cache invalidation points in cpp.
  - For runtime behavior, inspect private distribution methods in `qgridlayout.cpp`.

