# Research: sources/desktop/qtbase/src/sql/kernel/qsqlcachedresult.cpp

Source group: `group-014693-bf80ba630201`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/sql/kernel/qsql.qdoc`
- **Purpose:** QDoc documentation for `QSql` namespace enums used across QtSql.
- **Important symbols/config:** Documents `QSql::Location`, `ParamTypeFlag`, `TableType`, `NumericalPrecisionPolicy`.
- **Dependencies:** Pure docs; maps to declarations in `qtsqlglobal.h` and behavior in query/driver/database classes.
- **Integration role:** Canonical user-facing semantics (navigation sentinels, bind direction flags, table filters, precision policy).
- **Risks:** Doc drift risk if enum behavior changes in code but docs are not updated.
- **Study notes:** Cross-check with `qtsqlglobal.h` for actual numeric values (`HighPrecision` is `0`, low-precision policies are flags).

### `sources/desktop/qtbase/src/sql/kernel/qsqlcachedresult.cpp`
- **Purpose:** Implements `QSqlCachedResult`, a `QSqlResult` helper for drivers that only fetch forward.
- **Important symbols/config:** `initial_cache_size=128`, `QSqlCachedResultPrivate::{cache,rowCacheEnd,colCount,atEnd}`, `gotoNext(...)` contract, `cacheNext()`.
- **Dependencies:** `QSqlResult` base, `QVariant` cache, `QSql::BeforeFirstRow/AfterLastRow`.
- **Integration role:** Lets forward-only backends still support backward navigation by caching rows (unless query itself is forward-only).
- **Risks:** Cache growth can be large for big result sets; forward-only fast path intentionally skips value copy (`idx=-1`) and depends on correct driver implementation.
- **Study notes:** Key flow is `fetch()/fetchNext()/fetchLast()` delegating to `gotoNext` + cache management.

### `sources/desktop/qtbase/src/sql/kernel/qsqlcachedresult_p.h`
- **Purpose:** Private internal declarations for cached SQL result implementation.
- **Important symbols/config:** `QSqlCachedResult` abstract `gotoNext(ValueCache&, int)` and overrides of navigation/data APIs.
- **Dependencies:** Private QtSql internals (`qsqlresult_p.h`), `QList<QVariant>` cache type.
- **Integration role:** Base class for driver-specific result objects needing cache-backed scrolling.
- **Risks:** Private header, source/binary compatibility not guaranteed across Qt versions.
- **Study notes:** `init()/cleanup()/clearValues()` lifecycle is central for driver subclasses.

### `sources/desktop/qtbase/src/sql/kernel/qsqldatabase.cpp`
- **Purpose:** Core implementation of connection registry, driver loading, connection lifecycle, and database-level operations.
- **Important symbols/config:**  
  - Global registry: `QtSqlGlobals` (`connections`, `registeredDrivers`, RW lock).  
  - Plugin loading: `QFactoryLoader` on `"/sqldrivers"`, IID `QSqlDriverFactoryInterface_iid`.  
  - Thread guards: `CHECK_QCOREAPPLICATION*`, thread affinity checks in `database()` and `moveToThread()`.  
  - Default precision policy initialized to `LowPrecisionDouble`.
- **Dependencies:** `QSqlDriver`, `QSqlQuery`, plugin infra, `QCoreApplication`, `QThread`, private null driver.
- **Integration role:** Central hub for creating/retrieving/removing named connections and routing high-level calls to driver methods.
- **Risks:**  
  - Credentials: `setPassword()` stores plaintext in `QSqlDatabasePrivate::pword`.  
  - Misuse of `removeDatabase()` while queries still active can leak resources / invalidate queries.  
  - Cross-thread access rejected; wrong-thread use yields warnings and invalid db objects.
- **Study notes:** Understand copy/value semantics (`QSqlDatabase` is shared handle), registry invalidation behavior, and plugin fallback path to null driver.

### `sources/desktop/qtbase/src/sql/kernel/qsqldatabase.h`
- **Purpose:** Public API for `QSqlDatabase` and SQL driver factory helpers.
- **Important symbols/config:** `QSqlDriverCreatorBase`, templated `QSqlDriverCreator<T>`, default connection name helper, `numericalPrecisionPolicy` property, static connection-management APIs.
- **Dependencies:** QtSql/QtCore types; forward-declared `QThread`.
- **Integration role:** Entry point for application-level DB connection management and metadata/transaction utilities.
- **Risks:** API allows password retrieval/storage (`password()`/`setPassword()`), and `QSqlDatabase` sharing can surprise users if treated like unique ownership.
- **Study notes:** API evolution markers: deprecated `exec()` and transitional `defaultConnection` symbol handling.

### `sources/desktop/qtbase/src/sql/kernel/qsqldriver.cpp`
- **Purpose:** Base implementation for abstract SQL driver behavior and shared SQL string/value utilities.
- **Important symbols/config:**  
  - Feature enums and default no-op transaction/notification behavior.  
  - `sqlStatement(...)` generator (SELECT/WHERE/UPDATE/INSERT/DELETE).  
  - `formatValue(...)` escaping/serialization rules.  
  - Precision policy storage; `connectionName()` accessor (since 6.9).
- **Dependencies:** `QSqlField`, `QSqlRecord`, `QSqlError`, date/time and misc utilities.
- **Integration role:** Defines backend contract; concrete drivers override DB-specific behavior while inheriting common SQL construction helpers.
- **Risks:** SQL construction is dialect-sensitive; default formatting may not match all backend edge cases. Incorrect escaping override in custom drivers can introduce injection/security issues.
- **Study notes:** `prepareIdentifier()` + `isIdentifierEscaped()`/`stripDelimiters()` are key for safe identifier handling.

### `sources/desktop/qtbase/src/sql/kernel/qsqldriver.h`
- **Purpose:** Public abstract interface for DB drivers.
- **Important symbols/config:** `DriverFeature`, `StatementType`, `IdentifierType`, `DbmsType`, virtual methods for open/close/result creation/query support, notification signal.
- **Dependencies:** QObject, QtSql core types.
- **Integration role:** Implemented by built-in plugins and custom drivers; consumed by `QSqlDatabase` and `QSqlResult`/`QSqlQuery`.
- **Risks:** Subclass contract complexity (thread safety for `cancelQuery()`, correctness of feature reporting).
- **Study notes:** Feature flags drive behavior in higher layers (prepared queries, query size, batch ops, notifications, cancellation).

### `sources/desktop/qtbase/src/sql/kernel/qsqldriver_p.h`
- **Purpose:** Private storage for `QSqlDriver`.
- **Important symbols/config:** `connectionName`, `error`, `precisionPolicy`, `dbmsType`, open/openError flags.
- **Dependencies:** `QObjectPrivate`, `QSqlError`, `QSql` enums.
- **Integration role:** Backing state used by `QSqlDriver` public methods and `QSqlDatabasePrivate`.
- **Risks:** Private ABI only; direct use outside Qt internals is brittle.
- **Study notes:** Default precision is `LowPrecisionDouble`.

### `sources/desktop/qtbase/src/sql/kernel/qsqldriverplugin.cpp`
- **Purpose:** Implementation shell for SQL driver plugin base class.
- **Important symbols/config:** Constructor/destructor only; docs describe metadata keys list.
- **Dependencies:** Qt plugin/object system.
- **Integration role:** Enables dynamic SQL driver loading by `QFactoryLoader`.
- **Risks:** Misconfigured plugin metadata keys prevent discovery.
- **Study notes:** Real behavior lives in plugin subclasses’ `create(key)`.

### `sources/desktop/qtbase/src/sql/kernel/qsqldriverplugin.h`
- **Purpose:** Public plugin interface declaration for SQL drivers.
- **Important symbols/config:** `QSqlDriverFactoryInterface_iid`, pure virtual `create(const QString&)`.
- **Dependencies:** `qplugin.h`, `qfactoryinterface.h`.
- **Integration role:** Contract used by plugin loader path in `QSqlDatabasePrivate::init`.
- **Risks:** Case-sensitive keys and incorrect IID/metadata break plugin loading.
- **Study notes:** Keep plugin key naming aligned with `QSqlDatabase::addDatabase(type)` values.

### `sources/desktop/qtbase/src/sql/kernel/qsqlerror.cpp`
- **Purpose:** Implements shared-value SQL error container.
- **Important symbols/config:** `QSqlErrorPrivate` fields (`driverError`, `databaseError`, `errorType`, `errorCode`), `text()` concatenation, debug stream formatter.
- **Dependencies:** `QSharedData`, `QDebug`.
- **Integration role:** Common error type returned by database/query/driver APIs.
- **Risks:** Equality compares only type + native code, not text; callers must not assume full-message equality semantics.
- **Study notes:** `isValid()` means `type != NoError`.

### `sources/desktop/qtbase/src/sql/kernel/qsqlerror.h`
- **Purpose:** Public API for `QSqlError`.
- **Important symbols/config:** `ErrorType` enum, value semantics, `text()/driverText()/databaseText()/nativeErrorCode()`.
- **Dependencies:** Qt shared-data pointer machinery.
- **Integration role:** Error propagation boundary type for QtSql.
- **Risks:** Native code may contain multiple codes separated by `;` for some drivers.
- **Study notes:** Move/copy are cheap due to shared data.

### `sources/desktop/qtbase/src/sql/kernel/qsqlfield.cpp`
- **Purpose:** Implements `QSqlField` metadata + value wrapper for one column.
- **Important symbols/config:** `QSqlFieldPrivate` fields (name, table, default, type, required, len/prec, generated, readOnly, autoValue), `setValue()`/`clear()` read-only guard.
- **Dependencies:** `QVariant`, `QMetaType`, shared-data.
- **Integration role:** Building block for `QSqlRecord`, SQL generation, schema/value transport.
- **Risks:** Type conversions rely on QVariant behavior; silent cast attempts may hide data issues.
- **Study notes:** Since 6.8 many members exposed as properties (`defaultValue`, `metaType`, etc.).

### `sources/desktop/qtbase/src/sql/kernel/qsqlfield.h`
- **Purpose:** Public declaration for `QSqlField`.
- **Important symbols/config:** `RequiredStatus`, property set (value/default/name/table/metaType/generated/readOnly/autoValue/length/precision), deprecated QVariant::Type APIs.
- **Dependencies:** QtCore type system.
- **Integration role:** User-facing and internal representation of column schema/value.
- **Risks:** Legacy deprecated APIs still present; mixed usage can create migration debt.
- **Study notes:** Value stored separately from shared d-pointer (`val` comment indicates planned Qt7 cleanup).

### `sources/desktop/qtbase/src/sql/kernel/qsqlindex.cpp`
- **Purpose:** Implements `QSqlIndex` (index metadata) on top of `QSqlRecord`.
- **Important symbols/config:** Extra members `cursor`, `nm`, `sorts`; `append(field, desc)`, `isDescending()`, `setDescending()`.
- **Dependencies:** Inherits `QSqlRecord`, uses `QSqlField`.
- **Integration role:** Represents primary/secondary index metadata returned by drivers and used in SQL logic.
- **Risks:** `sorts` must stay aligned with field order; manual modifications can desync semantics.
- **Study notes:** Default append order is ascending (`desc=false`).

### `sources/desktop/qtbase/src/sql/kernel/qsqlindex.h`
- **Purpose:** Public API for `QSqlIndex`.
- **Important symbols/config:** Properties `name`, `cursorName`; copy/move support; sort-direction APIs.
- **Dependencies:** `QSqlRecord`, `QSqlField`.
- **Integration role:** Exposed by `QSqlDatabase::primaryIndex()` and related metadata calls.
- **Risks:** No d-pointer yet (commented Qt7 plan), so binary/layout changes are more constrained today.
- **Study notes:** `Q_DECLARE_SHARED` enables implicit sharing patterns.

### `sources/desktop/qtbase/src/sql/kernel/qsqlnulldriver_p.h`
- **Purpose:** Internal fallback null driver/result used when real driver is unavailable.
- **Important symbols/config:** `QSqlNullDriver`, `QSqlNullResult` set `ConnectionError("Driver not loaded")`; all ops no-op/fail.
- **Dependencies:** `QSqlDriver`, `QSqlResult`, `QSqlError`.
- **Integration role:** Safe sentinel preventing crashes while clearly signaling invalid DB usage.
- **Risks:** If callers ignore validity checks, operations silently fail; can mask setup problems in production logs.
- **Study notes:** Used by shared-null patterns in database/query construction paths.

### `sources/desktop/qtbase/src/sql/kernel/qsqlquery.cpp`
- **Purpose:** Implements high-level query execution, navigation, binding, and result handling.
- **Important symbols/config:**  
  - Shared private wrapper (`QSqlQueryPrivate`) around `QSqlResult*`.  
  - Constructors fall back to default connection if db arg invalid.  
  - `exec`, `prepare`, `execBatch`, navigation (`seek/next/previous/first/last`), `finish`, `nextResult`.  
  - Forward-only and positional-binding controls.
- **Dependencies:** `QSqlResult`, `QSqlDriver`, `QSqlDatabase`, null driver/result fallback.
- **Integration role:** Main app-facing query API layered over driver/result abstractions.
- **Risks:**  
  - Requires open connection and driver lifetime; undefined behavior if connection closes while query lives.  
  - Forward-only navigation misuse causes warnings/failures.  
  - Deprecated copy semantics (to be removed in Qt7) can cause subtle prepared/binding behavior issues.
- **Study notes:** For emulated/non-native behaviors, check `QSqlResult` internals; `QSqlQuery` mostly orchestrates state and guards.

### `sources/desktop/qtbase/src/sql/kernel/qsqlquery.h`
- **Purpose:** Public declaration for `QSqlQuery`.
- **Important symbols/config:** Properties `forwardOnly`, `positionalBindingEnabled`, `numericalPrecisionPolicy`; prepared-query binding APIs; move support with copy deprecation/removal gates.
- **Dependencies:** `QSqlDatabase`, QVariant/QString APIs.
- **Integration role:** Central query interface consumed by applications and higher-level models.
- **Risks:** API allows patterns that are driver-dependent (batch mode, placeholder style, forward-only behavior).
- **Study notes:** `QAnyStringView` overload migration (post-6.8) improves string-view efficiency.

### `sources/desktop/qtbase/src/sql/kernel/qsqlrecord.cpp`
- **Purpose:** Implements mutable, implicitly shared record of fields/values.
- **Important symbols/config:** `QSqlRecordPrivate::fields`, case-insensitive `indexOfImpl` with optional `table.field` matching, generated-flag handling.
- **Dependencies:** `QSqlField`, QVariant, QList/shared-data.
- **Integration role:** Common row/schema container across queries, driver metadata, and SQL generation.
- **Risks:** Duplicate field names return first match; `SELECT *` ambiguity propagates to lookups.
- **Study notes:** `keyValues()` builds key-filter records by name matching.

### `sources/desktop/qtbase/src/sql/kernel/qsqlrecord.h`
- **Purpose:** Public API for `QSqlRecord`.
- **Important symbols/config:** value/get/set APIs by index/name, null/generated flags, field list mutation methods, `keyValues`.
- **Dependencies:** `QSqlField` and QtCore containers/types.
- **Integration role:** Interchange type for row values and schema descriptors.
- **Risks:** Name-based APIs are case-insensitive and first-match; callers should disambiguate aliases/table prefixes.
- **Study notes:** Implicit sharing means cheap copies until mutation (`detach()`).

### `sources/desktop/qtbase/src/sql/kernel/qsqlresult.cpp`
- **Purpose:** Core implementation for result-set base class, including placeholder parsing/binding emulation.
- **Important symbols/config:**  
  - `namedToPositionalBinding()` / `positionalToNamedBinding()` with quote-aware scanning.  
  - `exec()` emulation path replaces placeholders using `QSqlDriver::formatValue`.  
  - Binding state: holders/indexes/types/values, `BindingSyntax`, `positionalBindingEnabled`.  
  - `isVariantNull()` special-case null/invalid semantics for several Qt types.
- **Dependencies:** `QSqlDriver`, `QSqlField`, `QSqlRecord`, private driver state, Qt date/time/UUID types.
- **Integration role:** Engine under `QSqlQuery` and driver-specific result subclasses; central to prepared-query compatibility.
- **Risks:**  
  - SQL placeholder parsing is heuristic and dialect-sensitive (not full SQL parser).  
  - Emulated prepare does string substitution; safety depends on correct driver quoting/formatting.
- **Study notes:** PostgreSQL-specific handling (`ignoreBraces`, qmark-notation differences) is a key portability detail.

### `sources/desktop/qtbase/src/sql/kernel/qsqlresult.h`
- **Purpose:** Abstract base interface for database result implementations.
- **Important symbols/config:** navigation/data pure virtuals, prepared/binding API, execution helpers (`execBatch`, `nextResult`), precision/positional-binding controls.
- **Dependencies:** `QSqlDriver`, `QSqlError`, QVariant and private class pattern.
- **Integration role:** Contract implemented by concrete drivers and helper classes (e.g., cached result).
- **Risks:** Subclass implementations must keep internal cursor/activity/error state coherent or `QSqlQuery` behavior breaks.
- **Study notes:** Many methods are `protected`, reinforcing `QSqlQuery` as main public facade.

### `sources/desktop/qtbase/src/sql/kernel/qsqlresult_p.h`
- **Purpose:** Private storage and helpers for `QSqlResult`.
- **Important symbols/config:** `QHolder`, bind maps (`indexes`, `holders`, `values`, `types`), cursor/query state (`idx`, `active`, `isSel`, `forwardOnly`), `positionalBindingEnabled`.
- **Dependencies:** `QPointer<QSqlDriver>`, hash/list containers, private macro for driver private access.
- **Integration role:** Shared machinery for query parsing/binding across result subclasses.
- **Risks:** Private internals; behavior changes here can affect all drivers and emulated prepared queries.
- **Study notes:** `QPointer` to driver guards against dangling QObject pointer after driver deletion.

### `sources/desktop/qtbase/src/sql/kernel/qtsqlglobal.h`
- **Purpose:** Public QtSql global enums/flags namespace.
- **Important symbols/config:** `QSql::Location`, `ParamTypeFlag` + `Q_DECLARE_FLAGS(ParamType)`, `TableType`, `NumericalPrecisionPolicy`.
- **Dependencies:** Qt global macros/config exports.
- **Integration role:** Foundational shared constants used by all QtSql APIs.
- **Risks:** `NumericalPrecisionPolicy` mixes bit-like values with `HighPrecision=0`; consumers must treat it as enum policy, not generic bitmask combination.
- **Study notes:** `AllTables=0xff` intentionally supersets known table type bits.

### `sources/desktop/qtbase/src/sql/kernel/qtsqlglobal_p.h`
- **Purpose:** Private QtSql global internal include wrapper.
- **Important symbols/config:** Includes public global + private config headers; warning banner indicates non-API status.
- **Dependencies:** `qglobal_p.h`, `qtsql-config_p.h`.
- **Integration role:** Internal compilation boundary for QtSql private code.
- **Risks:** Not stable for external use.
- **Study notes:** Mostly structural; little runtime logic.

