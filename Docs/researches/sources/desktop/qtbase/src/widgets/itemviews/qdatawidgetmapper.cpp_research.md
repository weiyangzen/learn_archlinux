# Research: sources/desktop/qtbase/src/widgets/itemviews/qdatawidgetmapper.cpp

Source group: `group-014839-7113da884163`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/itemviews/qcolumnview.cpp`
- Purpose: Implements `QColumnView` behavior as a cascading multi-column tree browser (`QAbstractItemView` subclass), including column creation, navigation, scrolling, preview column, and resize grips.
- Important symbols/configuration: `QColumnView`, `QColumnViewPrivate`, `QColumnViewDelegate`, `QColumnViewPreviewColumn`; gated by `QT_CONFIG(columnview)` and optional `QT_CONFIG(animation)` branches for horizontal scroll animation.
- Dependencies: Uses `QAbstractItemView` internals, `QListView`, `QItemSelectionModel`, `QPropertyAnimation`, `QStyle`, and private signal wiring (`QObjectPrivate::connect`); depends on `qcolumnview_p.h` and `qcolumnviewgrip_p.h`.
- Integration role: Bridges model hierarchy to per-level child views; forwards child-view signals (`activated/clicked/doubleClicked/...`) to outer `QColumnView`; coordinates selection model handoff across active columns.
- Risks: Complex ownership/lifetime paths (`deleteLater`, dynamic preview column recreation, connection maps), RTL/LTR offset logic, and animation-vs-scrollbar state interactions can cause subtle focus/selection/visibility regressions.
- Study notes: Follow `currentChanged() -> closeColumns()/createColumn() -> changeCurrentColumn()` as the core state machine; `updateScrollbars()` and `doLayout()` are the geometry backbone.

### `sources/desktop/qtbase/src/widgets/itemviews/qcolumnview.h`
- Purpose: Public API surface for `QColumnView`.
- Important symbols/configuration: Properties `resizeGripsVisible`, `previewColumnVisible`; signal `updatePreviewWidget(const QModelIndex&)`; override points `createColumn()` and `initializeColumn()`.
- Dependencies: Inherits `QAbstractItemView`; guarded by `QT_REQUIRE_CONFIG(columnview)`.
- Integration role: Defines extension points for custom per-column view creation and preview behavior while retaining base navigation/selection semantics.
- Risks: Subclassers overriding `createColumn()` must preserve model/delegate/selection setup expectations.
- Study notes: Header cleanly maps to cpp override implementations; use it as API index before reading private logic.

### `sources/desktop/qtbase/src/widgets/itemviews/qcolumnview_p.h`
- Purpose: Private implementation types for `QColumnView`, including preview-column stub view and delegate.
- Important symbols/configuration: `QColumnViewPrivate`, `QColumnViewPreviewColumn`, `QColumnViewDelegate`; `viewConnections` tracked via `QVarLengthFlatMap`; optional animation members under `QT_CONFIG(animation)`.
- Dependencies: `qabstractitemview_p.h`, `QStyledItemDelegate`, `QPropertyAnimation`, `QScrollBar`, Qt private containers.
- Integration role: Centralizes column list, widths, offset, connection bookkeeping, and helper methods called by public class.
- Risks: Private ABI intentionally unstable; connection arrays (`std::array<...,6>`) rely on consistent wiring order; preview view returns mostly empty item-view overrides by design.
- Study notes: `QColumnViewPreviewColumn` is a scrollable container for arbitrary widget, not a true model-backed column.

### `sources/desktop/qtbase/src/widgets/itemviews/qcolumnviewgrip.cpp`
- Purpose: Implements draggable corner grip widget used to resize individual column views.
- Important symbols/configuration: `QColumnViewGrip::moveGrip`, mouse handlers, `gripMoved(int)` signal; cursor set to split handle.
- Dependencies: `QWidget` painting/style controls (`CE_ColumnViewGrip`), mouse global position APIs.
- Integration role: Embedded as `cornerWidget()` of each column; emits actual applied offset so `QColumnViewPrivate::gripMoved()` can shift subsequent columns.
- Risks: Parent cast assumptions (`(QWidget*)parent()`), RTL offset inversion, and continuous resize during mouse move can affect UX/perf.
- Study notes: Double-click snaps column to `sizeHint().width()`; useful when debugging unexpected column width persistence.

### `sources/desktop/qtbase/src/widgets/itemviews/qcolumnviewgrip_p.h`
- Purpose: Private declaration for grip widget and its private state.
- Important symbols/configuration: `QColumnViewGrip`, `QColumnViewGripPrivate::originalXLocation`, `gripMoved(int)` signal.
- Dependencies: `QWidgetPrivate`; guarded by `QT_REQUIRE_CONFIG(columnview)`.
- Integration role: Minimal companion to grip cpp, exposing only internals required by Qt tests/other internals (`Q_AUTOTEST_EXPORT`).
- Risks: Internal-only header; no API stability guarantee.
- Study notes: State is intentionally tiny; behavior complexity sits in cpp event handling.

### `sources/desktop/qtbase/src/widgets/itemviews/qdatawidgetmapper.cpp`
- Purpose: Implements `QDataWidgetMapper`, mapping model sections to editor widgets and syncing both directions.
- Important symbols/configuration: `QDataWidgetMapperPrivate::WidgetMapper`, `submitPolicy` (`AutoSubmit`/`ManualSubmit`), `orientation`-dependent indexing, delegate-driven `commitData/closeEditor`.
- Dependencies: `QAbstractItemModel`, `QAbstractItemDelegate`, default `QStyledItemDelegate`, event filters on mapped widgets, persistent model indexes.
- Integration role: Glue layer for form-style editing on top of model/view; can follow selection changes from external views via `setCurrentModelIndex`.
- Risks: Delegate ownership is external (not deleted), shared delegate warning is significant; mapping uniqueness enforced per widget but section collisions are still user-managed behavior.
- Study notes: Core flow is `setCurrentIndex() -> populate()` for read path and `commit()/submit()` for write path; root-index filtering in `dataChanged()` prevents unrelated updates.

### `sources/desktop/qtbase/src/widgets/itemviews/qdatawidgetmapper.h`
- Purpose: Public API for data-to-widget mapper.
- Important symbols/configuration: Properties `currentIndex`, `orientation`, `submitPolicy`; slots `submit/revert/navigation`; mapping API (`addMapping/removeMapping/...`).
- Dependencies: `QObject` plus model/delegate/widget forward declarations; `QT_REQUIRE_CONFIG(datawidgetmapper)`.
- Integration role: Exposes declarative mapping contract used by widget forms and dialogs.
- Risks: Changing `orientation` clears mappings; callers may miss this and lose bindings.
- Study notes: Read together with cpp docs for behavior guarantees around submit policy and external model changes.

### `sources/desktop/qtbase/src/widgets/itemviews/qfileiconprovider.cpp`
- Purpose: Implements `QFileIconProvider` for `QFileSystemModel` and related views.
- Important symbols/configuration: `QFileIconProviderPrivate::getIcon(QStyle::StandardPixmap)`, per-type icon cache fields, platform path/root handling; Windows `GetDriveType` branch.
- Dependencies: `QStyle` standard icons, platform theme icon resolution (`QAbstractFileIconProviderPrivate::getPlatformThemeIcon`), optional Win32 headers.
- Integration role: Converts `QFileInfo`/`IconType` into appropriate icon with caching and basic fallback logic.
- Risks: Fallback paths can be coarse (e.g., unknown drives), platform-specific behavior divergence, and style/theme dependence for final visuals.
- Study notes: Resolution order is platform theme icon first, then root/drive/file/dir fallback logic.

### `sources/desktop/qtbase/src/widgets/itemviews/qfileiconprovider.h`
- Purpose: Public class declaration for file icon provider.
- Important symbols/configuration: Overrides `icon(IconType)` and `icon(const QFileInfo&)`; PIMPL via `Q_DECLARE_PRIVATE`.
- Dependencies: `QAbstractFileIconProvider`, `QFileInfo`, `QIcon`.
- Integration role: API consumed by filesystem models/views to obtain visual file/dir identity.
- Risks: No custom extension points beyond overriding methods in subclass.
- Study notes: Implementation details (caching/theme) are fully private.

### `sources/desktop/qtbase/src/widgets/itemviews/qfileiconprovider_p.h`
- Purpose: Private storage/logic declaration for icon provider caching and icon selection helpers.
- Important symbols/configuration: Cached mutable `QIcon` members (`file`, `directory`, `home`, etc.), `homePath`, helper overloads `getIcon(...)`.
- Dependencies: `qabstractfileiconprovider_p.h`, `QStyle::StandardPixmap`.
- Integration role: Supports lazy icon initialization and reusable lookups from public methods.
- Risks: Internal-only ABI; mutable cache fields are shared per provider instance and assume GUI-thread usage patterns.
- Study notes: Presence of unused/rare cache members (`ram`, `generic`) is worth checking against platform-theme code paths elsewhere.

### `sources/desktop/qtbase/src/widgets/itemviews/qheaderview.cpp`
- Purpose: Full implementation of `QHeaderView` section geometry, interaction, painting, sorting indicator, state save/restore, and model-change synchronization.
- Important symbols/configuration: `maxSizeSection` bitfield cap (`1048575`), `HeaderMode` no-memory-per-section optimization (Qt 6.9+ behavior), resize modes, `sortIndicatorClearable`, delayed resize timer, extensive private helpers.
- Dependencies: Heavy coupling to `QAbstractItemView`, style system, model signals, optional tooltip/whatsthis/statustip/datastream features via config macros.
- Integration role: Core header component for `QTableView`/`QTreeView`; manages logical↔visual mappings, hidden/moved/resized sections, and user mouse interactions.
- Risks: High complexity and many state transitions (`NoState/ResizeSection/MoveSection/SelectSections`), integer overflow-sensitive offset math, serialization compatibility, and large-model mode transitions.
- Study notes: Key clusters to study separately are geometry/mapping (`visualIndices/logicalIndices/sectionItems`), user interaction handlers, and model layout change recovery (`sectionsAboutToBeChanged/sectionsChanged`).

### `sources/desktop/qtbase/src/widgets/itemviews/qheaderview.h`
- Purpose: Public API for header sections in item views.
- Important symbols/configuration: Rich property/signal set, `ResizeMode` enum, section manipulation API, sort-indicator API, persistence API (`saveState/restoreState`), protected paint/style extension points.
- Dependencies: Inherits `QAbstractItemView`; `QT_REQUIRE_CONFIG(itemviews)`.
- Integration role: Contract consumed by views and user code for column/row header behavior configuration.
- Risks: API has many interacting properties (`stretchLastSection`, per-section resize mode, hidden sections); misuse can trigger expensive relayouts.
- Study notes: Header clearly documents which virtuals are intended for subclass customization (`paintSection`, `sectionSizeFromContents`, style option init).

### `sources/desktop/qtbase/src/widgets/itemviews/qheaderview_p.h`
- Purpose: Private data model and algorithms for `QHeaderView`.
- Important symbols/configuration: `QHeaderViewPrivate`, `HeaderMode`, `SectionItem` bitfield layout (`size:20`), mapping arrays, hidden/cascading section maps, delayed resize timer, model connection array.
- Dependencies: `qabstractitemview_p.h`, optional `QLabel` drag indicator, Qt containers and timers.
- Integration role: Encapsulates all mutable section state, memory-optimization mode, persistence helpers, and internal resize/reorder machinery.
- Risks: Bitfield size cap couples directly to public `maximumSectionSize` behavior; mode switching between no-memory and flexible memory must preserve correctness under model mutations.
- Study notes: `SectionItem` + `recalcSectionStartPos()` is the central performance-sensitive representation; understand this before touching resize/move/hide logic.

