# Research: sources/desktop/qtbase/src/widgets/itemviews/qtablewidget_p.h

Source group: `group-014842-e024ae0b4045`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/itemviews/qtablewidget.cpp`
- **Purpose:** Implements the item-based table stack: `QTableModel` (internal model), `QTableWidgetItem` behavior, and `QTableWidget` API plumbing/signals on top of `QTableView`.
- **Important symbols/config:** `QTableModel::{setItem,takeItem,sort,ensureSorted,moveRows,clearContents}`; `QTableWidgetItem::{setData,data,operator<,tableModel}`; `QTableWidgetPrivate::{setup,dataChanged,sort}`; `QT_CONFIG(draganddrop)` and `QT_NO_DATASTREAM` gates.
- **Dependencies:** `QAbstractTableModel`, `QTableView`, `QHeaderView`, `QItemSelectionModel`, `QMimeData`, `QAbstractItemModelPrivate::variantLessThan`, `QObjectPrivate::connect`.
- **Integration role:** Bridges convenience item API (`QTableWidgetItem*`) to model/view signals and index semantics; maps cell-level and item-level signals; enforces ownership and serialization/drag-drop hooks.
- **Risks:** Raw-pointer ownership is manual and pervasive (`delete` on replace/remove/clear); sorting can reorder rows during `setItem` (surprising caller semantics); persistent-index remapping in sort paths is explicitly noted as slow; mime-data path uses mutable `cachedIndexes` hack (stateful, brittle if reentered).
- **Study notes:** Track invariants around `item->view`, `item->d->id`, and `headerItem`; verify signal emission paths (`itemChanged` vs `dataChanged`) when subclassing `QTableWidgetItem`; review sorting-enabled insertion behavior before bulk updates.

## `sources/desktop/qtbase/src/widgets/itemviews/qtablewidget.h`
- **Purpose:** Public API for `QTableWidget`, `QTableWidgetItem`, and `QTableWidgetSelectionRange`.
- **Important symbols/config:** `QTableWidgetSelectionRange` value object; `QTableWidgetItem::ItemType`; `Q_PROPERTY` for row/column counts and drag actions; convenience inline role accessors; Qt 7 text-alignment type transition and 6.4 deprecation overloads.
- **Dependencies:** `QTableView` base class, `QVariant` role-based storage model, `QItemSelectionModel`, optional tooltip/whatsthis/data-stream features via config macros.
- **Integration role:** Defines stable consumer-facing contract while hiding internal model details (`setModel` overridden privately to prevent replacement).
- **Risks:** API looks simple but encodes ownership transfer semantics and role aliasing (`EditRole`/`DisplayRole`) that can surprise users; compile-time feature macros can change available methods/signatures.
- **Study notes:** For custom items, focus on `clone()`, `type()`, and `setData/data`; for advanced DnD/editing behavior, match this header to corresponding virtual overrides in `.cpp`.

## `sources/desktop/qtbase/src/widgets/itemviews/qtablewidget_p.h`
- **Purpose:** Private implementation contracts for table widget internals (`QTableModel`, `QTableWidgetPrivate`, item private data).
- **Important symbols/config:** `QTableModel` storage (`tableItems`, header item arrays, `prototype`, `cachedIndexes`); sort helpers `QTableModelLessThan/GreaterThan`; `QTableWidgetItemPrivate { id, headerItem }`; fixed-size connection array.
- **Dependencies:** Private Qt headers (`qabstractitemmodel_p.h`, `qtableview_p.h`, `qwidgetitemdata_p.h`) and internal QObject casting patterns.
- **Integration role:** Encapsulates model mechanics and signal routing used by public `QTableWidget` without exposing ABI/API guarantees.
- **Risks:** Marked non-API and version-volatile; mutable cached state in const methods; id-based fast path can desync if invariants break.
- **Study notes:** Use this file to understand memory layout and fast-path lookups before changing behavior in `qtablewidget.cpp`.

## `sources/desktop/qtbase/src/widgets/itemviews/qtreeview.cpp`
- **Purpose:** Full behavior implementation for hierarchical view rendering, interaction, layout, scrolling, expansion/collapse, selection, sorting, and optional animation/accessibility.
- **Important symbols/config:** `QTreeView::{setModel,expand/collapse,scrollTo,drawTree,drawRow,doItemsLayout,moveCursor,sizeHintForColumn}`; `QTreeViewPrivate::{layout,viewIndex,itemAtCoordinate,updateScrollBars,select}`; feature gates `QT_CONFIG(animation/accessibility/draganddrop)`.
- **Dependencies:** `QAbstractItemView`, `QHeaderView`, style engine (`QStyleOption*`, primitives), scrollbars, delegate sizing/painting, persistent model indexes, accessibility events, variant animation.
- **Integration role:** Core tree-view engine used across Qt Widgets; converts model hierarchy into flattened `viewItems` with cached geometry and state, while syncing with header and selection models.
- **Risks:** Many O(n) scans on large models (`viewIndex`, coordinate mapping, non-uniform height math); heavy state coupling between layout cache, hidden/expanded sets, and model signals; animation and drag/drop paths add reentrancy/ordering edge cases; comments note potential slow paths.
- **Study notes:** Understand `viewItems` lifecycle first (`layout`, `doItemsLayout`, invalidation on model changes); then study painting (`drawTree/drawRow/drawBranches`) and scroll modes (`PerItem` vs `PerPixel`) for performance-sensitive changes.

## `sources/desktop/qtbase/src/widgets/itemviews/qtreeview.h`
- **Purpose:** Public API surface for `QTreeView` properties, navigation, expansion, rendering extension points, and event overrides.
- **Important symbols/config:** Extensive `Q_PROPERTY` set (expansion, indentation, sorting, animation, wrapping, header visibility); slots (`expandAll`, `expandRecursively`, `expandToDepth`); signals (`expanded`, `collapsed`); protected virtual paint/input/layout hooks.
- **Dependencies:** `QAbstractItemView` contract and `QHeaderView` integration.
- **Integration role:** Defines subclass/customization interface while exposing high-level tree operations for app code.
- **Risks:** Behavior depends strongly on model capabilities (`sort`, `fetchMore`, hierarchy correctness); some methods can be expensive (`expandAll`, deep recursive expand).
- **Study notes:** When extending, prefer overriding documented hooks (`drawRow`, `drawBranches`, `isIndexHidden`) and preserve base invariants around selection/current/index mapping.

## `sources/desktop/qtbase/src/widgets/itemviews/qtreeview_p.h`
- **Purpose:** Private data structures and algorithms backing `QTreeView`.
- **Important symbols/config:** `QTreeViewItem` bitfield state (`expanded`, `spanning`, `hasChildren`, `total`, `level`, `height`); `QTreeViewPrivate` caches/sets/timers (`viewItems`, `expandedIndexes`, `hiddenIndexes`, `spanningIndexes`, resize/open timers); rect rules and animation helper struct.
- **Dependencies:** Private `QAbstractItemViewPrivate`, `QVariantAnimation`, persistent indexes, header geometry internals.
- **Integration role:** Centralizes non-public mechanics for layout flattening, hit testing, scroll range computation, and painting context prep.
- **Risks:** Non-stable internal API; bitfield/compact state can be fragile under logic mistakes; persistent-index sets may grow large; cached heights/indices require strict invalidation discipline.
- **Study notes:** For bug hunting, trace from public call to `QTreeViewPrivate` state mutation (especially `layout`, `expand/collapse`, `updateScrollBars`), then verify cache invalidation paths.

