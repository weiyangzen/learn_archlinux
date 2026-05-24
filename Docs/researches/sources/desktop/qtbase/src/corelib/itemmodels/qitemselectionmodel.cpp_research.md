# Research: sources/desktop/qtbase/src/corelib/itemmodels/qitemselectionmodel.cpp

Source group: `group-014213-b193a916bf89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/corelib/itemmodels/qidentityproxymodel.cpp`

- **Purpose**
  - Implements `QIdentityProxyModel` as a structural no-op proxy: indexes, rows/columns, and selection ranges are forwarded to source with minimal remapping.
- **Important symbols / configuration**
  - Core mapping: `mapFromSource()`, `mapToSource()`, `index()`, `parent()`, `sibling()`.
  - Source wiring in `setSourceModel()` via `m_sourceModelConnections` (18 connection slots).
  - New behavior toggles (since 6.8): `setHandleSourceLayoutChanges(bool)`, `setHandleSourceDataChanges(bool)`.
  - Uses `internalPointer()` passthrough when creating proxy/source indexes.
- **Dependencies**
  - `QAbstractProxyModel`, `QIdentityProxyModelPrivate`, `QItemSelection`, `QObjectPrivate::connect`, `QPersistentModelIndex`.
- **Integration role**
  - Acts as a base proxy for subclasses that alter data semantics (roles/appearance) without changing model topology.
  - Ensures source model structural/data/layout/reset signals are translated into proxy begin/end and emitted signals.
- **Risks / caveats**
  - `internalPointer()` passthrough assumes source index internals remain valid under source semantics.
  - `setHandleSource*Changes()` only takes effect after `setSourceModel()` reconnection.
  - Heavy reliance on correct signal ordering (`begin...`/`end...`) from source model; malformed source behavior propagates issues.
- **Study notes**
  - Layout change handling snapshots proxy persistent indexes, maps to source, then remaps on `layoutChanged()` with `changePersistentIndex()`.
  - `match()` intentionally defers to base proxy logic.

---

### FILE: `sources/desktop/qtbase/src/corelib/itemmodels/qidentityproxymodel.h`

- **Purpose**
  - Public API declaration for identity proxy model behavior.
- **Important symbols / configuration**
  - `QT_REQUIRE_CONFIG(identityproxymodel)`.
  - Overrides for mapping, structure mutation (`insert/remove/move rows/columns`), selection mapping, and source assignment.
  - Protected customization knobs: `setHandleSourceLayoutChanges()`, `setHandleSourceDataChanges()`.
- **Dependencies**
  - Inherits `QAbstractProxyModel`; uses Qt model/view types (`QModelIndex`, `QItemSelection`, `QVariant`, `QMimeData`).
- **Integration role**
  - Stable public contract used by views/proxies and by subclasses adding role/data transforms.
- **Risks / caveats**
  - Copy disabled (`Q_DISABLE_COPY`), so ownership/lifetime is QObject-based only.
  - Toggle APIs are protected; only subclasses can alter auto-handling behavior.

---

### FILE: `sources/desktop/qtbase/src/corelib/itemmodels/qidentityproxymodel_p.h`

- **Purpose**
  - Private implementation state and source-signal handlers for `QIdentityProxyModel`.
- **Important symbols / configuration**
  - `m_handleLayoutChanges`, `m_handleDataChanges` defaults `true`.
  - `m_sourceModelConnections` fixed `std::array<QMetaObject::Connection, 18>`.
  - Persistent-index remap buffers: `layoutChangePersistentIndexes`, `proxyIndexes`.
- **Dependencies**
  - `QAbstractProxyModelPrivate`, `QIdentityProxyModel`, Qt private headers.
- **Integration role**
  - Encapsulates all source->proxy signal translation logic and temporary state.
- **Risks / caveats**
  - Private header explicitly unstable across versions; not API-safe for external use.
  - Fixed connection array size must stay synchronized with `setSourceModel()` connection list.

---

### FILE: `sources/desktop/qtbase/src/corelib/itemmodels/qitemselectionmodel.cpp`

- **Purpose**
  - Implements selection range math (`QItemSelectionRange`, `QItemSelection`) and runtime selection tracking/updates (`QItemSelectionModel`).
- **Important symbols / configuration**
  - Range ops: `intersects()`, `intersected()`, `isEmpty()`, `indexes()`, `merge()`, `split()`.
  - Selection model core state transitions: `select()`, `setCurrentIndex()`, `emitSelectionChanged()`, `hasSelection()`.
  - Model-change handlers in private class: row/column insert/remove, layout change, model reset/destroy.
  - Optimization paths:
    - `QItemSelectionRangeRefCache` for expensive `QPersistentModelIndex` access.
    - Vertical-sort path with row-length compaction (`savedPersistentRowLengths`).
    - “all table selected” fast-path (`tableSelected`).
- **Dependencies**
  - `QAbstractItemModel`, `QPersistentModelIndex`, Qt private model/object/property internals, STL algorithms.
- **Integration role**
  - Canonical selection engine used by item views and proxy/view interactions across Qt model/view.
  - Bridges mutable model topology changes to consistent selected/current indexes.
- **Risks / caveats**
  - Complexity is high in merge/split/diff logic; edge-case regressions likely around overlapping ranges.
  - Emits `selectionChanged()` during model mutations; slots must not mutate model directly (explicitly documented).
  - Behavior around bindable `model` on destruction intentionally violates pure binding semantics for compatibility.
- **Study notes**
  - `emitSelectionChanged()` computes minimal selected/deselected delta by removing equal ranges, finding intersections, then splitting.
  - `hasSelection()` forces pending model ops execution to avoid lazy-sort invalidation issues (`QTBUG-94546` reference in comments).

---

### FILE: `sources/desktop/qtbase/src/corelib/itemmodels/qitemselectionmodel.h`

- **Purpose**
  - Public declarations for selection ranges, selection containers, and selection model QObject API.
- **Important symbols / configuration**
  - `QItemSelectionRange` stores `QPersistentModelIndex tl/br`.
  - `QItemSelectionModel::SelectionFlag` bitmask (`Clear`, `Select`, `Deselect`, `Toggle`, `Current`, `Rows`, `Columns`, combos).
  - Meta-object properties: `model`, `hasSelection`, `currentIndex`, `selection`, `selectedIndexes`.
  - `QItemSelection` extends `QList<QItemSelectionRange>` with merge/split/select utilities.
- **Dependencies**
  - `QAbstractItemModel`, `QList`, `QPersistentModelIndex`, Qt meta-type declarations.
- **Integration role**
  - Exposes the core selection API consumed by views, delegates, and application logic.
- **Risks / caveats**
  - API allows complex flag combinations; caller misuse can cause unexpected layered selection behavior (`currentSelection` vs committed ranges).
  - `selection()` returns by value; large selections can be expensive.

---

### FILE: `sources/desktop/qtbase/src/corelib/itemmodels/qitemselectionmodel_p.h`

- **Purpose**
  - Private state machine backing `QItemSelectionModel`.
- **Important symbols / configuration**
  - Maintains `ranges`, `currentSelection`, `currentIndex`, `currentCommand`.
  - Layout persistence buffers (`savedPersistentIndexes`, row-length variants).
  - Property-backed model pointer: `Q_OBJECT_COMPAT_PROPERTY_WITH_ARGS(..., model, ...)`.
  - 12 model signal connections in `connections`.
- **Dependencies**
  - `QObjectPrivate`, `qproperty_p.h`, Qt model classes.
- **Integration role**
  - Centralizes mutation handling and signal hookups for safe selection updates through model structural changes.
- **Risks / caveats**
  - Private/unstable header.
  - `finalize()` merge semantics are critical; subtle ordering bugs can affect visible selection state.

---

### FILE: `sources/desktop/qtbase/src/corelib/itemmodels/qrangemodel.cpp`

- **Purpose**
  - Implements `QRangeModel`, an adapter from generic C++ ranges to `QAbstractItemModel` with list/table/tree support.
- **Important symbols / configuration**
  - PIMPL `QRangeModelPrivate` stores:
    - type-erased implementation `impl` (`QRangeModelImplBase`)
    - role cache, MIME cache, sort settings, auto-connect policy, interface version gating.
  - Version-gated dispatch (`m_interfaceVersion`) for newer virtual behaviors (`multiData`, `match`, DnD helpers, sort).
  - Property auto-connect support via `PropertyChangedHandler` / `ConstPropertyChangedHandler`.
  - Role helpers: `roleNamesForMetaObject()`, `roleNamesForSimpleType()`, role-property mapping utilities.
- **Dependencies**
  - `QRangeModelImplBase` / generic impl classes (defined elsewhere), `QAbstractItemModel`, `QMetaProperty`, `QCollator`, MIME and QVariant infrastructure.
- **Integration role**
  - New generic model facility (since 6.10) enabling model/view over arbitrary C++ containers without writing custom model subclasses.
  - Bridges Qt signals/properties with C++ range mutation/read semantics.
- **Risks / caveats**
  - Correctness/perf heavily depends on underlying range/iterator stability and protocol conformance (especially tree mode).
  - Auto-connect policies can create large connection counts/memory growth (`Full`/`OnRead` trade-off).
  - Inline template constructor + impl specialization has binary-compat/ODR caveats (documented in comments).
  - For older compiled interface versions, newer overrides are intentionally bypassed.
- **Study notes**
  - Many public methods are thin dispatchers to impl calls; behavior details are mostly in `qrangemodel_impl*`.
  - Sorting and matching bypass subclass `data()` override paths in documented cases.

---

### FILE: `sources/desktop/qtbase/src/corelib/itemmodels/qrangemodel.h`

- **Purpose**
  - Public API and template constructors for `QRangeModel`, including customization points.
- **Important symbols / configuration**
  - `Q_PROPERTY` set includes `roleNames`, `autoConnectPolicy` (6.11), `sortRole`/`sortCollator`/drag-drop actions (6.12).
  - Template customization hooks:
    - `RowOptions<T>` (`RowCategory`, optional header/flags customization)
    - `ItemAccess<T>` (role read/write/flags customization).
  - Three constructor templates cover table range, implicit tree, explicit tree protocol.
  - Private ctor takes `QRangeModelImplBase*`; forwarder helpers implemented inline for impl access to protected model APIs.
- **Dependencies**
  - `qrangemodel_impl.h`, `QAbstractItemModel`, MIME, events, `QCollator`.
- **Integration role**
  - Defines extension surface for strongly-typed model adapters while preserving QObject ABI usage.
- **Risks / caveats**
  - Multiple templated ctors rely on SFINAE constraints; ambiguous/incorrect range traits can produce hard compile diagnostics.
  - Overriding certain virtuals (`roleNames`, drag/drop actions) may conflict with property-managed behavior, as noted in docs.

