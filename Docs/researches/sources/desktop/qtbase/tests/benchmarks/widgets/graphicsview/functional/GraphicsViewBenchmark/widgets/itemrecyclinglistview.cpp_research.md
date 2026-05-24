# Research: sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/itemrecyclinglistview.cpp

Source group: `group-017019-e0812fca6290`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/abstractitemcontainer.cpp`
- **Purpose:** Base buffered container for `AbstractViewItem` instances; keeps a visible/reusable item window in sync with view geometry and model index range.
- **Important symbols/config:** `m_items`, `m_itemView`, `m_prototype`, `m_bufferSize`, `m_twoColumns`; core methods `updateItemBuffer()`, `insertItem()`, `findFirstAndLastVisibleBufferIndex()`.
- **Dependencies:** `AbstractItemView`, `AbstractViewItem`, `QGraphicsLayout`, `ScrollBar`.
- **Integration role:** Virtualized-list core used by concrete containers (e.g., `ListItemContainer`) to add/remove items from layout while `AbstractItemView` drives model/index changes.
- **Risks:** raw-pointer ownership (`m_prototype`, `m_items`), edge-case logic in `removeItem()` when list becomes empty, and buffer pruning code does redundant remove (`take*` then `removeOne`).
- **Study notes:** This is the key virtualization primitive; understand event-triggered rebalance (`LayoutRequest`, resize via filter) before touching scrolling behavior.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/abstractitemcontainer.h`
- **Purpose:** Abstract API/contract for item containers with buffering and layout integration.
- **Important symbols/config:** Pure virtuals `adjustVisibleContainerSize`, `addItemToVisibleLayout`, `removeItemFromVisibleLayout`, `setListItemCaching`.
- **Dependencies:** `GvbWidget`, `QModelIndex`, forward decls of view/item classes.
- **Integration role:** Extension point between generic view logic and concrete list/grid container implementations.
- **Risks:** API requires subclasses to keep layout and `m_items` coherent; no ownership annotations.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/abstractitemview.cpp`
- **Purpose:** Model-driven scrollable item view controller (selection, row insert/remove handling, index traversal, container geometry refresh).
- **Important symbols/config:** `setModel()`, `setContainer()`, `rowsInserted/rowsRemoved/reset/layoutChanged`, `scrollContentsBy()`, `refreshContainerGeometry()`.
- **Dependencies:** `AbstractScrollArea`, `AbstractItemContainer`, `QItemSelectionModel`, `Scroller`, `ScrollBar`.
- **Integration role:** Bridges Qt model signals to container item lifecycle and scrollbar position-driven item reuse.
- **Risks:** signal disconnect/connect name mismatches (`_q_*` vs actual slots), invalid-index removal path (`removeItem(QModelIndex())`), brittle row-to-index assumptions.
- **Study notes:** Read together with `AbstractItemContainer::updateItemBuffer()`; scrolling correctness depends on both sides.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/abstractitemview.h`
- **Purpose:** Abstract interface for model-backed recycled item views.
- **Important symbols/config:** pure virtual `listItemCaching()` / `setListItemCaching(bool)`, protected event/slot hooks.
- **Dependencies:** Qt model/selection classes, `AbstractScrollArea`, `Scroller`.
- **Integration role:** Base class for `ItemRecyclingListView` and similar views.
- **Risks:** mixed `QPersistentModelIndex` + manual index math requires careful model assumptions (flat rows).

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/abstractscrollarea.cpp`
- **Purpose:** Custom graphics-widget scroll area with own horizontal/vertical `ScrollBar` and viewport item.
- **Important symbols/config:** `setViewport()`, scrollbar policies, `adjustScrollBars()`, slider signal handlers.
- **Dependencies:** `GvbWidget`, `ScrollBar`, `QGraphicsSceneResizeEvent`.
- **Integration role:** Shared scrolling substrate for list and web views.
- **Risks:** replacing viewport detaches child items (lifecycle surprises), geometry math assumes stable scrollbar size hints.
- **Study notes:** Subclasses override `scrollContentsBy()` only; all scrollbar input funnels here.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/abstractscrollarea.h`
- **Purpose:** Declares scroll-area abstraction and viewport-changed signal.
- **Important symbols/config:** policies, `verticalScrollBar()`, `horizontalScrollBar()`, `scrollContentsBy` hook.
- **Dependencies:** `GvbWidget`, forward-declared `ScrollBar`.
- **Integration role:** Base for `AbstractItemView`, `SimpleListView`, `WebView`.
- **Risks:** no explicit ownership docs for externally set viewport.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/abstractviewitem.cpp`
- **Purpose:** Minimal base item bound to model index with update hook.
- **Important symbols/config:** `m_index`, `setModelIndex()` triggers `updateItemContents()`.
- **Dependencies:** `GvbWidget`; conceptually paired with `AbstractItemView`.
- **Integration role:** Polymorphic item used by container/view virtualization.
- **Risks:** default no-op content/theme/cache methods can hide missing subclass implementations.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/abstractviewitem.h`
- **Purpose:** Interface for concrete reusable item widgets.
- **Important symbols/config:** pure virtuals `newItemInstance`, `setModel`, `data`, `setData`, `setTwoColumns`.
- **Dependencies:** `GvbWidget`, includes `abstractitemview.h`, `listitem.h`.
- **Integration role:** Contract fulfilled by `RecycledListItem`.
- **Risks:** tight header coupling (includes heavy UI headers), raw pointer members.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/backgrounditem.cpp`
- **Purpose:** Themed background pixmap item that re-rasterizes on resize/theme change.
- **Important symbols/config:** `m_fileName`, `m_background`, `themeChange()`.
- **Dependencies:** `Theme`, painter/graphics resize events.
- **Integration role:** Scene backdrop in `MainView`.
- **Risks:** resize-triggered pixmap regeneration can be costly on continuous resizes.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/backgrounditem.h`
- **Purpose:** Header for themed background widget.
- **Important symbols/config:** overrides `paint`, `resizeEvent`, slot `themeChange`.
- **Dependencies:** `GvbWidget`, `QPixmap`.
- **Integration role:** visual foundation layer.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/button.cpp`
- **Purpose:** Custom graphics button with text child, themed background, press/release/click signals.
- **Important symbols/config:** PIMPL `ButtonPrivate`, `m_selected` overlay, `sizeHint()` via font metrics.
- **Dependencies:** `Theme`, `QGraphicsSimpleTextItem`, mouse events.
- **Integration role:** Used by `Menu` for action entries.
- **Risks:** no base event calls; theme slot updates font only (background refreshed elsewhere).

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/button.h`
- **Purpose:** Public button API/signals.
- **Important symbols/config:** `clicked/pressed/released`, `setBackground`, `select`.
- **Dependencies:** `QGraphicsWidget`.
- **Integration role:** menu/topbar interaction primitives.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/commandline.cpp`
- **Purpose:** Parses benchmark CLI flags into `Settings`.
- **Important symbols/config:** options `-manual`, `-resolution`, `-opengl`, `-rotation`, `-subtree-cache`, `-fps`, `-items`.
- **Dependencies:** `Settings`, Qt string parsing, compile-time `QT_NO_OPENGL`.
- **Integration role:** Runtime configuration entry point for benchmark mode and manual mode behavior.
- **Risks:** mutates `argv` in place, limited unknown-option validation, manual-mode gating is strict but coarse.
- **Study notes:** Flag semantics matter for reproducibility of measured runs.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/commandline.h`
- **Purpose:** Declares CLI parser function.
- **Important symbols/config:** `readSettingsFromCommandLine`.
- **Dependencies:** `Settings`.
- **Integration role:** called by app bootstrap.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/dummydatagen.cpp`
- **Purpose:** Loads resource text lists and generates randomized contact-like data.
- **Important symbols/config:** country/first/last name lists; `randomIconItem`, `randomStatusItem`.
- **Dependencies:** Qt resource files, `Theme` pixmap path, `QRandomGenerator`.
- **Integration role:** synthetic dataset generation for list benchmarks.
- **Risks:** no file-open error checks; randomness/alternating gender toggle is simplistic and stateful.
- **Study notes:** Useful for deterministic test additions if seeded path is added later.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/dummydatagen.h`
- **Purpose:** Interface for random dummy data provider.
- **Important symbols/config:** name/phone/icon/status generators.
- **Dependencies:** `QObject`, `QStringList`.
- **Integration role:** feeds model item creation code.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/gvbwidget.cpp`
- **Purpose:** Thin `QGraphicsWidget` subclass base.
- **Important symbols/config:** overrides `keyPressEvent` as no-op.
- **Dependencies:** QtGui.
- **Integration role:** common ancestor for many benchmark widgets.
- **Risks:** swallowing key events by default may hide input bugs unless subclasses forward explicitly.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/gvbwidget.h`
- **Purpose:** Declaration of shared widget base class.
- **Important symbols/config:** constructor defaults, virtual `keyPressEvent`.
- **Dependencies:** `QGraphicsWidget`.
- **Integration role:** uniform type for benchmark custom widgets.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/iconitem.cpp`
- **Purpose:** Renders icon pixmaps/SVGs with caching, rotation, optional smooth transform and opacity effect.
- **Important symbols/config:** `reload()`, `m_filename`, `m_pixmap`, `setOpacityEffectEnabled`.
- **Dependencies:** `QSvgRenderer`, `QPixmapCache`, `QGraphicsOpacityEffect`.
- **Integration role:** icon subcomponent inside `ListItem` and top-level themed UI.
- **Risks:** `reload()` called from paint path; expensive fallback when cache misses.
- **Study notes:** cache key is filename+dimensions; global `QPixmapCache` pressure may affect benchmark variance.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/iconitem.h`
- **Purpose:** API for configurable icon widget.
- **Important symbols/config:** file name, rotation, smoothing, opacity effect toggles.
- **Dependencies:** `GvbWidget`.
- **Integration role:** reusable image primitive in list rows and UI chrome.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/itemrecyclinglist.cpp`
- **Purpose:** High-level recycled list widget using model + recycled view/container pipeline.
- **Important symbols/config:** constructs `ListModel` + `ListItemContainer`, theme refresh path, keyboard scrolling, `setTwoColumns`.
- **Dependencies:** `ItemRecyclingListView`, `ListModel`, `RecycledListItem`, `Theme`, `ScrollBar`.
- **Integration role:** primary benchmark list implementation for item-recycling scenario.
- **Risks:** key handler has suspicious missing braces causing possible null dereference on empty list; static casts assume container type.
- **Study notes:** compare behavior against `SimpleList` for non-recycled baseline.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/itemrecyclinglist.h`
- **Purpose:** Public interface for recycled list wrapper.
- **Important symbols/config:** item insert/add/take, caching toggles, theme slot.
- **Dependencies:** list/model/view abstractions.
- **Integration role:** external API consumed by benchmark scenarios.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/itemrecyclinglistview.cpp`
- **Purpose:** Narrow specialization of `AbstractItemView` for top-level row insertion/removal routing.
- **Important symbols/config:** `setCurrentRow`, overridden `rowsInserted/rowsRemoved` parent check.
- **Dependencies:** `AbstractItemView`.
- **Integration role:** enforces flat-root behavior for recycling list.
- **Risks:** local `m_rootIndex` is never changed (always invalid), so only root inserts/removals are handled.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/itemrecyclinglistview.h`
- **Purpose:** Declaration for recycled-list view specialization.
- **Important symbols/config:** abstract caching API preserved, row helpers.
- **Dependencies:** `AbstractItemView`.
- **Integration role:** intermediate base for `ItemRecyclingList`.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/label.cpp`
- **Purpose:** Lightweight text label based on `QGraphicsSimpleTextItem`.
- **Important symbols/config:** `setFlag(ItemHasNoContents)`, font/text setters, text-based size hints.
- **Dependencies:** `GvbWidget`, Qt text metrics.
- **Integration role:** text rows within `ListItem`.
- **Risks:** no custom paint (intentional) means layout/text metrics are sole geometry driver.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/label.h`
- **Purpose:** Label widget declaration.
- **Important symbols/config:** text/font API, custom size hint.
- **Dependencies:** `GvbWidget`.
- **Integration role:** reusable text component.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/listitem.cpp`
- **Purpose:** Composite contact-row widget (icons + multi-line text + styling).
- **Important symbols/config:** `ItemData` metatype serialization, `setIcon`, `setText`, `setData/data`, paint with border/background/rounding.
- **Dependencies:** `IconItem`, `Label`, graphics layouts, `Theme`-driven styles.
- **Integration role:** visual payload for both simple and recycled list entries.
- **Risks:** heavy use of `static_cast` from generic layout items; assumes consistent item types and presence.
- **Study notes:** `data()/setData()` is key for recycling transfer (model -> item clone/update).

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/listitem.h`
- **Purpose:** List row class declaration with text/icon slot enums.
- **Important symbols/config:** `TextPos`, `IconItemPos`, style setters.
- **Dependencies:** `IconItem`, `Label`, `GvbWidget`.
- **Integration role:** shared row type across list implementations.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/listitemcache.cpp`
- **Purpose:** `QGraphicsEffect` that caches rendered list item pixmap and blits on draw.
- **Important symbols/config:** `m_cacheKey`, `m_visibleRect`, `drawSource`.
- **Dependencies:** `QPixmapCache`, `QGraphicsEffect`.
- **Integration role:** optional per-row cache path used to benchmark subtree/item caching.
- **Risks:** full-item pixmap allocations on visibility changes can spike memory and invalidate cache benefits.
- **Study notes:** benchmark toggle point for cache vs no-cache comparisons.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/listitemcache.h`
- **Purpose:** List item cache effect declaration.
- **Important symbols/config:** overrides `draw`, `sourceChanged`.
- **Dependencies:** `QGraphicsEffect`, `QPixmapCache`.
- **Integration role:** plug-in effect for list row rendering.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/listitemcontainer.cpp`
- **Purpose:** Concrete `AbstractItemContainer` for recycled list rows in vertical linear layout.
- **Important symbols/config:** `m_layout`, `m_listItemCaching`, overridden `maxItemCountInItemBuffer`.
- **Dependencies:** `AbstractItemContainer`, `RecycledListItem`, `ListItemCache`, `ItemRecyclingList`.
- **Integration role:** manages visible recycled row widgets and row-level cache effect toggling.
- **Risks:** static casts assume every buffered item is `RecycledListItem`; heuristic buffer sizing uses magic constants.
- **Study notes:** this file controls recycling aggressiveness (`guess = ceil(viewH/itemH) + bufferSize`).

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/listitemcontainer.h`
- **Purpose:** Header for recycled-list container implementation.
- **Important symbols/config:** caching API per-item and global, two-column override.
- **Dependencies:** `AbstractItemContainer`, `QGraphicsLinearLayout`.
- **Integration role:** concrete container plugged into `ItemRecyclingList`.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/listmodel.cpp`
- **Purpose:** `QAbstractListModel` storing `RecycledListItem*` as backing rows.
- **Important symbols/config:** `m_items`, `rowCount`, `data`, `insert`, `appendRow`, `takeItem`.
- **Dependencies:** Qt model API, `RecycledListItem`.
- **Integration role:** data source for recycled list benchmark.
- **Risks:** `clear()` is recursively self-calling (infinite recursion bug), `item()` bounds check allows `row == count`, ownership/lifetime of removed items is manual.
- **Study notes:** this is the most critical correctness defect in this group.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/listmodel.h`
- **Purpose:** Model interface for list rows.
- **Important symbols/config:** insert/append/take/clear APIs.
- **Dependencies:** `QAbstractListModel`.
- **Integration role:** model contract used by `ItemRecyclingList`.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/listwidget.cpp`
- **Purpose:** Wrapper composing `SimpleListView` into a `GvbWidget`, adding kinetic scroller hookup.
- **Important symbols/config:** delegates add/insert/take/item/caching/two-columns to `m_listView`.
- **Dependencies:** `SimpleListView`, `Scroller`, `ScrollBar`.
- **Integration role:** non-model list container used by `SimpleList`.
- **Risks:** mostly pass-through; behavior risks inherited from `SimpleListView`.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/listwidget.h`
- **Purpose:** Public API for wrapper list widget.
- **Important symbols/config:** item CRUD and cache/two-column toggles.
- **Dependencies:** `SimpleListView`, `Scroller`, `GvbWidget`.
- **Integration role:** intermediate abstraction for simple list benchmark.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/mainview.cpp`
- **Purpose:** Main `QGraphicsView` host: scene construction, top bar/menu/background, test widget placement, FPS tracking, rotation, optional OpenGL viewport.
- **Important symbols/config:** `construct()`, `rotateContent`, `resizeContent`, `paintEvent` FPS accounting, `m_imageBasedRendering`.
- **Dependencies:** `Menu`, `TopBar`, `BackgroundItem`, `Theme`, optionally `QOpenGLWidget`.
- **Integration role:** top-level benchmark shell and interaction hub.
- **Risks:** image-based rendering path renders offscreen pixmap but does not present it, legacy keycode literals, manual ownership complexity.
- **Study notes:** confirm intended semantics of `m_imageBasedRendering` before using for perf conclusions.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/mainview.h`
- **Purpose:** Main benchmark view interface.
- **Important symbols/config:** FPS API, rotation slot, repaint signal.
- **Dependencies:** `QGraphicsView`, UI component forward decls, `Settings`.
- **Integration role:** app-level orchestrator.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/menu.cpp`
- **Purpose:** Keyboard-navigable popup menu composed of `Button` items.
- **Important symbols/config:** `menuShowHide`, selection index handling, `themeChange`.
- **Dependencies:** `Button`, `Theme`, `QGraphicsLinearLayout`.
- **Integration role:** overlays `MainView` for commands/theme actions.
- **Risks:** hardcoded key codes and manual item lifetime management; UX tied to old S60-style key mapping.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/menu.h`
- **Purpose:** Menu widget declaration.
- **Important symbols/config:** `addMenuItem`, visibility query, key handling.
- **Dependencies:** Qt graphics classes, `Button`.
- **Integration role:** interactive control surface in benchmark UI.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/recycledlistitem.cpp`
- **Purpose:** Concrete `AbstractViewItem` that wraps one or two `ListItem` visuals and binds to model row data.
- **Important symbols/config:** `m_item/m_item2`, `updateItemContents`, `setTwoColumns`, `effectiveSizeHint`.
- **Dependencies:** `ListItem`, `QGraphicsGridLayout`, `QAbstractItemModel`.
- **Integration role:** recyclable row widget prototype cloned by container.
- **Risks:** two-column duplicate content model (same data on both columns) may be intentional but non-obvious.
- **Study notes:** investigate if second column should map to different model index in future enhancements.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/recycledlistitem.h`
- **Purpose:** Declaration of recyclable list row item.
- **Important symbols/config:** exposes `item()` accessor, model/data methods.
- **Dependencies:** `AbstractViewItem`.
- **Integration role:** prototype/instance type for recycled list.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/resourcemoninterface.h`
- **Purpose:** Plugin-style interface for CPU/memory measurement.
- **Important symbols/config:** `MemoryAllocation`, `CpuUsage`, prepare/begin/end measurement methods, `Q_DECLARE_INTERFACE`.
- **Dependencies:** Qt interface macros and scalar types.
- **Integration role:** optional resource-monitor extension point (likely platform-specific legacy support).
- **Risks:** header omits direct includes for `QString/qint64/qreal`; depends on transitive includes.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/scrollbar.cpp`
- **Purpose:** Custom themed scrollbar with draggable cursor pixmap and slider-value signaling.
- **Important symbols/config:** `ScrollBarPrivate`, `sliderPosition/sliderSize`, `updateSlider()`.
- **Dependencies:** `Theme`, mouse events, `QGraphicsWidget`.
- **Integration role:** shared input/output control for all custom scroll areas.
- **Risks:** `setSliderPosition` comparison logic is ineffective after assignment, divide-by-zero risk when `sliderSize == 0`.
- **Study notes:** scroll precision and feel are dominated here and in `Scroller`.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/scrollbar.h`
- **Purpose:** Scrollbar API/signals declaration.
- **Important symbols/config:** `sliderPressed`, `sliderPositionChange`, `setSliderSize`.
- **Dependencies:** `QGraphicsWidget`.
- **Integration role:** contract used by `AbstractScrollArea`.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/scroller.cpp`
- **Purpose:** Gesture/mouse-driven manual + kinetic scrolling controller via event filter + timer state machine.
- **Important symbols/config:** states `Stopped/Started/ManualScrolling/AutoScrolling`, `updateScrolling()`, `mapToScrollArea`.
- **Dependencies:** `AbstractScrollArea`, `ScrollBar`, cursor/global position mapping.
- **Integration role:** inertia behavior layer attached to list views.
- **Risks:** release-event type mismatch (`MouseButtonRelease` vs GraphicsScene release) can break transitions; consumes mouse events broadly.
- **Study notes:** if scroll interaction bugs appear, inspect state transitions first.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/scroller.h`
- **Purpose:** Public wrapper for private kinetic scroller implementation.
- **Important symbols/config:** `setScrollable`, `setScrollFactor`, `stopScrolling`, private event filter.
- **Dependencies:** QObject, private slot machinery.
- **Integration role:** reusable behavior object installed as event filter by views.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/scroller_p.h`
- **Purpose:** Private implementation details for scroller state/timing.
- **Important symbols/config:** speed vectors, timers, slowdown accumulator, viewport mapping helper.
- **Dependencies:** Qt timing/point types, `Scroller`.
- **Integration role:** isolates algorithm internals from public API.
- **Risks:** private header warns unstable API; not safe for external coupling.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/settings.cpp`
- **Purpose:** Initializes benchmark settings defaults.
- **Important symbols/config:** default `m_listItemCount=200`, angle 0, size (0,0), options empty-initialized.
- **Dependencies:** `Settings` class.
- **Integration role:** baseline config object used by CLI and app startup.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/settings.h`
- **Purpose:** Settings value object with options flags and sizing/rendering params.
- **Important symbols/config:** `Option` enum (`UseListItemCache`, `UseOpenGL`, etc.), getters/setters.
- **Dependencies:** Qt core types, `QFlags`.
- **Integration role:** central run configuration.
- **Risks:** `NoOptions = 0x1` (non-zero) is unconventional; empty/default flag semantics may be confusing.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/simplelist.cpp`
- **Purpose:** Simple non-model list benchmark wrapper around `ListWidget`.
- **Important symbols/config:** add/insert/take/item delegates, key-based vertical scroll stepping.
- **Dependencies:** `ListWidget`, `ListItem`, `ScrollBar`.
- **Integration role:** baseline list implementation to compare against recycled model-driven list.
- **Risks:** input behavior uses static timing state and assumes scrollbar availability.
- **Study notes:** good comparison target when measuring recycling overhead/benefit.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/simplelist.h`
- **Purpose:** Public API for simple list wrapper.
- **Important symbols/config:** item management, caching toggles, two-column toggles, key handler.
- **Dependencies:** `GvbWidget`, `ListWidget`, `ListItem`.
- **Integration role:** consumer-facing simple list component.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/simplelistview.cpp`
- **Purpose:** Legacy scrollable list view with direct `QGraphicsGridLayout` item management and optional per-item cache effect.
- **Important symbols/config:** `SimpleListViewPrivate` (`m_content`, `m_layout`, `m_twoColumns`, `m_listItemCaching`), `resizeScrollBars`, `updateListContents`.
- **Dependencies:** `AbstractScrollArea`, `ListItem`, `ListItemCache`, `Theme`, graphics layouts/events.
- **Integration role:** core engine under `ListWidget`/`SimpleList`.
- **Risks:** many type assumptions via static casts; manual item reordering for insert/remove/two-column is error-prone; duplicate includes indicate legacy maintenance style.
- **Study notes:** useful to contrast with model/view path (`AbstractItemView` + `ListItemContainer`).

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/simplelistview.h`
- **Purpose:** Interface for simple layout-based list view.
- **Important symbols/config:** item CRUD, caching slots, two-column toggles, scroll/resize overrides.
- **Dependencies:** `AbstractScrollArea`, `ScrollBar`.
- **Integration role:** reusable list view for direct widget rows.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/theme.cpp`
- **Purpose:** Global theme singleton managing fonts, pixmap root path, list styling, icon transforms.
- **Important symbols/config:** themes `Blue/Lime`, `setTheme`, `pixmap()`, style hashes.
- **Dependencies:** `QSvgRenderer`, `QPainter`, `ListItem::IconItemPos`.
- **Integration role:** styling backbone across nearly all widgets via `themeChanged()` signal.
- **Risks:** frequent SVG rasterization on size changes; theme strings are hardcoded and case-matched manually.
- **Study notes:** theme signal fan-out is broad; measure redraw impact when toggling.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/theme.h`
- **Purpose:** Theme API declaration and style/font accessors.
- **Important symbols/config:** singleton `Theme::p()`, enum-based font/style access, `themeChanged` signal.
- **Dependencies:** Qt painting/font classes, `ListItem`.
- **Integration role:** shared UI configuration service.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/themeevent.cpp`
- **Purpose:** Implements lightweight custom event carrying theme name.
- **Important symbols/config:** constructor stores `m_theme`.
- **Dependencies:** `ThemeEvent` header.
- **Integration role:** alternate event-based theme propagation path (less used than signal/slot).

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/themeevent.h`
- **Purpose:** Declares custom `QEvent` subtype for theme changes.
- **Important symbols/config:** global `ThemeEventType`, `getTheme()`.
- **Dependencies:** `QEvent`, `QString`.
- **Integration role:** potential cross-component messaging for theme changes.
- **Risks:** mutable global event type symbol in header can create ODR/consistency hazards.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/topbar.cpp`
- **Purpose:** Manually rendered top bar with themed pixmaps, title/status text, and clickable status area.
- **Important symbols/config:** orientation-dependent asset selection, `resizeEvent` heavy geometry recompute, `themeChange`.
- **Dependencies:** `Theme`, `MainView` (for rotation), painter APIs.
- **Integration role:** fixed chrome at top of `MainView`; emits `clicked` to toggle menu.
- **Risks:** expensive repeated rasterization/scaling on resize, `static_cast<MainView*>` assumption, many magic ratios/constants.
- **Study notes:** behavior is highly pixel-tuned; layout refactor would be non-trivial.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/topbar.h`
- **Purpose:** Top bar widget declaration and state.
- **Important symbols/config:** orientation enum, `getStatusBarLocation`, click signal.
- **Dependencies:** `GvbWidget`, Qt containers/types.
- **Integration role:** top-level decorative/interactive component.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/webview.cpp`
- **Purpose:** Scrollable web content widget built on `QGraphicsWebView` with custom scrollbar integration; includes optional tile caching logic.
- **Important symbols/config:** `WebViewPrivate::adjustSize`, load slots, `scrollContentsBy`, motion timer.
- **Dependencies:** `QtWebKit` classes, `AbstractScrollArea`, `ScrollBar`.
- **Integration role:** benchmark scenario for web content rendering and scrolling.
- **Risks:** QtWebKit is legacy/deprecated; `WebView` destructor does not delete `d` (leak), cache path is mostly disabled/commented.
- **Study notes:** if re-enabled, evaluate `WebViewCache` correctness/perf before relying on it.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/webview.h`
- **Purpose:** WebView public declaration with private-slot forwarding.
- **Important symbols/config:** `setUrl`, scroll/resize/sizeHint overrides, private slot macros.
- **Dependencies:** `AbstractScrollArea`, `ScrollBar`.
- **Integration role:** embeddable web benchmark component.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/widgets/webview_p.h`
- **Purpose:** Private support types for WebView and tile-cache effect.
- **Important symbols/config:** `WebViewPrivate` state (`web`, `cache`, `motionTimer`), `WebViewCache` tile vectors.
- **Dependencies:** `QtWebKit`, `QGraphicsEffect`, `QPixmapCache`.
- **Integration role:** encapsulates load/resize behavior and optional tile render cache.
- **Risks:** `WebViewCache::draw(QPainter*, QGraphicsEffectSource*)` is non-standard for overriding `QGraphicsEffect::draw`, suggesting dead/legacy code path.

