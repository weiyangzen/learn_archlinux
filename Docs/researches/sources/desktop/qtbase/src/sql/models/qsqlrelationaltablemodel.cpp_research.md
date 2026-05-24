# Research: sources/desktop/qtbase/src/sql/models/qsqlrelationaltablemodel.cpp

Source group: `group-014694-e2bff9af4fc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/sql/models/qsqlquerymodel.cpp`
- **Purpose**: Core implementation of `QSqlQueryModel` (read-only table model over `QSqlQuery`) with incremental fetch support and model/view notifications.
- **Important symbols/config**:
  - `QSQL_PREFETCH` (255 rows per fetch batch).
  - `QSqlQueryModelPrivate::prefetch(int)` handles incremental row growth and `atEnd`.
  - Nested reset guards: `nestedResetLevel` in `beginResetModel()/endResetModel()`.
  - `setQuery(QSqlQuery&&)`, `refresh()`, `indexInQuery()`, `insertColumns()/removeColumns()`.
- **Dependencies**: `QAbstractTableModel`, `QSqlQuery`, `QSqlDriver`, `QSqlRecord`, `QSqlField`, `QSqlError`.
- **Integration role**: Base SQL model class used directly by views and subclassed by `QSqlTableModel`; provides query lifecycle, header overrides, role names (`display`), and row/column mapping.
- **Risks/caveats**:
  - Forward-only queries are rejected.
  - `refresh()` uses `executedQuery()` and is not suitable for bound-parameter queries.
  - Prefetch/seek behavior has fallback path for drivers with limited seeking behavior.
  - `data()` mutates internal query cursor and error state (not thread-safe usage pattern).
- **Study notes**: Track how `colOffsets` + `rec.isGenerated()` allow inserted/hidden columns while preserving source-query column mapping.

## FILE: `sources/desktop/qtbase/src/sql/models/qsqlquerymodel.h`
- **Purpose**: Public API contract for `QSqlQueryModel`.
- **Important symbols/config**:
  - `QT_REQUIRE_CONFIG(sqlmodel)`.
  - Overloads for `setQuery`, including move-only query API.
  - Protected hooks (`queryChange()`, `indexInQuery()`, row/column/reset wrappers).
- **Dependencies**: QtCore model base + QtSql forward declarations / DB types.
- **Integration role**: Defines extension points used by `QSqlTableModel` and custom subclasses.
- **Risks/caveats**:
  - Deprecated copy-based `setQuery(const QSqlQuery&)` path is gated for removal.
  - Exposes const ref query accessor; caller must respect model ownership/lifetime.
- **Study notes**: The protected begin/end wrappers are intentionally overridden to cooperate with nested model reset logic in implementation.

## FILE: `sources/desktop/qtbase/src/sql/models/qsqlquerymodel_p.h`
- **Purpose**: Private state/utility definitions for query model internals.
- **Important symbols/config**:
  - `QSqlQueryModelPrivate` fields: `query`, `error`, `bottom`, `rec`, `atEnd`, `headers`, `colOffsets`, `nestedResetLevel`.
  - `QSqlQueryModelSql`: SQL keyword/string-builder helpers (`select`, `where`, `orderBy`, joins, etc.).
- **Dependencies**: Private Qt headers, SQL types, `QVarLengthArray`.
- **Integration role**: Shared internal substrate used by `QSqlQueryModel` and reused by `QSqlTableModel`/relational model SQL assembly.
- **Risks/caveats**:
  - Private header explicitly unstable across Qt versions.
  - SQL helper is string-based assembly, so correctness depends on callers handling escaping/driver specifics.
- **Study notes**: `QSqlQueryModelSql` is foundational for cross-file SQL string composition patterns.

## FILE: `sources/desktop/qtbase/src/sql/models/qsqlrelationaldelegate.cpp`
- **Purpose**: Documentation-only TU for `QSqlRelationalDelegate`; functional methods are inline in header.
- **Important symbols/config**: Contains class docs and `\fn` declarations only.
- **Dependencies**: Minimal (`qglobal.h`).
- **Integration role**: Keeps generated docs and linkage structure consistent while logic lives in header.
- **Risks/caveats**: Easy to miss behavior if only reading `.cpp`; actual editing logic is in `.h`.
- **Study notes**: Treat header as canonical implementation for delegate behavior.

## FILE: `sources/desktop/qtbase/src/sql/models/qsqlrelationaldelegate.h`
- **Purpose**: Inline implementation of delegate for editing foreign-key columns via `QComboBox`.
- **Important symbols/config**:
  - `QT_WIDGETS_LIB` gating.
  - `createEditor()` binds combo to `relationModel(column)` and relation display column.
  - `setEditorData()` forces `DisplayRole` presentation for combos.
  - `setModelData()` writes both display text (`DisplayRole`) and key (`EditRole`) to relational model.
  - `fieldIndex()` strips identifier delimiters via driver before lookup.
- **Dependencies**: QtWidgets delegate/combo/listview, `QSqlRelationalTableModel`, `QSqlDriver`.
- **Integration role**: UI edit bridge for `QSqlRelationalTableModel` foreign keys.
- **Risks/caveats**:
  - Assumes valid relation child model and selected combo index.
  - Role dual-write (`DisplayRole` + `EditRole`) is subtle and required for relational display coherence.
- **Study notes**: Key path is model-role choreography rather than widget complexity.

## FILE: `sources/desktop/qtbase/src/sql/models/qsqlrelationaltablemodel.cpp`
- **Purpose**: Implements relational table model with foreign-key resolution, relation-side models, SQL join query generation, and relation-aware updates.
- **Important symbols/config**:
  - `QRelation` helper: relation metadata + child model + key→display dictionary cache.
  - `QRelatedTableModel`: relation-table model subclass that refreshes dictionary after non-first `select()`.
  - `QSqlRelationalTableModelPrivate::relations`, `baseRec`, `joinMode`.
  - `selectStatement()` builds joined SELECT with aliasing for duplicate display column names.
  - `setData()` validates FK values against relation dictionary for `EditRole`.
  - `translateFieldNames()` maps aliased relation display fields back to base record fields before DB write.
  - Explicit FIXME: `InnerJoin` known broken; `LeftJoin` recommended for correctness.
- **Dependencies**: `QSqlTableModel` internals, query/driver/record/index types, SQL helper from `QSqlQueryModelSql`.
- **Integration role**: Extends editable table model to human-readable relation columns and relation-aware filtering/sorting.
- **Risks/caveats**:
  - String-key dictionary (`QHash<QString,QVariant>`) may blur type distinctions in FK keys.
  - Relation cache invalidation relies on data/row insert/remove signals; other external DB changes require reselection.
  - Join behavior difference is significant; default `InnerJoin` can hide rows/null FK cases and has noted correctness issue.
- **Study notes**: Focus on three layers: SQL alias/join generation, dictionary caching lifecycle, and write-path field translation.

## FILE: `sources/desktop/qtbase/src/sql/models/qsqlrelationaltablemodel.h`
- **Purpose**: Public API for relational table model and relation descriptor.
- **Important symbols/config**:
  - `QSqlRelation` value type (`tableName`, `indexColumn`, `displayColumn`, `isValid()`).
  - `QSqlRelationalTableModel::JoinMode` (`InnerJoin`, `LeftJoin`).
  - Relation APIs: `setRelation`, `relation`, `relationModel`, `setJoinMode`.
- **Dependencies**: Inherits `QSqlTableModel`; QtSql global/type infrastructure.
- **Integration role**: User-facing relational extension point for DB-backed editable models.
- **Risks/caveats**:
  - API allows invalid/late relation setup; behavior depends on caller sequencing (`setTable`, `select`, relations).
- **Study notes**: Distinguish between relation metadata (`QSqlRelation`) and operational relation models (`relationModel`).

## FILE: `sources/desktop/qtbase/src/sql/models/qsqltablemodel.cpp`
- **Purpose**: Full editable SQL table model implementation (single table), with caching, edit strategies, SQL submit/revert flows, and model/view synchronization.
- **Important symbols/config**:
  - Edit strategies: `OnFieldChange`, `OnRowChange`, `OnManualSubmit`.
  - Core cache map (`row -> ModifiedRow`) drives dirty state and staged edits.
  - `exec()` handles prepared/non-prepared execution and lock workaround for `SimpleLocking` drivers.
  - CRUD low-level methods: `updateRowInTable`, `insertRowIntoTable`, `deleteRowFromTable`.
  - `submitAll()`, `revertAll()`, `selectRow()` provide commit/refresh workflows.
  - `indexInQuery()` offsets model rows by inserted cached rows.
- **Dependencies**: `QSqlQueryModel` base + SQL driver/query/result/record/index primitives.
- **Integration role**: Primary editable SQL model; superclass for relational model.
- **Risks/caveats**:
  - SQL construction/escaping correctness is delegated to driver helpers; still sensitive to driver quirks.
  - Strategy constraints can reject edits/removals when other dirty rows exist.
  - Failed submit may leave partially applied state depending on strategy.
  - Model state depends on cache/query coherence; repeated `select()` resets staged changes.
- **Study notes**: Best read path is cache state machine (`ModifiedRow`) first, then strategy-dependent control flow in `setData`, `removeRows`, `submitAll`.

## FILE: `sources/desktop/qtbase/src/sql/models/qsqltablemodel.h`
- **Purpose**: Public/protected API for editable single-table SQL model.
- **Important symbols/config**:
  - Edit API (`setData`, `setRecord`, `insertRecord`, `submit/submitAll`, `revert/revertAll`).
  - Query shaping (`setFilter`, `setSort`, `selectStatement`, `orderByClause`).
  - Signals for mutation hooks (`primeInsert`, `beforeInsert`, `beforeUpdate`, `beforeDelete`).
- **Dependencies**: Inherits `QSqlQueryModel`, uses `QSqlDatabase`, `QSqlRecord`, `QSqlIndex`.
- **Integration role**: Main app-facing class for CRUD model/view integration.
- **Risks/caveats**:
  - `setData` for non-`EditRole` falls back to base model behavior, which can surprise callers expecting write semantics.
  - Protected low-level DB methods are extensibility points but easy to misuse if cache/strategy assumptions are broken.
- **Study notes**: Public API maps closely to internal strategy/cache transitions in `.cpp`; keep both open when auditing behavior.

## FILE: `sources/desktop/qtbase/src/sql/models/qsqltablemodel_p.h`
- **Purpose**: Private internals for `QSqlTableModel`, including cache state machine and DB execution helpers.
- **Important symbols/config**:
  - `QSqlTableModelPrivate` fields: db connection, sort/filter/table metadata, primary index, `editQuery`, cache.
  - `ModifiedRow` encapsulates operations (`None/Insert/Update/Delete`), generated flags, submit/revert/refresh logic, primary key extraction.
  - Utility methods: `insertCount`, `nameToIndex`, `strippedFieldName`, `initRecordAndPrimaryIndex`.
- **Dependencies**: Private query-model header, SQL index types, `QMap`.
- **Integration role**: Central mutable state for editable behavior across `QSqlTableModel` and subclasses.
- **Risks/caveats**:
  - Private API instability across Qt releases.
  - `ModifiedRow` semantics are subtle (e.g., `m_insert` persists independently from op transitions), requiring careful reasoning during maintenance.
- **Study notes**: This file is the best entry point for understanding dirty-state invariants and why model operations permit/deny edits under different strategies.

