# Research: sources/desktop/qtbase/src/sql/compat/removed_api.cpp

Source group: `group-014686-9be0ee0849d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/sql/compat/removed_api.cpp`

**Purpose**
- Compatibility shim implementation file for Qt SQL APIs removed/deprecated across Qt 6.x.
- Reintroduces old signatures/behaviors behind version gates so older call sites can still link when removed-API support is enabled.

**Important symbols / configuration**
- `#define QT_SQL_BUILD_REMOVED_API`: marks this build unit as removed-API implementation.
- `QT_SQL_REMOVED_SINCE(6,4/6,5/6,6/6,8/6,10)`: section gates by removal version.
- `QT_CONFIG(sqlmodel)`: further gates model-related shims (`QSqlQueryModel`, `QSqlTableModel`).
- `QT_IGNORE_DEPRECATIONS(...)`: wraps calls to deprecated overloads.
- `QT6_CALL_NEW_OVERLOAD`: used to route `QSqlQueryModel::query()` to the new overload while preserving old signature.

**Key compatibility implementations**
- Qt 6.5 block:
  - `QSqlQueryModel::query() const` (old no-arg form) forwards to new overload.
  - `QSqlTableModel::setQuery(const QSqlQuery&)` forwards to base/model API.
- Qt 6.6 block:
  - `QSqlResult::boundValues() const` returns mutable internal values via `const_cast` from private data (`QSqlResultPrivate::values`).
- Qt 6.8 block:
  - `QString`-based overloads on `QSqlRecord` and `QSqlQuery` forward to `QStringView` versions (`contains`, `field`, `indexOf`, `isGenerated`, `isNull`, `setGenerated`, `setNull`, `setValue`, `value`).
- Qt 6.10 block:
  - Defines `QSqlDatabase::defaultConnection` from `QSqlDatabaseDefaultConnectionName::defaultConnection`.

**Dependencies**
- Public SQL headers: `qsqlquerymodel.h`, `qsqlquery.h`, `qsqltablemodel.h`, `qsqlrecord.h`, `qsqlfield.h`, `qsqldatabase.h`, `qsqlresult.h`.
- Private API: `<QtSql/private/qsqlresult_p.h>` for direct private-data access.

**Integration role**
- Centralized removed-API bridge in Qt SQL module (`compat`), keeping old ABI/API entry points available when configured.
- Helps downstream code migrate gradually to newer overloads (`QStringView`, new query API).

**Risks**
- Private-header dependency (`qsqlresult_p.h`) increases fragility across internal refactors.
- `const_cast` in `QSqlResult::boundValues()` weakens const-correctness and can enable mutation through const paths.
- Behavior depends heavily on compile-time macros; mismatch between library and consumer build flags can cause missing symbols/ABI surprises.

**Study notes**
- This file is a good map of SQL API migration points by Qt minor release.
- Focus review on forwarding correctness and signature preservation rather than business logic; nearly all functions are thin adapters.

