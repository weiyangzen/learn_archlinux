# Research: sources/desktop/qtbase/src/widgets/itemviews/qitemeditorfactory_p.h

Source group: `group-014840-360e2ff55ffc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/itemviews/qitemdelegate.cpp`
**Purpose**  
Legacy `QAbstractItemDelegate` implementation for widget item views: paints cells from model roles, computes size hints, handles inline editors, and toggles check-state interactions.

**Important symbols/configuration**  
- `QItemDelegatePrivate`: owns editor factory pointer, clipping flag, text layout state, and temporary icon state.
- Paint pipeline: `paint()` -> `setOptions()` -> role extraction -> `doLayout()` -> `drawBackground/drawCheck/drawDecoration/drawDisplay/drawFocus`.
- Editing pipeline: `createEditor()`, `setEditorData()`, `setModelData()`, `updateEditorGeometry()`.
- Layout helpers: `displayRect()`, `textLayoutBounds()`, `doTextLayout()`, `textRectangle()`, `doCheck()`.
- Caching/highlight: `selectedPixmap()` uses `QPixmapCache` with `qPixmapSerial()` key.
- Property: `clipping` (`hasClipping`/`setClipping`), default enabled.

**Dependencies**  
Heavy use of `QStyle`, `QStyleOptionViewItem`, `QPainter`, `QTextLayout`, `QItemEditorFactory`, model roles (`DisplayRole`, `DecorationRole`, `CheckStateRole`, etc.), and private helpers (`QStyleHelper`, delegate/model private APIs).

**Integration role**  
Core delegate behavior for non-styled item views and compatibility paths; also demonstrates role-to-UI mapping that `QStyledItemDelegate` supersedes in many apps.

**Risks**  
- Mutable text layout state in `const` methods is not reentrant/thread-safe.
- `decoration()` uses a function-static `QPixmap` for `QColor` path; shared mutable object can be fragile under concurrency/reentrancy.
- Layout logic is duplicated from style internals and easy to drift from style behavior.

**Study notes**  
Track how model roles affect each visual sub-rect; `doLayout()` is the central geometry contract between painting and editing.

---

### `sources/desktop/qtbase/src/widgets/itemviews/qitemdelegate.h`
**Purpose**  
Public API for `QItemDelegate`, exposing painting/editing overrides, editor-factory control, and protected drawing/layout hooks.

**Important symbols/configuration**  
- `Q_PROPERTY(bool clipping ...)`.
- Overridden virtuals: `paint`, `sizeHint`, editor lifecycle and event handling.
- Protected extensibility points: `drawDisplay`, `drawDecoration`, `drawFocus`, `drawCheck`, `drawBackground`, `doLayout`, `rect`, `decoration`, `selectedPixmap`.

**Dependencies**  
`QAbstractItemDelegate`, `QStyleOptionViewItem`, `QAbstractItemModel`, `QPixmap/QPalette/QVariant`.

**Integration role**  
Subclassing surface for custom delegates in widgets module.

**Risks**  
Subclassers overriding partial draw functions must preserve geometry/state assumptions from base `paint()` flow.

**Study notes**  
Read with `.cpp` to understand which protected methods are intended for overriding vs internal coordination helpers.

---

### `sources/desktop/qtbase/src/widgets/itemviews/qitemeditorfactory.cpp`
**Purpose**  
Implements `QItemEditorFactory`: maps QVariant metatypes to editor widgets and exposes a process-wide default factory.

**Important symbols/configuration**  
- Default mappings in `QDefaultItemEditorFactory::createEditor()` and `valuePropertyName()`.
- Helper editors: `QBooleanComboBox`, `QUIntSpinBox`, `QExpandingLineEdit`, `QItemEditorDateTimeEdit`.
- Global default switch: `q_default_factory`, `defaultFactory()`, `setDefaultFactory()`.
- Ownership handling: `registerEditor()` replaces/deletes old creators safely; destructor deduplicates creator pointers before delete.

**Dependencies**  
Compile-time feature gates (`QT_CONFIG(combobox|lineedit|spinbox|datetimeedit|label)`), `QMetaType`, widget classes, and private header helpers.

**Integration role**  
Used by delegates (`QItemDelegate`, `QStyledItemDelegate`) to instantiate editors for `EditRole` type.

**Risks**  
- Global mutable default factory is process-wide and lifecycle-sensitive.
- Caller must treat `setDefaultFactory()` as ownership transfer.
- Property-name fallback behavior depends on user property presence.

**Study notes**  
Key mental model: editor creation is type-driven first; data transport is property-driven second.

---

### `sources/desktop/qtbase/src/widgets/itemviews/qitemeditorfactory.h`
**Purpose**  
Declares factory/creator abstractions and templates for registering custom editors by QVariant type.

**Important symbols/configuration**  
- `QItemEditorCreatorBase` interface (`createWidget`, `valuePropertyName`).
- `QItemEditorCreator<T>` for explicit property name.
- `QStandardItemEditorCreator<T>` for widgets with `USER` property.
- `QItemEditorFactory` with `registerEditor`, `createEditor`, and default-factory static API.

**Dependencies**  
`QHash<int, QItemEditorCreatorBase*>`, `QMetaObject`, `QVariant` type IDs.

**Integration role**  
Primary extension API for delegate editing behavior without subclassing delegates.

**Risks**  
Incorrect property names or wrong registered metatype silently break edit round-trips.

**Study notes**  
Prefer `QStandardItemEditorCreator` when widget has a proper `USER` property.

---

### `sources/desktop/qtbase/src/widgets/itemviews/qitemeditorfactory_p.h`
**Purpose**  
Private helper declarations for built-in editors used by the default item editor factory.

**Important symbols/configuration**  
- `QExpandingLineEdit`: auto-resizes with text and style/font changes.
- `QItemEditorDateTimeEdit`: custom `Q_PROPERTY` writer (`setDateTimeItemEditor`) preserving time representation.

**Dependencies**  
Private widgets-global header, `QLineEdit`, `QDateTimeEdit`, feature gates.

**Integration role**  
Internal-only infrastructure; not stable API.

**Risks**  
Private header can change across Qt versions; external code should not depend on it.

**Study notes**  
Useful to inspect for behavior details of default editors (especially geometry ownership and datetime handling).

---

### `sources/desktop/qtbase/src/widgets/itemviews/qlistview.cpp`
**Purpose**  
Main `QListView` implementation: view configuration, painting, selection, keyboard navigation, scrolling, layout scheduling, and drag/drop behavior.

**Important symbols/configuration**  
- Dual layout engines via `QCommonListViewBase` subclasses:
  - `QListModeViewBase` (linear/segment arrays).
  - `QIconModeViewBase` (free-position items + `QBspTree` spatial index).
- Property-driven behavior: `viewMode`, `flow`, `movement`, `wrapping`, `gridSize`, `spacing`, `layoutMode`, `batchSize`, `uniformItemSizes`, `wordWrap`, `selectionRectVisible`, `itemAlignment`.
- Batched layout: `doItemsLayout()` + `batchLayoutTimer`.
- Rendering path: `paintEvent()` computes visible indexes, state flags, alternating rows, delegate paint call.
- Input paths: mouse/keyboard navigation (`moveCursor`), wheel axis remapping, drag/drop move semantics with `moveRow` fallback.

**Dependencies**  
`QAbstractItemView` internals, model/selection model, delegates, style/painter, scrollbars, optional accessibility and drag/drop subsystems.

**Integration role**  
Core widget-view for non-hierarchical model presentation; foundational in Qt Widgets UX.

**Risks**  
- Very branchy behavior matrix (flow/wrap/mode/RTL/per-item scrolling) increases regression risk.
- Performance hotspots: selection/region computation and repeated intersection scans on large models.
- Hidden-row bookkeeping uses persistent indexes; correctness depends on careful maintenance during row changes.

**Study notes**  
Start from mode split (ListMode vs IconMode), then trace: layout data structures -> intersecting set queries -> paint/selection/navigation consumers.

---

### `sources/desktop/qtbase/src/widgets/itemviews/qlistview.h`
**Purpose**  
Public API for `QListView` configuration and core overridden view methods.

**Important symbols/configuration**  
- Enums: `Movement`, `Flow`, `ResizeMode`, `LayoutMode`, `ViewMode`.
- Exposed properties and setters/getters for layout/interaction tuning.
- Overrides for geometry, selection, painting, drag/drop, cursor movement, and viewport size hint.
- Signal: `indexesMoved`.

**Dependencies**  
`QAbstractItemView` contract and event system.

**Integration role**  
Application-facing interface for list/icon model presentation.

**Risks**  
Mixing certain properties (e.g., wrapping + per-item scroll + custom alignment) can produce non-obvious behavior if consumers assume table-like semantics.

**Study notes**  
Public API mostly maps directly to private state in `QListViewPrivate`; read both headers together.

---

### `sources/desktop/qtbase/src/widgets/itemviews/qlistview_p.h`
**Purpose**  
Private architecture for `QListView` layout/geometry/selection/scroll implementation.

**Important symbols/configuration**  
- `QListViewItem`: compact item geometry record (`short` width/height, index hint, visited marker).
- `QListViewLayoutInfo`: batch layout input.
- `QCommonListViewBase`: polymorphic backend interface used by `QListViewPrivate`.
- `QListModeViewBase`: static/segment-based layout vectors and per-item scroll mapping.
- `QIconModeViewBase`: dynamic item positions + BSP tree for spatial queries.
- `QListViewPrivate`: state hub (mode flags, hidden rows, timers, cached sizes, content metrics, helpers).

**Dependencies**  
`QAbstractItemViewPrivate`, `QBspTree`, `QPersistentModelIndex`, scrollbars, delegates.

**Integration role**  
Implements the performance and behavior mechanics behind public `QListView` API.

**Risks**  
- Internal invariants across multiple vectors (`flowPositions`, `segmentPositions`, `segmentStartRows`, `scrollValueMap`) are brittle.
- `QListViewItem` size truncation to `SHRT_MAX` can clamp very large delegates.
- Private API instability across Qt versions.

**Study notes**  
For debugging layout bugs, inspect invariants after each batch: row counts, segment boundaries, and hidden-row interactions.

