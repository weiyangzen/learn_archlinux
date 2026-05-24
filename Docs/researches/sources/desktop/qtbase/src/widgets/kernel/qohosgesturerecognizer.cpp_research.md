# Research: sources/desktop/qtbase/src/widgets/kernel/qohosgesturerecognizer.cpp

Source group: `group-014846-ecae14fb5341`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/kernel/qlayout.cpp`
- **Purpose:** Core `QLayout` behavior: ownership/parenting, geometry invalidation/activation, margins/spacing, menu bar handling, size-constraint application, and widget/layout replacement/removal.
- **Important symbols/config:** `QLayout::activate()`, `update()`, `invalidate()`, `setSizeConstraints()`, `setContentsMargins()`, `replaceWidget()`, `closestAcceptableSize()`, `QLayoutPrivate::doResize()`, `menuBarHeightForWidth()`.
- **Dependencies:** `QWidgetPrivate`, `QStyle` pixel metrics, layout engine helpers (`qSmartMinSize`, `qSmartSpacing`), Qt event system (`Resize`, `LayoutRequest`, `ChildRemoved`).
- **Integration role:** Base class implementation used by concrete layouts (`QBoxLayout`, `QGridLayout`, `QFormLayout`, `QStackedLayout`) and top-level widget sizing behavior.
- **Risks:** Parent/layout reparenting side effects, recursive widget removal, stale min/max constraints (compatibility-preserving behavior), and reliance on event ordering (`LayoutRequest` posting).
- **Study notes:** Track top-level vs sub-layout paths (`d->topLevel`), and follow `activate()`’s horizontal/vertical constraint split introduced in Qt 6.10.

### `sources/desktop/qtbase/src/widgets/kernel/qlayout.h`
- **Purpose:** Public API contract for `QLayout`.
- **Important symbols/config:** `SizeConstraint` enum (including per-axis constraints), geometry/item virtuals (`addItem`, `itemAt`, `takeAt`, `count`), `activate()`, `closestAcceptableSize()`, menu bar and margins APIs.
- **Dependencies:** Inherits `QObject` + `QLayoutItem`; uses `QMargins`, `QRect`, `QSizePolicy`.
- **Integration role:** Primary extension point for custom layouts and shared interface for widget layout management.
- **Risks:** API callers must respect ownership transfer semantics for `QLayoutItem*`.
- **Study notes:** `sizeConstraint()` now effectively mirrors horizontal constraint when split constraints are used.

### `sources/desktop/qtbase/src/widgets/kernel/qlayout_p.h`
- **Purpose:** Private state/helpers for `QLayout`.
- **Important symbols/config:** Bitfields (`topLevel`, `enabled`, `activated`), per-axis constraints, margin fields, `replaceAt()` hook, widget/spacer factory hooks.
- **Dependencies:** `QObjectPrivate`, `QStyle`, `QSizePolicy`.
- **Integration role:** Internal backbone for all layout subclasses; allows Designer/custom factories via static factory function pointers.
- **Risks:** Private ABI: change-prone; external code must not depend on it.
- **Study notes:** `reparentChildWidgets()` is central to fixing parent mismatches in nested layouts.

### `sources/desktop/qtbase/src/widgets/kernel/qlayoutengine.cpp`
- **Purpose:** Low-level layout math utilities and geometry distribution (`qGeomCalc`).
- **Important symbols/config:** `qGeomCalc`, fixed-point helpers (`toFixed`, `fRound`), `qSmartMinSize`, `qSmartMaxSize`, `qSmartSpacing`.
- **Dependencies:** `QLayoutStruct`, `QSizePolicy`, `QStyle`/widget style metrics.
- **Integration role:** Shared algorithmic core used by layout implementations (especially grid/box-like partitioning).
- **Risks:** Integer/fixed-point rounding behavior affects pixel distribution; assumptions like decreasing `heightForWidth` in some callers can be fragile.
- **Study notes:** `qGeomCalc` has distinct regimes: below min, between min/hint, and above hint with iterative deficit/surplus balancing.

### `sources/desktop/qtbase/src/widgets/kernel/qlayoutengine_p.h`
- **Purpose:** Private declarations for layout engine structs/functions.
- **Important symbols/config:** `QLayoutStruct`, exported utility declarations, `qMaxExpCalc()`.
- **Dependencies:** Qt Widgets private/global headers, `QLayoutItem`, `QStyle`.
- **Integration role:** Shared include for internal layout calculations.
- **Risks:** Internal-only header; semantics may shift across releases.
- **Study notes:** `QLayoutStruct::smartSizeHint()` prioritizes `minimumSize` when stretch > 0.

### `sources/desktop/qtbase/src/widgets/kernel/qlayoutitem.cpp`
- **Purpose:** Implementations for `QLayoutItem`, `QWidgetItem`, `QWidgetItemV2`, `QSpacerItem`.
- **Important symbols/config:** Geometry conversion helpers (`WA_LayoutUsesWidgetRect` path), `QWidgetItem::setGeometry()`, HFW/minHFW logic, size hint/min/max computations, V2 caching (`Dirty`, small circular HFW cache).
- **Dependencies:** `QWidgetPrivate`, layout engine smart size helpers, style visual alignment.
- **Integration role:** Concrete item wrappers used by all layouts for widget/spacer sizing/placement.
- **Risks:** Rect-conversion complexity can produce subtle geometry issues; hidden widget handling impacts `isEmpty()` and layout decisions.
- **Study notes:** `QWidgetItemV2` cache ownership depends on `wid->d_func()->widgetItem == this`.

### `sources/desktop/qtbase/src/widgets/kernel/qlayoutitem.h`
- **Purpose:** Public item abstraction and concrete spacer/widget item declarations.
- **Important symbols/config:** `QLayoutItem` virtual interface, `QSpacerItem`, `QWidgetItem`, `QWidgetItemV2`, `QLAYOUTSIZE_MAX`.
- **Dependencies:** `QSizePolicy`, `QRect`.
- **Integration role:** Fundamental container element type manipulated by layouts.
- **Risks:** Subclass authors must implement all pure virtuals correctly; ownership/lifetime of managed widget is external.
- **Study notes:** `QWidgetItemV2` is optimization-focused and friends `QWidgetPrivate` for cache invalidation hooks.

### `sources/desktop/qtbase/src/widgets/kernel/qmacgesturerecognizer.cpp`
- **Purpose:** macOS-specific gesture recognizers for swipe, pinch, and pan.
- **Important symbols/config:** `QMacSwipeGestureRecognizer`, `QMacPinchGestureRecognizer`, `QMacPanGestureRecognizer`; uses `QEvent::NativeGesture`, touch events, timer-based pan begin delay/radius.
- **Dependencies:** `QGesture` subclasses, `QNativeGestureEvent`, `QCursor`, `QCoreApplication`.
- **Integration role:** Platform adaptation layer mapping native/mac touchpad gestures into Qt gesture framework.
- **Risks:** Gesture state timing/cancellation sensitivity; global cursor-based pan offset can differ from per-point tracking.
- **Study notes:** Pan recognizer delays start (`300ms`) and cancels if movement exceeds threshold before timer fires.

### `sources/desktop/qtbase/src/widgets/kernel/qmacgesturerecognizer_p.h`
- **Purpose:** Private declarations for mac gesture recognizers.
- **Important symbols/config:** Three recognizer classes; pan recognizer inherits both `QObject` and `QGestureRecognizer`, owns `QBasicTimer` and `QPointer` target.
- **Dependencies:** `qgesturerecognizer.h`, Qt Core timer/object types.
- **Integration role:** Internal header consumed by gesture registration/implementation units.
- **Risks:** Private header, no compatibility guarantees.
- **Study notes:** Compile-time gated by `QT_NO_GESTURES`.

### `sources/desktop/qtbase/src/widgets/kernel/qohosgesturerecognizer.cpp`
- **Purpose:** OHOS native pinch recognizer implementation.
- **Important symbols/config:** `QOhosPinchGestureRecognizer`, factory `makeQOhosPinchGestureRecognizer()`, handling for begin/end/zoom/rotate native gestures.
- **Dependencies:** `QNativeGestureEvent`, `QPinchGesture`.
- **Integration role:** Platform-specific recognizer factory for OHOS backend integration.
- **Risks:** Uses native event values directly (scale/rotation semantics platform-dependent); state correctness depends on gesture ordering.
- **Study notes:** Updates `totalChangeFlags` after switch for each event cycle.

### `sources/desktop/qtbase/src/widgets/kernel/qohosgesturerecognizer_p.h`
- **Purpose:** Private declaration of OHOS recognizer factory.
- **Important symbols/config:** `std::unique_ptr<QGestureRecognizer> makeQOhosPinchGestureRecognizer();`
- **Dependencies:** `qgesturerecognizer.h`, `<memory>`.
- **Integration role:** Injection point for registering OHOS gesture support.
- **Risks:** Private/internal.
- **Study notes:** Entire unit excluded when `QT_NO_GESTURES` is set.

### `sources/desktop/qtbase/src/widgets/kernel/qrhiwidget.cpp`
- **Purpose:** Full implementation of `QRhiWidget` (RHI-backed 3D rendering inside QWidget).
- **Important symbols/config:** Lifecycle (`init`, `paintEvent`, `resizeEvent`, `event`), resource management (`ensureRhi`, `ensureTexture`, `invokeInitialize`, `releaseResources`), configurable API/format/MSAA/fixed-size/mirroring, `grabFramebuffer`.
- **Dependencies:** `QPlatformIntegration` capability checks, backingstore RHI config, `QRhi` objects (`QRhiTexture`, `QRhiRenderBuffer`, `QRhiTextureRenderTarget`, etc.), `QWidgetRepaintManager`.
- **Integration role:** Bridge between QWidget composition and QRhi offscreen rendering/compositing.
- **Risks:** API mismatch per top-level window, reparenting-induced QRhi swaps, pipeline incompatibility when sample count/format changes, resource lifetime hazards (handled via cleanup callbacks + pending deletes).
- **Study notes:** Read `ensureRhi()` + `event(WindowAboutToChangeInternal)` together; that pair explains robust reparent/top-level transition behavior.

### `sources/desktop/qtbase/src/widgets/kernel/qrhiwidget.h`
- **Purpose:** Public `QRhiWidget` API.
- **Important symbols/config:** `Api` and `TextureFormat` enums, properties/signals for sample count/format/fixed buffer size/mirror, protected virtual hooks `initialize`, `render`, `releaseResources`, resource getters.
- **Dependencies:** `QWidget`; forward declarations for QRhi classes.
- **Integration role:** User-facing subclassing contract for RHI rendering in widget apps.
- **Risks:** Many setters must be called early (before widget integration/show), otherwise ineffective.
- **Study notes:** `autoRenderTarget` intentionally protected (`QDOC_PROPERTY`), oriented to subclass control.

### `sources/desktop/qtbase/src/widgets/kernel/qrhiwidget_p.h`
- **Purpose:** Private state and backend hooks for `QRhiWidget`.
- **Important symbols/config:** Overrides from `QWidgetPrivate` (`texture`, `textureListFlags`, `rhiConfig`, `endCompose`, `grabFramebuffer`), resource pointers, config/state fields, pending delete queue.
- **Dependencies:** `rhi/qrhi.h`, `QBackingStoreRhiSupport`, `QWidgetPrivate`.
- **Integration role:** Internal orchestration of composition-facing texture provisioning and RHI resource lifecycle.
- **Risks:** Pointer/state coherence across QRhi replacement events.
- **Study notes:** `pendingDeletes` is intentionally cleared only in `texture()` for safe lifetime relative to compositor usage.

### `sources/desktop/qtbase/src/widgets/kernel/qshortcut.h`
- **Purpose:** Widgets-side forwarding header for `QShortcut` from QtGui.
- **Important symbols/config:** Includes `<QtGui/QShortcut>`.
- **Dependencies:** QtGui shortcut API.
- **Integration role:** Compatibility/include location for Widgets module consumers.
- **Risks:** None significant; thin shim.
- **Study notes:** No local declarations.

### `sources/desktop/qtbase/src/widgets/kernel/qshortcut_widgets.cpp`
- **Purpose:** Widgets-specific shortcut context matching and `QShortcutPrivate` specialization.
- **Important symbols/config:** `qWidgetShortcutContextMatcher`, context helpers for widget/graphics widget/action, modal/active-window checks, mac menubar/platform menu handling, `QtWidgetsShortcutPrivate::handleWhatsThis()`.
- **Dependencies:** `QApplication`, `QShortcutMap`, `QWidgetWindow`, optional `QAction`, `QMenu`, `QMenuBar`, `QGraphicsWidget`.
- **Integration role:** Decides whether shortcuts trigger in Widgets contexts across focus, modality, popups, tools, MDI, and menu structures.
- **Risks:** Context logic is complex and platform-conditional; regressions can silently break shortcut reachability.
- **Study notes:** Active-window resolution includes popup/tool-window normalization before final context checks.

### `sources/desktop/qtbase/src/widgets/kernel/qsizepolicy.cpp`
- **Purpose:** Non-inline `QSizePolicy` behavior plus streaming/debug support.
- **Important symbols/config:** `controlType()`, `setControlType()`, QVariant conversion, `QDataStream` operators (bit packing format), debug stream operator.
- **Dependencies:** `QVariant`, `QDataStream`, `QDebug`.
- **Integration role:** Serializes and introspects size policy used heavily by layouts/widgets.
- **Risks:** Bit layout in stream format is compatibility-sensitive (historical ordering preserved).
- **Study notes:** Stream encoding uses fixed bit ranges; useful for binary compatibility auditing.

### `sources/desktop/qtbase/src/widgets/kernel/qsizepolicy.h`
- **Purpose:** Compact value-type definition for widget sizing policy.
- **Important symbols/config:** `PolicyFlag`, `Policy`, `ControlType`, packed `Bits` union, stretch factors, HFW/WFH flags, retain-size-when-hidden flag, `transposed()`, hash and enum operators.
- **Dependencies:** Qt Core utilities (`qBound`, bit-count helpers, hash functions), `Q_GADGET`.
- **Integration role:** Core data model driving layout engine decisions.
- **Risks:** Packed bitfield representation requires careful changes to avoid ABI/serialization issues.
- **Study notes:** `ControlType` is stored as trailing-zero index, not raw flag value.

### `sources/desktop/qtbase/src/widgets/kernel/qstackedlayout.cpp`
- **Purpose:** `QStackedLayout` implementation (single-visible-page or overlay stack).
- **Important symbols/config:** Item list + current index in private class; `insertWidget`, `takeAt`, `setCurrentIndex`, `stackingMode`, `replaceAt`.
- **Dependencies:** `QLayoutPrivate`, widget item factory, smart min-size helper, focus-chain APIs.
- **Integration role:** Page-switching layout foundation (also underlies `QStackedWidget`).
- **Risks:** Focus transfer complexity during page switch; special handling around object deletion in `takeAt`.
- **Study notes:** In `heightForWidth`, it queries child widget directly (not layout item) to avoid hidden-widget `-1` behavior.

### `sources/desktop/qtbase/src/widgets/kernel/qstackedlayout.h`
- **Purpose:** Public API for stacked-page layout.
- **Important symbols/config:** `StackingMode` enum (`StackOne`, `StackAll`), page management APIs/signals, slot-based current-page control.
- **Dependencies:** Inherits `QLayout`.
- **Integration role:** Consumer-facing abstraction for indexed widget stacks.
- **Risks:** Only widgets are valid children (enforced at runtime).
- **Study notes:** Emits `widgetAdded` since Qt 6.9, useful for model/view synchronization.

### `sources/desktop/qtbase/src/widgets/kernel/qstandardgestures.cpp`
- **Purpose:** Cross-platform standard touch gesture recognizers (pan, pinch, swipe, tap, tap-and-hold).
- **Important symbols/config:** Recognizer classes implementing `create/recognize/reset`; thresholds like `TapRadius`, swipe move/direction thresholds, pinch scale sanity bounds (`kSingleStepScaleMin/Max`).
- **Dependencies:** `QTouchEvent`, `QMouseEvent`, `QGesture` internals, optional graphics view/scrollarea.
- **Integration role:** Default gesture behavior used by Widgets gesture framework when native-specific recognizers are not used.
- **Risks:** Threshold tuning impacts UX/false positives; mixed touch/mouse paths can diverge subtly.
- **Study notes:** Tap-and-hold finalization is timer-driven and returns `ConsumeEventHint` only on timer expiry path.

### `sources/desktop/qtbase/src/widgets/kernel/qstandardgestures_p.h`
- **Purpose:** Private declarations for standard recognizer classes.
- **Important symbols/config:** Class list and `QPanGestureRecognizer` point-count parameterization.
- **Dependencies:** `qgesturerecognizer.h`, gesture private header.
- **Integration role:** Internal interface used by recognizer registration/implementation.
- **Risks:** Private header, unstable.
- **Study notes:** Entirely guarded by `QT_NO_GESTURES`.

### `sources/desktop/qtbase/src/widgets/kernel/qt_widgets_pch.h`
- **Purpose:** Precompiled header aggregation for Qt Widgets build acceleration.
- **Important symbols/config:** Includes common widgets/gui headers under feature guards.
- **Dependencies:** `qt_gui_pch.h` and major Widgets public headers.
- **Integration role:** Build-time optimization artifact, not runtime logic.
- **Risks:** Unsupported for external use per comment; include set can affect compile behavior.
- **Study notes:** Useful to understand common transitive includes in this module.

### `sources/desktop/qtbase/src/widgets/kernel/qtestsupport_widgets.cpp`
- **Purpose:** Widget-oriented test helpers for waiting on window state and synthesizing touch sequences.
- **Important symbols/config:** `qWaitForWindowActive/Focused/Exposed` overloads, capability fallback for missing `WindowActivation`, `QTouchEventWidgetSequence` (`press/move/release/stationary/commit`).
- **Dependencies:** `QTest` core/gui support, `QGuiApplicationPrivate`, platform integration capabilities, low-level touch injection (`qt_handleTouchEventv2`).
- **Integration role:** Testing infrastructure for reliable UI state waits and touch event generation in Widgets tests.
- **Risks:** Timing/flakiness (thread sleep + async processing), platform capability variance.
- **Study notes:** `qWaitForWidgetWindow()` uses `QPointer` to safely handle widget deletion during waits.

### `sources/desktop/qtbase/src/widgets/kernel/qtestsupport_widgets.h`
- **Purpose:** Public declarations for widgets test support APIs.
- **Important symbols/config:** Wait helpers and `QTouchEventWidgetSequence` class.
- **Dependencies:** Qt Widgets global + QtGui test support types.
- **Integration role:** Header-level entrypoint for widget test code.
- **Risks:** Misuse of auto-commit or wrong target widget/window can produce nondeterministic tests.
- **Study notes:** `touchEvent(widget, ...)` friendship indicates factory-based construction pattern for sequences.

