# Research: sources/desktop/qtbase/src/widgets/itemviews/qtreewidgetitemiterator.cpp

Source group: `group-014843-4503a708b058`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/itemviews/qtreewidget.cpp`

**Purpose**
- Implements the full item-based tree stack: `QTreeModel` (model backend), `QTreeWidgetItem` (node object), `QTreeWidget` (public widget API), and parts of `QTreeWidgetPrivate`.
- Bridges convenience item APIs to Qt Model/View mechanics (indexes, signals, sorting, drag/drop, selection, persistent indexes).

**Important symbols / configuration**
- `QTreeModel::SkipSorting`: RAII guard toggling `skipPendingSort` to prevent unsafe/rescursive sorting during internal operations.
- `sortPendingTimer` + `executePendingSort()`: deferred sort execution when sorting is enabled and items are inserted/changed.
- `rootItem` / `headerItem`: sentinel items used as top-level container and header data store.
- `QTreeWidgetItem::values` + `QTreeWidgetItemPrivate::display`: role/value storage split (Display/Edit handled specially).
- `ensureSorted(...)` and `sortItems(...)`: stable reordering logic with explicit persistent-index remapping.
- `cachedIndexes` hack in MIME path: avoids redundant item<->index conversion for drag serialization.

**Dependencies**
- Qt model/view core (`QAbstractItemModel`, persistent indexes, layout/data change signals).
- `QTreeView`/`QHeaderView` behavior (sort indicator, row hidden state, expansion).
- Private helpers: `qtreewidget_p.h`, `qwidgetitemdata_p.h`, iterator private APIs.

**Integration role**
- Serves as the concrete engine behind `QTreeWidget` convenience API while preserving model/view correctness.
- Connects widget signals (`clicked`, `expanded`, etc.) to item-level signals (`itemClicked`, `itemExpanded`, etc.).
- Coordinates selection state mirroring (`QTreeWidgetItemPrivate::selected`) with `QItemSelectionModel`.

**Risks / sharp edges**
- Ownership/lifetime is manual and intricate (`delete` cascades, detaching from parent/view first); destructor reentrancy is explicitly guarded.
- Sorting + mutation + persistent indexes is fragile; small logic regressions can corrupt index mappings.
- Iterator safety relies on proactive `ensureValidIterator(...)` during removals.
- Signal-time mutations are expected; code has defensive “check again” patterns due to user slots mutating tree mid-operation.
- Hidden/disabled propagation can be O(tree size), expensive for large trees.

**Study notes**
- Trace mutation APIs in this order: `insertChild/takeChild` -> model begin/end row ops -> hidden/disabled propagation -> signals.
- For sort behavior, compare `sort()`, `ensureSorted()`, and `QTreeWidgetItem::sortChildren(...)` (different scopes and signal semantics).
- Drag/drop path is split across model (`mimeData`, `dropMimeData`) and widget (`dropEvent`, `takeTopLevelItem`, reinsertion).

---

## `sources/desktop/qtbase/src/widgets/itemviews/qtreewidget.h`

**Purpose**
- Public API declaration for `QTreeWidgetItem` and `QTreeWidget` convenience classes over `QTreeView`.

**Important symbols / configuration**
- `QTreeWidgetItem::ItemType` (`Type`, `UserType`) for subclass discrimination.
- Inline role-based convenience accessors (`setText`, `setIcon`, `setCheckState`, etc.) all route through virtual `setData/data`.
- `ChildIndicatorPolicy` controls expander visibility independently of actual child count.
- `QTreeWidget` properties: `columnCount`, `topLevelItemCount`, and optional `supportedDragActions`.

**Dependencies**
- Depends on QtWidgets model/view classes (`QTreeView`, `QAbstractItemView`, selection model).
- Uses iterator type `QTreeWidgetItemIterator` and private internals via friendship.

**Integration role**
- Defines user-facing contract and extension points (`virtual data/setData`, `clone`, MIME overrides).
- Encodes API compatibility details (Qt7 text-alignment return type transition, deprecated overloads).

**Risks / sharp edges**
- Many methods are inline wrappers; behavioral nuance actually lives in `.cpp` (easy to misread semantics from header only).
- Friendship is broad; internal coupling is intentionally high.

**Study notes**
- Treat this file as API map; pair each public method with `.cpp` implementation for real semantics.
- Subclassing-critical methods: `clone()`, `operator<`, `data/setData`, stream `read/write`.

---

## `sources/desktop/qtbase/src/widgets/itemviews/qtreewidget_p.h`

**Purpose**
- Private implementation contracts for `QTreeModel`, `QTreeModelPrivate`, `QTreeWidgetItemPrivate`, and `QTreeWidgetPrivate`.

**Important symbols / configuration**
- `QTreeModel` private members: `rootItem`, `headerItem`, `iterators`, `sortPendingTimer`, `cachedIndexes`.
- `QTreeModel::executePendingSort()` inline logic: sort triggered from header indicator unless suppressed by `SkipSorting`.
- `QTreeWidgetItemPrivate` state bits: `disabled`, `selected`, `hidden`, plus `rowGuess` and `display`.
- `QTreeWidgetPrivate::connections` fixed-size array of 12 model/view signal connections.

**Dependencies**
- Private Qt headers (`qabstractitemmodel_p.h`, `qtreeview_p.h`) and internal model internals.
- Strong bidirectional friendship across model, widget, item, iterator internals.

**Integration role**
- Central private ABI tying model/view internals to convenience item object graph.
- Adds pending-operation hook: `QTreeModelPrivate::executePendingOperations()` delegates to pending sort execution.

**Risks / sharp edges**
- Not stable API; changes can ripple widely.
- Inline `executePendingSort()` can run unexpectedly from read paths (`child()`, `indexOfChild()`) unless guarded.

**Study notes**
- Understand `SkipSorting` first; it explains many “why sorting is skipped here” decisions in `.cpp`.
- `rowGuess` is a micro-optimization for index lookup; verify invalidation points when debugging row mismatches.

---

## `sources/desktop/qtbase/src/widgets/itemviews/qtreewidgetitemiterator.cpp`

**Purpose**
- Implements traversal/filtering behavior of `QTreeWidgetItemIterator` and its private state machine.

**Important symbols / configuration**
- Pre-order traversal in `next()`; reverse traversal in `previous()`.
- `matchesFlags(...)` filters by item flags, checked state (column 0 only), hidden/selected/children predicates.
- Copy/assignment manage registration in `QTreeModel::iterators`.
- `ensureValidIterator(...)` adjusts iterators when items are removed (ancestor/sibling deletion cases).

**Dependencies**
- Requires `QTreeModel` internals (`rootItem`, iterator registry) and `QTreeWidgetItem` parent/child APIs.
- Uses private iterator header for state (`m_currentIndex`, `m_parentIndex` stack).

**Integration role**
- Supports safe external iteration across mutable tree state.
- Cooperates with removal paths in model/item code that call iterator validity updates.

**Risks / sharp edges**
- Correctness depends on index bookkeeping (`m_currentIndex`, `m_parentIndex`) staying synchronized with structural edits.
- Flag matching invokes runtime item queries (`isHidden`, `isSelected`) that may have side effects/cost.
- Checked filter semantics intentionally treat `PartiallyChecked` as checked.

**Study notes**
- For bug triage, reproduce with mixed operations: nested removals during active iteration.
- Pay attention to constructor from `QTreeWidgetItem*`; it reconstructs traversal state from ancestry.

---

## `sources/desktop/qtbase/src/widgets/itemviews/qtreewidgetitemiterator.h`

**Purpose**
- Declares public iterator API and filtering flags.

**Important symbols / configuration**
- `IteratorFlag` bitmask includes visibility, selection, enabled/editable, drag/drop, check state, child presence.
- Prefix/postfix increment/decrement and `+=`/`-=` for stepping over matching items.
- `UserFlag` reserved extension bit start (`0x01000000`).

**Dependencies**
- Uses `QScopedPointer` pimpl and forwards to private implementation.
- Relies on `Q_DECLARE_FLAGS`/`Q_DECLARE_OPERATORS_FOR_FLAGS`.

**Integration role**
- User-facing traversal interface over `QTreeWidgetItem` trees with lightweight filtering.

**Risks / sharp edges**
- API appears simple but semantics depend on private model registration and mutation handling.
- `operator*` can return `nullptr` at ends; callers must guard.

**Study notes**
- Combine this with `.cpp` to understand exact filter semantics (especially check-state and hidden behavior).

---

## `sources/desktop/qtbase/src/widgets/itemviews/qtreewidgetitemiterator_p.h`

**Purpose**
- Private state holder and traversal helpers for `QTreeWidgetItemIterator`.

**Important symbols / configuration**
- State: `m_currentIndex`, `m_parentIndex` (`QStack<int>`), raw `m_model` pointer (non-owning), `q_ptr`.
- Core helpers: `nextSibling`, `next`, `previous`, `ensureValidIterator`.

**Dependencies**
- Depends on `QTreeModel`, `QTreeWidgetItem`, and Qt private macros (`Q_DECLARE_PUBLIC`).

**Integration role**
- Encapsulates traversal cursor logic that public iterator delegates to.

**Risks / sharp edges**
- Raw model pointer lifetime must remain valid; safety is external (iterator registry/removal discipline).
- Index stack corruption would break traversal order.

**Study notes**
- Treat as algorithmic core; easiest way to reason is by simulating pre-order transitions on a small tree.

---

## `sources/desktop/qtbase/src/widgets/itemviews/qwidgetitemdata_p.h`

**Purpose**
- Defines compact internal `(role, QVariant value)` storage record used per item column.

**Important symbols / configuration**
- `class QWidgetItemData { int role; QVariant value; }`.
- `Q_DECLARE_TYPEINFO(..., Q_RELOCATABLE_TYPE)` for container efficiency.
- Stream operators under `#ifndef QT_NO_DATASTREAM`.

**Dependencies**
- Core Qt types: `QVariant`, `QDataStream`.

**Integration role**
- Fundamental payload type backing `QTreeWidgetItem::values` role maps.
- Used for serialization of item data and role transfer across APIs.

**Risks / sharp edges**
- Linear scans over role vectors in callers can become hot-path cost at scale.
- Serialization compatibility is managed by callers (e.g., `QTreeWidgetItem::read` legacy handling).

**Study notes**
- Small but central type; performance and correctness questions in item data handling usually flow through this container model.

