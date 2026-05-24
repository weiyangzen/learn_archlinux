# Research: sources/desktop/qtbase/src/corelib/itemmodels/qsortfilterproxymodel.cpp

Source group: `group-014215-172fbb221636`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/itemmodels/qrangemodeladapter.qdoc`
- **Purpose**: API documentation for `QRangeModelAdapter` (since Qt 6.11, preliminary), describing a C++ range-to-`QAbstractItemModel` bridge with type-safe access and model-notification correctness.
- **Important symbols/configuration**:
  - Core type: `QRangeModelAdapter<Range, Protocol, Model>`, owns/shared `QRangeModel`.
  - Access APIs: `data()/setData()`, `at()/operator[]`, `index()`, `rowCount()/columnCount()`, iterators.
  - Mutation APIs: `assign`, `insert/remove/move` rows/columns, tree-path overloads via `QSpan<const int>`.
  - Wrapper types: `DataReference`, `RowReference`, `ConstRowReference`, row/column iterators.
  - Constraints are SFINAE-heavy (`if_list`, `if_tree`, `if_writable`, etc.) and documented per overload.
- **Dependencies**: `QtCore/qrangemodeladapter.h`; conceptually depends on `QRangeModel`, `QModelIndex`, `QVariant`, `QAbstractItemModel` signaling semantics.
- **Integration role**: Canonical behavioral contract for adapter usage across list/table/tree models and for how view updates/persistent indexes are maintained.
- **Risks**:
  - Easy misuse around value category ownership (lvalue/rvalue/ref-wrapper/pointer differences).
  - Wrapper invalidation after mutations; intentional non-direct mutable access can surprise users.
  - Runtime cost from repeated value copies (`DataReference::get`/`data()` paths).
- **Study notes**:
  - Treat this as the semantic spec; pair with adapter impl/header to verify exact constraints and signal emission behavior.
  - Pay attention to tree-specific row replacement rules (parent/children constraints).

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qrangemodeladapter_impl.h`
- **Purpose**: Internal template machinery backing `QRangeModelAdapter`; excluded from qdoc (`#ifndef Q_QDOC`), enforces inclusion through public header.
- **Important symbols/configuration**:
  - `QRangeModelDetails::RangeImplementation`: selects table vs tree impl, default tree protocol when needed.
  - Detection/enable helpers: `can_construct_rangeModel`, `if_can_construct`.
  - Type adaptation utilities: `forwardOrConvert`, `data_type`, `data_pointer_t`, deep-const transforms (`AsConstData`, `AsConstRow`, `asConstRow_t`).
  - `RowView`: const-view wrapper for rows (including pointer/smart-pointer rows) with iterator-category-sensitive operators.
  - `dataAtIndex()` helpers and `qVariantAtIndex()` bridge.
  - `AdapterStorage<Model, Impl>`: shared `QRangeModel` ownership + optional tree root index + direct impl access (`QRangeModelImplBase::getImplementation`).
- **Dependencies**: `qrangemodel.h`, `qspan.h`, STL (`memory`, `set`), Qt private traits/types (`QtPrivate::ArrowProxy`, range/pointer traits).
- **Integration role**: Central compatibility/adaptation layer ensuring adapter APIs expose safe const semantics while routing all mutable changes through model infrastructure.
- **Risks**:
  - Heavy template complexity; small trait mistakes can produce hard-to-debug substitution errors.
  - Pointer/smart-pointer const-depth behavior is subtle and critical for mutation safety.
  - `dataAtIndex` uses `QVariant::value<T>()`; type registration/conversion failures can appear at runtime.
- **Study notes**:
  - Trace `AsConst*` and `RowView` first; they explain most public wrapper behavior.
  - `AdapterStorage` clarifies model sharing and tree-root scoping behavior.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qsortfilterproxymodel.cpp`
- **Purpose**: Full implementation of `QSortFilterProxyModel`: mapping, dynamic filtering/sorting, source signal handling, persistent index maintenance, and bindable property behavior.
- **Important symbols/configuration**:
  - `QSortFilterProxyModelPrivate::Mapping` with bidirectional maps:
    - `source_rows/source_columns` (proxy→source),
    - `proxy_rows/proxy_columns` (source→proxy),
    - `mapped_children` for recursive invalidation.
  - Core mapping ops: `create_mapping`, `create_mapping_recursive`, `proxy_to_source`, `source_to_proxy`.
  - Update pipelines: `source_items_inserted/removed`, `remove_source_items`, `insert_source_items`, `updateChildrenMapping`.
  - Sort/filter controls: `source_sort_column`, `proxy_sort_column`, `sort_order`, `filter_regularexpression`, `filter_recursive`, `accept_children`, `dynamic_sortfilter`.
  - Qt6 BC bridge for `dataChangeRelevances` metaobject invocation (`QT_VERSION < 7` path).
- **Dependencies**: `qsortfilterproxymodel.h`, `QAbstractItemModel/QAbstractProxyModel` internals, `QCollator`, `QRegularExpression`, `QPersistentModelIndex`, `Q_OBJECT_COMPAT_PROPERTY_*`.
- **Integration role**: Primary general-purpose proxy in Qt model/view; interposes almost all source model structural/data events and re-emits consistent proxy-level signals.
- **Risks**:
  - High state complexity; mapping desync can force reset path (`inconsistent changes reported by source model`).
  - Recursive filtering paths can be expensive on deep/wide trees.
  - Dynamic sort/filter with frequent `dataChanged` can trigger reorder/layout churn.
  - Potential logic issue to verify: default `dataChangeRelevances` sort-column range check uses `>= || <=` (looks always true for most ranges).
- **Study notes**:
  - Read lifecycle in order: `setSourceModel()` → mapping creation → source signal handlers.
  - Focus on interval-based insert/remove logic; that is key to correct begin/end signal pairing.
  - Compare behavior with docs for deprecated `invalidate*Filter()` vs `begin/endFilterChange()`.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qsortfilterproxymodel.h`
- **Purpose**: Public API for `QSortFilterProxyModel`.
- **Important symbols/configuration**:
  - Properties: `filterRegularExpression`, `filterKeyColumn`, `dynamicSortFilter`, case sensitivity, locale-aware sort, sort/filter roles, recursive filtering, `autoAcceptChildRows`.
  - Extensibility hooks: `filterAcceptsRow`, `filterAcceptsColumn`, `lessThan`, `dataChangeRelevances`.
  - Filter invalidation API: `beginFilterChange` / `endFilterChange(Directions)` and deprecated `invalidate*Filter`.
  - Flags enums: `Direction`, `DataChangeRelevance` with `Q_DECLARE_FLAGS`.
- **Dependencies**: `QAbstractProxyModel`, `QRegularExpression`, Qt config gate `QT_REQUIRE_CONFIG(sortfilterproxymodel)`.
- **Integration role**: Contract surface used by widgets/views and subclasses for custom sorting/filtering behavior.
- **Risks**:
  - Qt 6/7 behavioral difference: `dataChangeRelevances` is `Q_INVOKABLE` (not virtual) before Qt 7.
  - Property binding side effects (changing regex/case sensitivity can break each other’s bindings by design).
- **Study notes**:
  - Cross-check each property setter behavior in `.cpp` for notify/binding semantics.
  - For subclassing guidance, pair with `.cpp` doc comments and implementation paths.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qstringlistmodel.cpp`
- **Purpose**: Concrete editable list model backed by `QStringList`; minimal one-column model.
- **Important symbols/configuration**:
  - Storage: `QStringList lst`.
  - Core overrides: `rowCount`, `data/setData`, `flags`, `insertRows/removeRows/moveRows`, `sort`.
  - Role APIs: `itemData` + `setItemData` only support `DisplayRole`/`EditRole`.
  - `sort` preserves persistent indexes via forwarding table and `changePersistentIndexList`.
- **Dependencies**: `qstringlistmodel.h`, `QAbstractListModel`, STL algorithms (`sort`, `rotate`), `QMap`.
- **Integration role**: Lightweight ready-made model for simple lists; often used in examples, quick UI wiring, and tests.
- **Risks**:
  - `setData` converts any value to string (`toString()`), so type loss is expected.
  - No hierarchical support; parent must be invalid.
  - Sorting is lexical (`QString` compare), not locale-aware.
- **Study notes**:
  - Good reference for correct begin/end insert/remove/move and persistent index handling in a simple model.
  - `clearItemData` delegates to `setData(..., QVariant(), EditRole)`.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qstringlistmodel.h`
- **Purpose**: Public declaration of `QStringListModel`.
- **Important symbols/configuration**:
  - Exposes editable single-column list interface + convenience `stringList()/setStringList()`.
  - Declares row/role mutation and drag-drop/move support.
  - Internal storage member `QStringList lst`; copy disabled.
- **Dependencies**: `QAbstractItemModel` family, `QStringList`, config gate `QT_REQUIRE_CONFIG(stringlistmodel)`.
- **Integration role**: Stable API endpoint for consumers needing a simple text list model.
- **Risks**:
  - API intentionally narrow; advanced role schemas/custom columns require custom model.
- **Study notes**:
  - Compare with `.cpp` for exact validation and role acceptance behavior.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qtransposeproxymodel.cpp`
- **Purpose**: Implementation of `QTransposeProxyModel`, swapping source rows/columns (including parent coordinate transposition for trees).
- **Important symbols/configuration**:
  - Core mapping: `uncheckedMapToSource` and `uncheckedMapFromSource` swap `(row, column)` while preserving internal pointer.
  - Signal bridge converts source row/column insert/remove/move to opposite proxy operations.
  - Layout change handling swaps sort hints (`VerticalSortHint` ↔ `HorizontalSortHint`) and remaps persistent indexes.
  - `sort()` is explicitly no-op; recommends stacking `QSortFilterProxyModel` above if needed.
- **Dependencies**: public/private transpose headers, `QAbstractProxyModel` signals, `QPersistentModelIndex`, `std::array` connections.
- **Integration role**: Structural proxy for matrix-like view transformations without copying source data.
- **Risks**:
  - Assumes source model behavior remains coherent under axis-swapped operations.
  - Parent transposition in tree models is nontrivial; incorrect source invariants can surface quickly.
  - Uses `std::bind` connection adapters; debugging signal flow can be less direct.
- **Study notes**:
  - Read together with private header; most operational complexity is in connection callbacks.
  - Validate move semantics carefully (`moveRows` ↔ `moveColumns`) when integrating custom sources.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qtransposeproxymodel.h`
- **Purpose**: Public API declaration for transposition proxy.
- **Important symbols/configuration**:
  - Full set of mapping and structure mutator overrides (`insert/remove/move` rows/columns, `mapTo/FromSource`, `index/parent`).
  - Protected ctor for d-pointer-based extension.
  - Copy disabled, private implementation via `Q_DECLARE_PRIVATE`.
- **Dependencies**: `QAbstractProxyModel`, config gate `QT_REQUIRE_CONFIG(transposeproxymodel)`.
- **Integration role**: Consumer-facing contract for row/column transposed proxy behavior.
- **Risks**:
  - Sorting intentionally unsupported in this class; must compose with other proxies for sorted transposed views.
- **Study notes**:
  - API is straightforward; behavior nuances live in `.cpp` and private callbacks.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qtransposeproxymodel_p.h`
- **Purpose**: Private implementation header for transpose proxy.
- **Important symbols/configuration**:
  - `QTransposeProxyModelPrivate` extends `QAbstractProxyModelPrivate`.
  - Tracks persistent indexes during layout changes:
    - `layoutChangePersistentIndexes`,
    - `layoutChangeProxyIndexes`.
  - Owns `sourceConnections` (`std::array<QMetaObject::Connection, 18>`).
  - Declares all source-event handlers and unchecked mapping helpers.
- **Dependencies**: private Qt model internals (`qabstractproxymodel_p.h`), public transpose header.
- **Integration role**: Encapsulates event translation and state bookkeeping not exposed in public API.
- **Risks**:
  - Private API volatility (“not part of Qt API” warning); unsuitable for external dependency.
  - Consistency between saved persistent index lists is critical during layout transitions.
- **Study notes**:
  - Use as roadmap for callback responsibilities; implementation details are in `.cpp`.

