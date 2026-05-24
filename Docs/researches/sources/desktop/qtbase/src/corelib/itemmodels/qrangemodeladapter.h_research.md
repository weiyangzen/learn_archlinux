# Research: sources/desktop/qtbase/src/corelib/itemmodels/qrangemodeladapter.h

Source group: `group-014214-54808aaac34d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/itemmodels/qrangemodel_impl.h`

**Purpose**
- Internal implementation backbone for `QRangeModel`: adapts arbitrary C++ ranges/rows (values, tuples, arrays, maps, QObject/gadget types, pointer-wrapped types) into Qt’s `QAbstractItemModel` behavior.
- Implements both flat table/list and tree semantics via template specialization and protocol detection.

**Important symbols / configuration**
- `QRangeModelDetails::*` traits/utilities:
- `pointerTo`, `refTo`, `wrapped_t`, `is_validatable`, `is_smart_ptr`, `is_multi_role`, `range_traits`, `row_traits`, `protocol_traits`.
- Row customization hooks:
- `QRangeModelItemAccess<T>` (static `readRole/writeRole/flags` detection),
- `QRangeModelRowOptions<T>` (`rowCategory`, `headerData`, `flags`).
- Protocols:
- `ListProtocol`, `TableProtocol`, `DefaultTreeProtocol`; compile-time tree/list/table routing.
- Property auto-connect:
- `AutoConnectContext`, `PropertyData`/`PropertyCache`/`ConnectionStorage`.
- Core polymorphic bridge:
- `QRangeModelImplBase` quasi-virtual interface (`index`, `data`, `setData`, row/column insert/move/remove, `sort`, `match`, MIME DnD).
- Concrete engines:
- `QRangeModelImpl<Structure, Range, Protocol>`,
- `QGenericTreeItemModelImpl<Range, Protocol>`,
- `QGenericTableItemModelImpl<Range>`.

**Dependencies**
- Qt model/meta layers: `QAbstractItemModel`, `QModelIndex`, `QMetaObject`, `QMetaProperty`, `QVariant`, `QCollator`, MIME APIs.
- Qt private infra: `QQuasiVirtualInterface`, `CompactStorage`, `qxp::is_detected`, `q23::forward_like`.
- STL algorithms/traits/iterators and optional/ranges-like patterns.

**Integration role**
- Called by `QRangeModel` public API to execute model operations against user-provided storage.
- Supplies role-name mapping from metaobjects/simple types.
- Handles signal-safe updates (`begin/endInsert*`, persistent indexes, `dataChanged`) and optional QObject property auto-wiring.
- Provides sorting/matching and drag-drop behavior consistent with Qt model contracts.

**Risks**
- High template complexity: long compile times, subtle SFINAE behavior, difficult diagnostics.
- Ownership pitfalls with pointer rows:
- guarded by static-assert for ambiguous shared/copied raw-pointer ownership, but custom protocols can still be error-prone.
- Mutability and container capability constraints are strict (`insert/erase/resize/rotate/splice` checks); unsupported containers degrade functionality silently to `false`.
- Tree parent/child consistency depends on protocol correctness; bad `setParentRow/childRows` logic can corrupt hierarchy or persistent indexes.
- `std::optional` rows/ranges are intentionally unsupported (static_assert), potential migration trap.
- Runtime warning paths (`qWarning/qCritical`) indicate failed writes/comparisons rather than hard failures in release.

**Study notes**
- Start with `range_traits`, `row_traits`, `protocol_traits` to understand compile-time routing.
- Then read `setData`/`itemData`/`multiData` (`ItemReader`) for role-resolution precedence.
- Follow insert/remove/move/sort in `QRangeModelImpl` plus tree/table specializations for structure-specific behavior.
- Track auto-connect logic (`setAutoConnectPolicy`, `connectPropertyOnRead`) separately; it is orthogonal but cross-cutting.


## FILE: `sources/desktop/qtbase/src/corelib/itemmodels/qrangemodeladapter.h`

**Purpose**
- Public/tech-preview convenience wrapper `QRangeModelAdapter<Range, Protocol, Model>` exposing STL-like access/iteration and mutation APIs over a `QRangeModel`.
- Makes model-backed data feel like container references while still going through Qt model roles and signals.

**Important symbols / configuration**
- Core types:
- `Impl = QRangeModelDetails::RangeImplementation<...>`,
- `Storage = QRangeModelDetails::AdapterStorage<...>`.
- Reference proxies:
- `DataReference` (single cell/list item proxy, writes via `Qt::RangeModelAdapterRole`),
- `ConstRowReference` / `RowReference` (row-level proxy/view).
- Iterators:
- `ColumnIterator`/`ConstColumnIterator`,
- `RowIterator`/`ConstRowIterator` (random-access semantics).
- SFINAE gates:
- `if_list/if_table/if_tree`, `if_writable`, `if_canInsertRows`, `if_canMoveItems`, compatibility traits for row/data insertion.
- API surface:
- `at`, `operator[]`, `data/setData`, index by row/col/path (`QSpan<const int>` for trees),
- row/column insert/remove/move,
- full-range assignment (`assign(...)` overloads).

**Dependencies**
- Relies on `qrangemodeladapter_impl.h` and underlying `QRangeModelImpl` internals.
- Uses Qt numeric utility `q26::saturating_cast` for size checks during assign.
- Depends on Qt model APIs (`QModelIndex`, `QAbstractItemModel` operations) and meta-type conversions via QVariant.

**Integration role**
- Acts as ergonomic façade over `QRangeModel`, preserving Qt notifications and model invariants during mutations.
- Bridges typed C++ data access with model role transport (`QVariant`), especially via `DataReference` assignment path.
- Tree sub-adapters are created from parent indexes, enabling recursive adapter views.

**Risks**
- Proxy semantics can surprise users:
- `DataReference`/`RowReference` are model-backed handles, not detached values.
- Writes rely on `setData` conversion; incompatible metatypes fail at runtime (warnings in debug).
- Tree row replacement (`RowReference::assign`) performs structural operations (remove/insert children, optional deleteRow); misuse can be expensive and side-effect-heavy.
- Insertion helpers reject self-insertion in some paths and assume container behaviors (`insert` overloads, size consistency).
- Many operations compile out via SFINAE depending on range/protocol traits; API availability may differ significantly per instantiation.

**Study notes**
- Read `DataReference::assign` first to understand write-through behavior.
- Then inspect `RowReference::assign` for tree-specific lifecycle semantics.
- Map each mutator (`insertRows/insertColumns/move*`) to underlying `Impl` calls to see which invariants are delegated vs enforced here.
- Keep trait gates in mind when reading API docs/tests: apparent methods may be conditionally unavailable.

