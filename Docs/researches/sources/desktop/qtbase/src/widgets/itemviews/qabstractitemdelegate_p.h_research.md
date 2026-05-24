# Research: sources/desktop/qtbase/src/widgets/itemviews/qabstractitemdelegate_p.h

Source group: `group-014838-ac896c1b942b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/itemviews/qabstractitemdelegate.cpp`
- **Purpose:** Implements default behavior for `QAbstractItemDelegate` editing/help flows (base class for painting/editing model items).
- **Important symbols/config:** `helpEvent()`, `handleEditorEvent()`, `QAbstractItemDelegatePrivate::tryFixup()`, `textForRole()`, `_q_commitDataAndCloseEditor()`. Feature gates: `QT_CONFIG(tooltip|whatsthis|lineedit|textedit|spinbox|draganddrop|validator)`.
- **Dependencies:** `QAbstractItemModel/View`, editor widgets (`QLineEdit`, `QTextEdit`, `QPlainTextEdit`, `QAbstractSpinBox`), `QValidator`, locale/variant formatting, platform drag via `QGuiApplicationPrivate`.
- **Integration role:** Sits between view and editor widget. Emits `commitData`/`closeEditor` hints that `QAbstractItemView` consumes to move focus, open next editor, or submit/revert model cache.
- **Risks:** Key-event handling is subtle (queued commit on Enter/Return, direct on Tab/Backtab); custom delegates overriding event filters can easily double-handle. `inherits("QItemDelegate")` precision branch is string-based and brittle.
- **Study notes:** `handleEditorEvent()` is the core of standard editor lifecycle; `textForRole()` explains tooltip/whatsthis/display string normalization (notably newline replacement for `DisplayRole`).

## `sources/desktop/qtbase/src/widgets/itemviews/qabstractitemdelegate.h`
- **Purpose:** Public API contract for delegate painting/editing/help.
- **Important symbols/config:** Pure virtual `paint()`/`sizeHint()`, virtual editor hooks (`createEditor`, `setEditorData`, `setModelData`, `updateEditorGeometry`, `editorEvent`), `handleEditorEvent()` for widget editors, signals `commitData`, `closeEditor`, `sizeHintChanged`, enum `EndEditHint`.
- **Dependencies:** `QObject`, `QStyleOptionViewItem`, model/view forward declarations.
- **Integration role:** Extension point consumed by item views; defines signal protocol used by `QAbstractItemView`.
- **Risks:** Mis-implementing focus policy/background in custom editors causes event leakage/visual artifacts.
- **Study notes:** `Q_PRIVATE_SLOT(_q_commitDataAndCloseEditor)` shows private deferred commit path wired in CPP.

## `sources/desktop/qtbase/src/widgets/itemviews/qabstractitemdelegate_p.h`
- **Purpose:** Internal private-state API for delegate implementation details.
- **Important symbols/config:** `QAbstractItemDelegatePrivate::handleEditorEvent`, `tryFixup`, `textForRole`, `_q_commitDataAndCloseEditor`.
- **Dependencies:** Private QObject infrastructure (`qobject_p.h`), QVariant/metatype.
- **Integration role:** Encapsulates logic shared by public delegate methods while preserving binary/source compatibility.
- **Risks:** Private header is unstable by design; external usage is unsafe.
- **Study notes:** Default precision for formatted numbers is centralized here (`textForRole(..., precision=6)`).

## `sources/desktop/qtbase/src/widgets/itemviews/qabstractitemview.cpp`
- **Purpose:** Core implementation of abstract item view behavior: model wiring, selection, editing lifecycle, event handling, scrolling, DnD, accessibility, IME, and geometry/layout scheduling.
- **Important symbols/config:** `setModel()`, `setSelectionModel()`, delegate connect/disconnect, `edit()/closeEditor()/commitData()`, `dataChanged()`, `selectionCommand()` variants, timers (`delayedLayout`, `autoScrollTimer`, `fetchMoreTimer`), IME flow (`waitForIMCommit`). Feature gates: drag/drop, accessibility, gestures/scroller, tooltip/statustip, clipboard, etc.
- **Dependencies:** `QAbstractItemModel`, `QItemSelectionModel`, `QAbstractItemDelegate`, `QAbstractScrollArea`, scrollbars, style hints, QApplication/QGuiApplication internals.
- **Integration role:** Central mediator between model, delegate, editor widgets, and user input; subclasses supply geometry/navigation primitives (`visualRect`, `indexAt`, `moveCursor`, etc.).
- **Risks:** Very stateful event-driven code; regressions likely in focus/IME/drag/edit interactions. Notable potential defect in `columnsAboutToBeRemoved`: condition `index.column() <= start && index.column() >= end` appears reversed for ranges, possibly missing editor cleanup for multi-column removals.
- **Study notes:** Read with `qabstractitemview_p.h` together; many public behaviors are thin wrappers around private state machine and hash maps of `index <-> editor`.

## `sources/desktop/qtbase/src/widgets/itemviews/qabstractitemview.h`
- **Purpose:** Public abstract interface for Qt item views.
- **Important symbols/config:** Properties (selection/edit/scroll/drag/drop/threshold/search flags), enums (`SelectionMode`, `EditTrigger`, `ScrollMode`, etc.), key virtuals for subclassing (geometry, navigation, selection application, event handlers).
- **Dependencies:** `QAbstractScrollArea`, `QAbstractItemModel`, `QItemSelectionModel`, `QAbstractItemDelegate`.
- **Integration role:** Contract that concrete views (`QTreeView`, `QTableView`, `QListView`) implement and applications configure.
- **Risks:** Large API surface with many override points; partial overrides without respecting base semantics can break keyboard/editing consistency.
- **Study notes:** `itemDelegateForIndex()` replaces deprecated `itemDelegate(index)` path; `updateThreshold` and `keyboardSearchFlags` are newer tuning knobs.

## `sources/desktop/qtbase/src/widgets/itemviews/qabstractitemview_p.h`
- **Purpose:** Private implementation structure/state machine for `QAbstractItemView`.
- **Important symbols/config:** Editor tracking (`QEditorIndexHash`, `QIndexEditorHash`), delegate maps (global/row/column), timers, autoscroll, selection command helpers, DnD helpers (`dropOn`, `position`, `canDrop`), delayed layout/reset machinery.
- **Dependencies:** Private Qt widget/core headers, model private API, mime/painter/region/event types.
- **Integration role:** Houses nearly all mutable runtime state and helper algorithms used by CPP.
- **Risks:** Many interdependent flags/timers; ordering bugs are easy (focus, deletion, delayed callbacks). Private API volatility across Qt versions.
- **Study notes:** `delegateRefCount()` explains safe delegate signal connection sharing logic inside one view instance.

## `sources/desktop/qtbase/src/widgets/itemviews/qbsptree.cpp`
- **Purpose:** Implements a lightweight BSP tree for rectangle-based partitioning and leaf index bookkeeping.
- **Important symbols/config:** `create()` depth heuristic (`digits(n) * 2` when depth unspecified), `init()` recursive split by vertical/horizontal planes, `climbTree()` traversal invoking callbacks, static `insert`/`remove` leaf index operations.
- **Dependencies:** `QRect`, `QList`, internal header only.
- **Integration role:** Utility used by item-view internals for spatial indexing/queries (leaf stores item indices, not item objects).
- **Risks:** Depth/node count use `1ll << depth`; extreme depth can overflow/allocate huge memory. `remove()` is linear in leaf size.
- **Study notes:** Plane split includes center in “front” partition (`back` ends at `center-1`), so boundary behavior is intentional and important for hit coverage.

## `sources/desktop/qtbase/src/widgets/itemviews/qbsptree_p.h`
- **Purpose:** Internal declaration of BSP tree data structures and API.
- **Important symbols/config:** `Node::Type` (`VerticalPlane`, `HorizontalPlane`, `Both`), `Data` tagged union (`void*` or `int`), callback signature, leaf/node storage, helper index math (`parentIndex`, `firstChildIndex`).
- **Dependencies:** Qt containers and geometry types.
- **Integration role:** Provides generic traversal callback mechanism reused by callers for insert/remove/query-like operations.
- **Risks:** `Data` union is untagged at runtime; caller must match interpretation (`ptr` vs `i`) correctly.
- **Study notes:** Leaves are mutable even in const traversal contexts (`mutable QList<QList<int>>`), enabling callback-based updates during traversal.

