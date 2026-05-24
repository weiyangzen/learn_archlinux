# Research: sources/desktop/qtbase/src/widgets/graphicsview/qgraphicslayoutstyleinfo_p.h

Source group: `group-014833-d47a3b9ff9d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicslayout.cpp`
- **Purpose**: Core runtime for `QGraphicsLayout` activation/invalidation, margin handling, and widget-event-driven relayout in Graphics View.
- **Important symbols/config**: `activate()`, `invalidate()`, `updateGeometry()`, `widgetEvent()`, `addChildLayoutItem()`, static `g_instantInvalidatePropagation` with `setInstantInvalidatePropagation()/instantInvalidatePropagation()`.
- **Dependencies**: `QGraphicsLayoutItem`, `QGraphicsWidget` (including private helper), `QCoreApplication::postEvent`, `QEvent::LayoutRequest`, style pixel metrics.
- **Integration role**: Base class used by concrete layouts (`QGraphicsLinearLayout`, grid layout, custom layouts). Hooks into `QGraphicsWidget::setLayout()` and parent `contentsRect()`.
- **Risks**: Global propagation mode is process-wide and mutable; behavior differs significantly between legacy and instant propagation paths, with potential flicker/ordering differences. Parent-chain assumptions are strict (non-layout parent must be widget).
- **Study notes**: Activation is guarded by `activated` to avoid recursive re-entry; invalidation path deliberately compresses relayout via posted `LayoutRequest`.

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicslayout.h`
- **Purpose**: Public abstract API contract for Graphics View layouts.
- **Important symbols/config**: Pure virtual `count()`, `itemAt()`, `removeAt()`; virtual `invalidate()`, `updateGeometry()`, `widgetEvent()`; static invalidation-propagation toggles.
- **Dependencies**: `QGraphicsLayoutItem` inheritance; Qt widgets export/config macros.
- **Integration role**: Defines extension points for all custom/subclass layouts.
- **Risks**: Subclasses must uphold parent/ownership invariants on `removeAt()` and call base where required.
- **Study notes**: `addChildLayoutItem()` is protected convenience API for subclass insertion logic.

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicslayout_p.cpp`
- **Purpose**: Internal helpers for parenting, margin resolution, recursive activation, and moving layout items across layout trees.
- **Important symbols/config**: `reparentChildItems()`, `getMargin()`, `visualDirection()`, `addChildLayoutItem()`, `activateRecursive()`, `removeLayoutItemFromLayout()` helper.
- **Dependencies**: `QGraphicsLayout` public virtual iteration APIs, `QGraphicsWidget` style/layoutDirection, debug env `QT_GRAPHICSLAYOUT_DEBUG`.
- **Integration role**: Shared implementation plumbing used by all `QGraphicsLayout` subclasses.
- **Risks**: Recursive tree walks can be deep/costly; `activateRecursive()` contains an in-code suspicious comment on legacy path behavior, indicating historical fragility.
- **Study notes**: Automatic reparenting is central to keeping `QGraphicsItem` and layout hierarchies consistent.

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicslayout_p.h`
- **Purpose**: Private declarations for layout internals and style-spacing helper cache.
- **Important symbols/config**: `QGraphicsLayoutPrivate` fields `left/top/right/bottom` (default `-1` style-driven), `activated`; `QLayoutStyleInfo` helper; debug gate `qt_graphicsLayoutDebug()`.
- **Dependencies**: `QGraphicsLayoutItemPrivate`, `QStyle`, `QWidget`, `QStyleOption`.
- **Integration role**: Internal state backbone for base and derived layouts.
- **Risks**: Private API instability is explicit; consumers must remain internal-only.
- **Study notes**: Margins default differently for top-level layout vs sublayout (style-derived vs zero).

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicslayoutitem.cpp`
- **Purpose**: Base layout-item mechanics: geometry constraints, size-hint caching/normalization, parent-layout linkage, ownership and emptiness semantics.
- **Important symbols/config**: `effectiveSizeHints()` cache logic, `normalizeHints()`, `setGeometry()`, `effectiveSizeHint()`, `updateGeometry()`, `ownedByLayout`, `graphicsItem` pointer.
- **Dependencies**: `QGraphicsLayout` iteration for recursive features, `QGraphicsItemPrivate` hidden-state check, size policy APIs.
- **Integration role**: Fundamental contract used by both widgets and layouts in Graphics View layout computations.
- **Risks**: `graphicsItem` is non-owning and can dangle unless cleared by owner; destructor removes itself from parent layout via linear scan; one comment flags potential size-policy mismatch in hint handling.
- **Study notes**: Cache split between unconstrained and constrained hints (`cachedConstraint` path) is critical for performance behavior.

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicslayoutitem.h`
- **Purpose**: Public abstract interface for layout-manageable items.
- **Important symbols/config**: Size-policy/hint setters, `setGeometry()`, `contentsRect()`, `effectiveSizeHint()`, `isEmpty()`, `parentLayoutItem()`, `ownedByLayout()`, protected `sizeHint()` pure virtual.
- **Dependencies**: `QSizePolicy`, `QGraphicsItem`, Qt event/types.
- **Integration role**: Shared API surface for `QGraphicsWidget`, `QGraphicsLayout`, and custom items.
- **Risks**: Incorrect subclass implementations of `sizeHint()`/`setGeometry()` can destabilize parent layout behavior.
- **Study notes**: Inline convenience accessors route through effective hints, not raw subclass hints.

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicslayoutitem_p.h`
- **Purpose**: Private storage/model for `QGraphicsLayoutItem`.
- **Important symbols/config**: Bitfields for cache dirty flags and layout/ownership flags; cached hint arrays; `parent` pointer; `graphicsItem` pointer; helper methods for size hint mutation.
- **Dependencies**: Qt core/widget private headers and forward-declared graphics types.
- **Integration role**: Central internal state used by item/layout computations and invalidation propagation.
- **Risks**: Pointer-heavy internal state requires strict lifecycle discipline; private ABI not stable.
- **Study notes**: `hasHeightForWidth()/hasWidthForHeight()` recursively inspects child layouts/widgets.

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicslayoutstyleinfo.cpp`
- **Purpose**: Graphics-layout-specific adapter over style spacing/margin APIs.
- **Important symbols/config**: `QGraphicsLayoutStyleInfo::style()`, `spacing()`, `perItemSpacing()`, `combinedLayoutSpacing()`, `windowMargin()`.
- **Dependencies**: `QGraphicsLayoutPrivate` parent item lookup, `QGraphicsWidget::style()`, fallback `QApplication::style()`.
- **Integration role**: Supplies style metrics to layout engines (notably linear/grid engine calls).
- **Risks**: Lazy mutable style cache can become stale without `invalidate()`; uses a synthetic `QWidget` for style option context.
- **Study notes**: Distinguishes graphics-widget style from app-global style based on parent item availability.

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicslayoutstyleinfo_p.h`
- **Purpose**: Private declaration of style-info adapter class.
- **Important symbols/config**: Inherits `QAbstractLayoutStyleInfo`; stores `m_layout`, mutable `m_style`, `QStyleOption`, `unique_ptr<QWidget>`.
- **Dependencies**: QtGui private layout-style interface and Widgets style types.
- **Integration role**: Internal abstraction boundary between graphics layouts and style system.
- **Risks**: Private header volatility; const methods mutate caches.
- **Study notes**: `invalidate()` clears style cache and base-class cache together.

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicslinearlayout.cpp`
- **Purpose**: Concrete 1D layout (`horizontal`/`vertical`) for `QGraphicsLayoutItem`s, backed by grid-layout engine internals.
- **Important symbols/config**: `QGraphicsLinearLayoutPrivate` with `orientation`, `QGraphicsGridLayoutEngine engine`, `styleInfo`; APIs `insertItem`, `insertStretch`, spacing/stretch/alignment setters, `setGeometry`, `sizeHint`, overridden `invalidate`.
- **Dependencies**: `QGraphicsLayout` base behavior, `QGraphicsGridLayoutEngine` private API, `QGraphicsLayoutStyleInfo`.
- **Integration role**: Primary user-facing graphics linear layout; integrates into generic layout activation and style-spacing pipeline.
- **Risks**: Internal engine item ownership is manual (`new`/`delete`); index validation warns but does not throw; orientation transpose mutates engine structure.
- **Study notes**: Layout direction affects margin interpretation (`RightToLeft` swaps left/right before geometry application).

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicslinearlayout.h`
- **Purpose**: Public API for graphics linear layout.
- **Important symbols/config**: Orientation control, add/insert/remove, spacing and stretch, per-item alignment, overrides for geometry/count/itemAt/sizeHint/invalidate.
- **Dependencies**: Inherits `QGraphicsLayout`.
- **Integration role**: User-level layout class equivalent to QWidget-side box layouts.
- **Risks**: Caller must manage removed items’ lifecycle.
- **Study notes**: `addItem`/`addStretch` are inline wrappers over indexed insertion.

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsproxywidget.cpp`
- **Purpose**: Bridge layer embedding `QWidget` trees into `QGraphicsScene` via `QGraphicsWidget` proxy, including event/geometry/state synchronization.
- **Important symbols/config**: `setWidget_helper()`, `sendWidgetMouseEvent()`, `sendWidgetKeyEvent()`, `event()/eventFilter()`, geometry sync methods, focus traversal helpers, drag/drop and wheel forwarding, `createProxyForChildWidget()`.
- **Dependencies**: Deep coupling to QWidget/QApplication internals (`QWidgetPrivate`, `QApplicationPrivate`), scene event classes, input method, style/font/palette propagation.
- **Integration role**: Enables mixed QWidget + Graphics View UIs; auto-proxies popup/subwindows and keeps bidirectional state parity.
- **Risks**: Complex reentrancy/feedback-loop prevention relies on mode flags; many edge-case code paths (focus, hover compression, wheel phases, drag receiver changes). Not suitable for high-performance/OpenGL viewport combinations per docs.
- **Study notes**: Embedding requires top-level widget or descendant of already embedded widget; `WA_DontShowOnScreen` and proxy registration in widget private are key mechanics.

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsproxywidget.h`
- **Purpose**: Public/protected interface for proxy widget embedding and event overrides.
- **Important symbols/config**: `setWidget/widget`, `subWidgetRect`, many event handler overrides, `newProxyWidget` extensibility slot, `Type=12`.
- **Dependencies**: Inherits `QGraphicsWidget`; Qt object system (`Q_OBJECT`, slot).
- **Integration role**: External API used by `QGraphicsScene::addWidget()` workflows and subclass customization.
- **Risks**: Subclass overrides must preserve base synchronization semantics.
- **Study notes**: `newProxyWidget` is the designed hook for custom child-proxy construction.

### `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsproxywidget_p.h`
- **Purpose**: Private state and helpers for proxy-widget internals.
- **Important symbols/config**: `ChangeMode` enum (`NoMode`, `ProxyToWidgetMode`, `WidgetToProxyMode`), pointer tracking (`widget`, `lastWidgetUnderMouse`, `embeddedMouseGrabber`, `dragDropWidget`), focus/input/geometry helpers.
- **Dependencies**: `QGraphicsWidgetPrivate`, `QPointer`, scene/widget event types.
- **Integration role**: Core machinery that enforces safe bidirectional sync and event translation.
- **Risks**: State-machine complexity; wrong mode transitions can create loops or stale sync.
- **Study notes**: Bitfield-packed mode flags emphasize frequent, low-overhead transitions during event processing.

