# Research: sources/desktop/qtbase/src/plugins/sqldrivers/psql/CMakeLists.txt

Source group: `group-014655-75fd319ca0ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/psql/CMakeLists.txt`
- **Purpose:** Builds the PostgreSQL Qt SQL driver plugin (`qsqlpsql`) as `QPSQLDriverPlugin`.
- **Important symbols/configuration:**
  - `qt_find_package(PostgreSQL MODULE)` requires libpq dev package.
  - `qt_internal_add_plugin(QPSQLDriverPlugin ... PLUGIN_TYPE sqldrivers ...)`.
  - Compile defines: `QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_TO_ASCII`, `QT_NO_CONTEXTLESS_CONNECT`.
  - Links `PostgreSQL::PostgreSQL`, `Qt::Core`, `Qt::CorePrivate`, `Qt::SqlPrivate`.
  - MinGW-specific: `DISABLE_PRECOMPILE_HEADERS ON` (workaround for header collision, QTBUG-90850).
- **Dependencies:** CMake Qt internals + PostgreSQL C client library.
- **Integration role:** Registers this module into Qt’s SQL driver plugin set.
- **Risks:** Build fragility on Windows/MinGW include resolution; reliance on private Qt targets implies tight coupling to qtbase internals.
- **Study notes:** Confirms this is a plugin, not a statically integrated driver by default.

## FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/psql/README`
- **Purpose:** Minimal build prerequisite note.
- **Important symbols/configuration:** Requires PostgreSQL development headers/libs; references Qt SQL driver build docs (`sql-driver.html`).
- **Dependencies:** External PostgreSQL SDK.
- **Integration role:** Human-facing pointer for enabling this plugin in custom Qt builds.
- **Risks:** Sparse guidance; easy for packagers to miss exact dependency versions/options.
- **Study notes:** No runtime behavior info; purely packaging/build context.

## FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/psql/main.cpp`
- **Purpose:** Qt plugin entrypoint/factory for PostgreSQL driver.
- **Important symbols/configuration:**
  - `QPSQLDriverPlugin : QSqlDriverPlugin`.
  - `Q_PLUGIN_METADATA(... FILE "psql.json")`.
  - `create(const QString &name)` returns `new QPSQLDriver` only for `"QPSQL"`.
- **Dependencies:** Qt plugin system (`QSqlDriverPlugin`) + internal driver header `qsql_psql_p.h`.
- **Integration role:** Connects plugin loading with the `QPSQL` key used by `QSqlDatabase::addDatabase`.
- **Risks:** Hardcoded key matching; mismatch with metadata key would break discovery.
- **Study notes:** Extremely thin adapter; all behavior lives in `qsql_psql.cpp`.

## FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/psql/psql.json`
- **Purpose:** Plugin metadata key map.
- **Important symbols/configuration:** `"Keys": ["QPSQL"]`.
- **Dependencies:** Consumed by Qt plugin loader.
- **Integration role:** Advertises this plugin under the `QPSQL` driver name.
- **Risks:** Single key only; no aliases.
- **Study notes:** Must stay consistent with `main.cpp::create()` logic.

## FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/psql/qsql_psql.cpp`
- **Purpose:** Full PostgreSQL driver/result implementation for Qt SQL, including connection, query execution, type conversion, metadata introspection, transactions, prepared statements, and notifications.
- **Important symbols/configuration:**
  - Core classes: `QPSQLDriver`, `QPSQLDriverPrivate`, `QPSQLResult`, `QPSQLResultPrivate`.
  - libpq integration: `PQconnectdb`, `PQexec`, `PQsendQuery`, `PQgetResult`, `PQprepare`, `PQexecPrepared`, `PQnotifies`, etc.
  - OID mapping via constants and `qDecodePSQLType()`.
  - Forward-only optimization via single-row mode (`PQsetSingleRowMode`) with `StatementId` tracking.
  - Session setup on open: UTF-8 encoding, ISO date style, bytea escape mode (for v9+ compatibility), UTC time zone.
  - Prepared statement lifecycle: generated IDs (`qMakePreparedStmtId`), `deallocatePreparedStmt()`.
  - Notification API support: `LISTEN/UNLISTEN`, `QSocketNotifier`, `_q_handleNotification()`.
- **Dependencies:**
  - Qt Core/Sql private APIs (`QSqlResultPrivate`, `QSqlDriverPrivate`, locale tools).
  - PostgreSQL headers (`libpq-fe.h`, `pg_config.h`).
  - Build-time feature gates by `PG_VERSION_NUM` and optional libpq APIs.
- **Integration role:** Backend implementation behind `QSqlDriver` interface for all `QPSQL` runtime behavior.
- **Risks:**
  - Marked `Qt-Security score: critical reason:data-parser`; parses untrusted DB-returned text into Qt types.
  - Forward-only mode can lose results if another query executes on same connection; explicit warning path exists.
  - Dynamic SQL assembly in metadata/table queries uses interpolated identifiers/names; relies on delimiter stripping/quoting discipline.
  - Behavior differences across PostgreSQL protocol versions add compatibility edge cases.
  - Numeric/date/time conversion paths may be locale/format sensitive if server/session settings diverge.
- **Study notes:**
  - Feature support is version-gated (`PreparedQueries`/`PositionalPlaceholders` >= 8.2).
  - `formatValue<forPreparedStatement>` is central for literal formatting and special float handling (`NaN`, `Infinity`).
  - Multi-result-set behavior differs between forward-only and buffered modes.

## FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/psql/qsql_psql_p.h`
- **Purpose:** Private driver class declaration for `QPSQLDriver` (non-public Qt API).
- **Important symbols/configuration:**
  - Explicit warning block: internal header, unstable API.
  - `QPSQLDriver` interface overrides `QSqlDriver` methods (`open/close/createResult/tables/record/...`).
  - `Protocol` enum encodes PostgreSQL version compatibility levels and `UnknownLaterVersion`.
  - Notification slot `_q_handleNotification`.
  - Export macro switching for plugin vs non-plugin builds (`Q_EXPORT_SQLDRIVER_PSQL`).
- **Dependencies:** Qt SQL public API + opaque `PGconn`/`PGresult` forward declarations.
- **Integration role:** Contract between plugin factory/result implementation and Qt SQL framework.
- **Risks:** Private header can change across Qt versions; external consumers should not depend on it.
- **Study notes:** Version enum values are intentionally ordered for feature comparisons in `.cpp` logic.

