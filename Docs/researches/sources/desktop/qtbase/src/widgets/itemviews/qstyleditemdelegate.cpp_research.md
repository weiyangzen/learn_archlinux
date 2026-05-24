# Research: sources/desktop/qtbase/src/widgets/itemviews/qstyleditemdelegate.cpp

Source group: `group-014841-b64fa3521494`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/itemviews/qlistwidget.cpp`

- **Purpose**
  - Implements item-based list API (`QListWidget`, `QListWidgetItem`) on top of an internal `QAbstractListModel` (`QListModel`), including selection, sorting, drag/drop, and signal bridging.
- **Important symbols/config**
  - `QListModel`: owns `QList<QListWidgetItem*>`, implements model CRUD, sorting, moveRows, mime handling.
  - `QListWidgetItemPrivate::theid`: cached row index optimization for fast `index(item)` lookups.
  - `QListWidgetPrivate::setup()/clearConnections()`: wires model/view and item-level signals.
  - `#if QT_CONFIG(draganddrop)`: enables DnD path (`dropMimeData`, supported actions, `QListWidget::items` via custom mime type).
- **Dependencies**
  - Public: `QListView`, `QAbstractItemModel`, `QItemSelectionModel`, `QMimeData`.
  - Private: `qlistview_p.h`, `qwidgetitemdata_p.h`, `qlistwidget_p.h`.
  - STL: `std::stable_sort`, `std::lower_bound`, `std::is_sorted`, `std::all_of`.
- **Integration role**
  - Convenience layer over model/view: user-facing item API maps to model roles/dataChanged, while preserving Qt view behaviors (selection model, persistent indices, delegate pipeline).
- **Risks**
  - Ownership-sensitive: item removal/destruction must keep `view` and `theid` consistent.
  - Sorted insertion caveat: constructor docs note undefined behavior if item inserted into sorted model before fully constructed.
  - DnD uses cached index list; misuse/reentrancy could be fragile if extended incorrectly.
- **Study notes**
  - Good reference for “item API wrapping model API” patterns.
  - `ensureSorted()` is a targeted optimization: avoids full sort when changed range is already in-order.
  - Signal ordering in `emitCurrentItemChanged` handles model mutation during signal emission using `QPersistentModelIndex`.

---

## `sources/desktop/qtbase/src/widgets/itemviews/qlistwidget.h`

- **Purpose**
  - Declares public `QListWidgetItem` and `QListWidget` APIs (properties, item manipulation, selection/current item, editors, MIME hooks).
- **Important symbols/config**
  - `QListWidgetItem::ItemType` (`Type`, `UserType`) for subclass discrimination.
  - Inline role-based convenience setters/getters (`setText`, `setIcon`, `setCheckState`, etc.).
  - `Q_PROPERTY`: `count`, `currentRow`, `sortingEnabled`, optional `supportedDragActions`.
  - `QT_CONFIG` guards: `tooltip`, `whatsthis`, `draganddrop`.
- **Dependencies**
  - `QListView` base class, core role/value types (`QVariant`, `QItemSelectionModel`).
- **Integration role**
  - Public stable API contract; implementation is in `qlistwidget.cpp` + private classes.
- **Risks**
  - Dual semantics (item-based facade + model internals) can mislead users about ownership/lifetime.
  - Version-compat branches for text alignment (`int` vs `Qt::Alignment`) require migration care.
- **Study notes**
  - Useful map of supported roles via convenience methods.
  - `setModel` is intentionally private override in class design (enforced in cpp).

---

## `sources/desktop/qtbase/src/widgets/itemviews/qlistwidget_p.h`

- **Purpose**
  - Private implementation declarations for list widget internals (`QListModel`, `QListWidgetPrivate`, `QListWidgetItemPrivate`).
- **Important symbols/config**
  - `QListModelLessThan/GreaterThan`: comparators for sort/insertion.
  - `QListModel::cachedIndexes` mutable cache used during mime serialization.
  - `QListWidgetPrivate` connection arrays (`std::array<QMetaObject::Connection,...>`), `sortingEnabled`, `sortOrder`, optional `supportedDragActions`.
- **Dependencies**
  - Private Qt headers (`qwidgetsglobal_p.h`, `qlistview_p.h`, `qwidgetitemdata_p.h`) and model/view core.
- **Integration role**
  - Encapsulates ABI-unstable mechanics behind public `QListWidget` facade.
- **Risks**
  - Private header explicitly unstable; external consumers should not depend on it.
  - Mutable caches + const methods require careful thread/usage assumptions (GUI-thread only expected).
- **Study notes**
  - Shows how Qt’s d-pointer/private classes separate API stability from implementation freedom.

---

## `sources/desktop/qtbase/src/widgets/itemviews/qstyleditemdelegate.cpp`

- **Purpose**
  - Implements default delegate painting/editing for item views, translating model roles into style options and editor widgets.
- **Important symbols/config**
  - `QStyledItemDelegatePrivate::modelRoleData` predeclares 7 common roles for batched `index.multiData(...)`.
  - `initStyleOption(...)`: central role-to-visual mapping (font, alignment, foreground, check state, decoration, display, background).
  - `paint` and `sizeHint` defer to current `QStyle`.
  - Editing path: `createEditor`, `setEditorData`, `setModelData`, `updateEditorGeometry`, `editorEvent` for checkbox toggling.
- **Dependencies**
  - Model/view core, style system (`QStyle`, `QStyleOptionViewItem`), editor factory (`QItemEditorFactory`), private delegate/model internals.
- **Integration role**
  - Default rendering/editing backend used by `QTableView`, `QListView`, etc.; integrates model roles with style engine.
- **Risks**
  - Type conversion assumptions from `QVariant` (legacy enum/alignment conversion) can break with malformed model data.
  - `editorEvent` relies on precise hit testing of check indicator rect; style changes can affect behavior.
- **Study notes**
  - `multiData` usage is a notable performance pattern vs repeated `data(role)` calls.
  - Good place to understand Qt checkable-item interaction logic.

---

## `sources/desktop/qtbase/src/widgets/itemviews/qstyleditemdelegate.h`

- **Purpose**
  - Declares delegate API for painting, sizing, editor lifecycle, and role display conversion.
- **Important symbols/config**
  - Overrides: `paint`, `sizeHint`, `createEditor`, `setEditorData`, `setModelData`, `updateEditorGeometry`, `editorEvent`.
  - Extension points: `displayText`, `initStyleOption`.
- **Dependencies**
  - `QAbstractItemDelegate` base, model/index/style option types.
- **Integration role**
  - Public customization surface for item rendering/editing across views.
- **Risks**
  - Subclassers who skip base `initStyleOption` often regress selection/decoration/style consistency.
- **Study notes**
  - Header clearly delineates subclass hooks vs fixed behavior.

---

## `sources/desktop/qtbase/src/widgets/itemviews/qtableview.cpp`

- **Purpose**
  - Implements full table-view behavior: headers, painting, scrolling, selection, cursor navigation, sorting, sizing, drag/drop, and cell spanning.
- **Important symbols/config**
  - `QSpanCollection`: internal span index for merged cells; supports add/update/query and row/column insert/remove maintenance.
  - `QTableViewPrivate::drawAndClipSpans`, `drawCell`, `visualSpanRect`: span-aware painting pipeline.
  - `moveCursor`, `setSelection`, `visualRegionForSelection`: complex logic for hidden/moved sections and spans.
  - `setSortingEnabled` + header connections drive model sort updates.
  - Timers (`rowResizeTimer`, `columnResizeTimer`) coalesce resize-induced repaints.
  - `#if QT_CONFIG(abstractbutton)` corner select-all button; `#if QT_CONFIG(draganddrop)` internal move/reorder path.
- **Dependencies**
  - Strong coupling to `QHeaderView`, `QAbstractItemView`, delegates, scroll bars, style, and private header internals.
- **Integration role**
  - Core advanced view implementation for tabular model data; provides default behavior leveraged by `QTableWidget`/custom model users.
- **Risks**
  - High algorithmic complexity around spans + moved headers; edge-case bugs likely in navigation/selection/repaint math.
  - Many coordinate systems (logical/visual/viewport/model); off-by-one and RTL conditions are sensitive.
  - Reordering via drag/drop depends on model `moveRow` support; fallback behavior differs.
- **Study notes**
  - `QSpanCollection` is key to understanding merged-cell correctness/performance.
  - Painting pipeline first clips/draws spans, then normal cells, then grid lines; this ordering explains many visual edge behaviors.
  - Selection handling has separate fast/slow paths based on header movement/spans for performance.

---

## `sources/desktop/qtbase/src/widgets/itemviews/qtableview.h`

- **Purpose**
  - Declares public `QTableView` API: headers, geometry conversions, row/column visibility and sizing, sorting, spans, selection/navigation overrides.
- **Important symbols/config**
  - Properties: `showGrid`, `gridStyle`, `sortingEnabled`, `wordWrap`, optional `cornerButtonEnabled`.
  - Slots for common table operations (`selectRow`, `hideColumn`, `resizeColumnsToContents`, `sortByColumn`, etc.).
  - Core overrides from `QAbstractItemView` for painting, movement, selection, geometry, and hidden-index logic.
- **Dependencies**
  - Public model/view abstractions (`QAbstractItemView`, `QItemSelectionModel`, `QModelIndex`).
- **Integration role**
  - Stable API contract for table view behavior; implementation detail hidden in private class.
- **Risks**
  - Large override surface means subclasses can accidentally break invariants if partially overriding behavior.
- **Study notes**
  - Good checklist of extensibility points when creating custom table views.

---

## `sources/desktop/qtbase/src/widgets/itemviews/qtableview_p.h`

- **Purpose**
  - Private declarations for `QTableView` internals and span infrastructure.
- **Important symbols/config**
  - `QSpanCollection` with dual index (`Index`/`SubIndex`) using negative keys for `lowerBound` traversal.
  - `QTableViewPrivate` state: headers, timers, update queues, connection arrays, sorting flags, visual cursor, span helpers.
  - Helper methods for logical/visual mapping, active-cell search, span size/end calculations, selection helpers.
- **Dependencies**
  - Private widget globals, `qabstractitemview_p.h`, `qheaderview.h`, core containers/timers.
- **Integration role**
  - Houses non-API machinery enabling performant rendering and interaction semantics in `QTableView`.
- **Risks**
  - Data-structure invariants (span list vs index) are subtle; mutation paths must stay synchronized.
  - Private ABI and behavior may change across Qt versions.
- **Study notes**
  - `checkConsistency()` (internal builds) is a useful indicator of expected span invariants.
  - Connection arrays show event topology (model/header/view synchronization).

