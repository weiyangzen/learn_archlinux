# Research: sources/desktop/qtbase/src/corelib/itemmodels/qconcatenatetablesproxymodel.cpp

Source group: `group-014212-5657e038d9b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/itemmodels/qabstractitemmodel.cpp`

- **Purpose**
  - Main implementation for Qt item-model fundamentals: `QAbstractItemModel`, `QModelIndex`, `QPersistentModelIndex`, plus base behavior for list/table model subclasses.
- **Important symbols / behavior**
  - Persistent index lifecycle: `QPersistentModelIndexData::create/destroy`, `QAbstractItemModelPrivate::persistent` hash/stacks.
  - Structural change plumbing: `begin*/end*` for rows/columns/moves/reset, with internal `Change` stack and persistent-index remapping.
  - Validation/debug: `checkIndex()` with logging categories `qt.core.qabstractitemmodel.checkindex` and reset logging.
  - Data retrieval optimization path: `multiData(QModelRoleDataSpan)`.
  - Sorting helper: `QAbstractItemModel::compareData()` (weak ordering with fallback conversions/string compare, optional `QCollator`).
  - Drag/drop serialization: `encodeData()`, `decodeData()`, default MIME `application/x-qabstractitemmodeldatalist`.
  - Built-in minimal empty model via `QEmptyItemModel` and `staticEmptyModel()`.
- **Dependencies**
  - QtCore containers/variant/index infra, `QMimeData`, `QDataStream`, `QCollator`, optional `QRegularExpression`, logging.
- **Integration role**
  - Core contract used by all views, delegates, proxy models, selection models, and QML/Widgets model-view pipelines.
- **Risks / pitfalls**
  - Incorrect `begin*/end*` pairing or wrong ranges breaks persistent indexes and view consistency.
  - Passing illegal indexes is explicitly undefined behavior; `checkIndex` is diagnostic only.
  - Persistent-index bookkeeping is intricate; duplicate/incorrect `changePersistentIndex*` usage can trigger corruption asserts.
  - `decodeData()` assumes model supports insertion/setters meaningfully; partial implementations can yield odd drop behavior.
- **Study notes**
  - Read this file together with `qabstractitemmodel_p.h`; many correctness guarantees live in private helpers, not just public API docs.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qabstractitemmodel.h`

- **Purpose**
  - Public API declarations for item-model stack: `QModelIndex`, `QPersistentModelIndex`, `QAbstractItemModel`, `QAbstractTableModel`, `QAbstractListModel`, plus role-span utilities.
- **Important symbols / configuration**
  - `QModelRoleData` / `QModelRoleDataSpan` for batched role fetches.
  - `QModelIndex` value semantics + strong ordering/comparison helpers.
  - `QAbstractItemModel::CheckIndexOption` flags (`IndexIsValid`, `DoNotUseParent`, `ParentIsInvalid`).
  - Full signal contract (`dataChanged`, insert/remove/move/reset/layout signals with `QPrivateSignal`).
  - `createIndex(...)` protected API for model implementers.
  - `QT_REQUIRE_CONFIG(itemmodel)` gate.
- **Dependencies**
  - QtCore compare/hash/list/object/variant; meta-object system via `Q_OBJECT`, `Q_INVOKABLE`, `Q_REVISION`.
- **Integration role**
  - Defines what model subclasses must/should implement and what proxy/view code can rely on.
- **Risks / pitfalls**
  - Misusing `QModelIndex` internals (`internalPointer/internalId`) across model boundaries is unsafe.
  - Overriding APIs without emitting required signals causes stale views/selections.
- **Study notes**
  - The inline methods near file end are operationally important (not just convenience), especially index accessors and hash behavior.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qabstractitemmodel_p.h`

- **Purpose**
  - Private (non-API) internals backing `QAbstractItemModel` behavior and persistent-index mechanics.
- **Important symbols**
  - `QPersistentModelIndexData` with atomic refcount.
  - `QtPrivate::QModelIndexWrapper` hash workaround (comment notes planned Qt 7 cleanup).
  - `QAbstractItemModelPrivate::Change` stack and `Persistent` struct (`indexes`, `moved`, `invalidated`).
  - Internal helpers for row/column insert/remove/move propagation and validity checks.
  - Compatibility helpers: `legacyEnumValueFromModelData`, `legacyFlagValueFromModelData`.
- **Dependencies**
  - QObject private internals, stacks/sets/hashes, Qt private property machinery.
- **Integration role**
  - Central private state machine used by base class and many model/proxy implementations.
- **Risks**
  - Private header explicitly unstable across versions; downstream code must not depend on it as stable API.
- **Study notes**
  - Useful for understanding subtle behavior (persistent index remap, move legality), but not for external API commitments.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qabstractproxymodel.cpp`

- **Purpose**
  - Concrete forwarding implementation for single-source proxies (`QAbstractProxyModel`).
- **Important symbols / behavior**
  - Source lifecycle: `setSourceModel()`, null mapped to internal static empty model.
  - Signal wiring table in `setSourceModel()` for destruction and top-level row/column changes.
  - Deferred header updates via queued `emitHeaderDataChanged()` and orientation-specific scheduling.
  - Default forwarding for data/edit/fetch/sort/flags/mime/role APIs through `mapToSource` / `mapFromSource`.
  - Drop mapping helper: `mapDropCoordinatesToSource(...)`.
  - `createSourceIndex(...)` convenience for pointer-preserving mappings.
- **Dependencies**
  - `QAbstractProxyModelPrivate`, `QItemSelectionModel`/`QItemSelection`, Qt meta-object queued invoke.
- **Integration role**
  - Base implementation for most proxies; subclasses mainly provide mapping logic.
- **Risks / pitfalls**
  - Incorrect mapping functions in subclasses corrupt nearly every forwarded operation.
  - Header mapping relies on index mapping assumptions; sparse/filtered proxies may need overrides.
- **Study notes**
  - Focus on source-switch semantics and connected signals; many proxy bugs come from incomplete reset/reconnect logic.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qabstractproxymodel.h`

- **Purpose**
  - Public declaration of single-source proxy base class.
- **Important symbols**
  - `sourceModel` property (`Q_PROPERTY`, bindable API).
  - Pure virtual mapping contract: `mapToSource`, `mapFromSource`.
  - Default overrides for forwarding model API.
  - `sourceModelChanged` signal and private slots for source event handling.
- **Dependencies**
  - Inherits `QAbstractItemModel`; uses bindable property support.
- **Integration role**
  - Canonical extension point for sort/filter/transform proxies in Qt model/view.
- **Risks**
  - Subclasses must preserve model invariants (index legality, signal ordering, reset behavior).
- **Study notes**
  - Pair with `.cpp` and private header to understand what you get “for free” vs what subclass must implement.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qabstractproxymodel_p.h`

- **Purpose**
  - Private state/slots for `QAbstractProxyModel`.
- **Important symbols**
  - `Q_OBJECT_COMPAT_PROPERTY_WITH_ARGS` storage for source model (`model`) + forwarders.
  - Private slots for source row/column insertion/removal tracking.
  - Header update scheduling flags (`sourceHadZeroRows`, `sourceHadZeroColumns`, `update*Header`).
  - Drop-coordinate translation helper.
- **Dependencies**
  - `qproperty_p.h` and `qabstractitemmodel_p.h` internals.
- **Integration role**
  - Encapsulates connection-side behavior so public class can mostly forward.
- **Risks**
  - Private API instability; behavior may change between Qt versions.
- **Study notes**
  - Helpful for debugging delayed header updates and source-model binding behavior.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qconcatenatetablesproxymodel.cpp`

- **Purpose**
  - Multi-source proxy that concatenates rows of several flat source models into one flat model.
- **Important symbols / behavior**
  - Private `ModelInfo` stores each source model + 17 signal connections.
  - Row mapping: `computeRowsPrior()`, `sourceModelForRow()`, `mapFromSource()/mapToSource()`.
  - Column policy: proxy column count is **minimum** of all source column counts.
  - Dynamic add/remove sources with begin/end insert/remove + column count recalculation.
  - Layout handling stores persistent indexes across source `layoutAboutToBeChanged/layoutChanged`.
  - Role names (since 6.9): union of underlying `roleNames()`, later models override on key collision.
  - DnD routing to appropriate source model via `mapDropCoordinatesToSource`.
- **Dependencies**
  - `QAbstractItemModelPrivate`, var-length arrays, QObject private connect helpers.
- **Integration role**
  - Specialized composition model for merging multiple list/table models without tree support.
- **Risks / pitfalls**
  - Flat-model only; child parents are ignored/rejected in many slots.
  - `mimeData()` asserts single-row-compatible drag (cross-source multi-row drag unsupported by default).
  - Column truncation can silently hide extra source columns.
  - Uses `sender()`-based slot dispatch; correctness depends on connection integrity.
- **Study notes**
  - Key design tradeoff: simplicity and genericity over preserving all columns/complex drag semantics.

---

### `sources/desktop/qtbase/src/corelib/itemmodels/qconcatenatetablesproxymodel.h`

- **Purpose**
  - Public API for concatenating multiple source table/list models by rows.
- **Important symbols**
  - Source management: `addSourceModel`, `removeSourceModel`, `sourceModels`.
  - Mapping APIs (`mapFromSource`, `mapToSource`, revisioned in 6.11).
  - Overrides for data/edit/headers/rows/columns/mime/drop/span/roleNames.
  - `QT_REQUIRE_CONFIG(concatenatetablesproxymodel)` feature gate.
- **Dependencies**
  - Directly on `QAbstractItemModel`.
- **Integration role**
  - Consumer-facing entry point for multi-model concatenation behavior implemented in `.cpp`.
- **Risks**
  - Caller must avoid adding same source twice (asserted internally).
- **Study notes**
  - API shape intentionally mirrors proxy usage patterns, despite not inheriting `QAbstractProxyModel` (multi-source constraint).

