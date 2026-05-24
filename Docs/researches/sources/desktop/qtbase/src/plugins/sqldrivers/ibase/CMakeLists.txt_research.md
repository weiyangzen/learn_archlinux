# Research: sources/desktop/qtbase/src/plugins/sqldrivers/ibase/CMakeLists.txt

Source group: `group-014650-31b25f125a36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/ibase/CMakeLists.txt`
- Purpose: Builds the InterBase/Firebird SQL driver plugin (`QIBaseDriverPlugin`) for Qt SQL as `qsqlibase` under `sqldrivers`.
- Important symbols/config: `qt_internal_add_plugin`, `PLUGIN_TYPE sqldrivers`, source set (`main.cpp`, `qsql_ibase.cpp`, `qsql_ibase_p.h`), strict defines (`QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_TO_ASCII`, `QT_NO_CONTEXTLESS_CONNECT`).
- Dependencies: Links against `Interbase::Interbase`, `Qt::Core`, `Qt::CorePrivate`, `Qt::SqlPrivate`.
- Integration role: Registers this driver as a dynamically loadable Qt SQL backend.
- Risks: Build/link is hard-coupled to InterBase client availability and ABI; use of Qt private libs implies internal API coupling across Qt versions.
- Study notes: `qt_internal_force_macos_intel_arch(QIBaseDriverPlugin)` indicates explicit macOS architecture handling worth checking for Apple Silicon packaging behavior.

### FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/ibase/ibase.json`
- Purpose: Plugin metadata key declaration.
- Important symbols/config: `"Keys": ["QIBASE"]` is the lookup token used by Qt’s SQL driver factory.
- Dependencies: Consumed by `Q_PLUGIN_METADATA(... FILE "ibase.json")` in `main.cpp`.
- Integration role: Enables `QSqlDatabase::addDatabase("QIBASE")`-style driver resolution.
- Risks: Key mismatch would make plugin undiscoverable despite successful build.
- Study notes: Keep key spelling/case aligned with create-path checks in plugin code.

### FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/ibase/main.cpp`
- Purpose: Minimal Qt plugin entrypoint that instantiates the actual driver class.
- Important symbols/config: `QIBaseDriverPlugin : QSqlDriverPlugin`, `Q_PLUGIN_METADATA` with SQL driver factory IID, `create(const QString&)` gate on `"QIBASE"_L1`.
- Dependencies: Qt plugin system (`QObject`, MOC), Qt SQL plugin interface, private driver header (`qsql_ibase_p.h`).
- Integration role: Factory bridge between plugin loader and `QIBaseDriver` implementation.
- Risks: Hardcoded key check means metadata and factory key must stay synchronized.
- Study notes: Returns raw pointer ownership to Qt SQL framework; standard plugin lifetime model.

### FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/ibase/qsql_ibase.cpp`
- Purpose: Full InterBase/Firebird driver implementation for connection management, statement execution, type conversion, metadata, transactions, blobs/arrays, and event notifications.
- Important symbols/config: `Q_STATIC_LOGGING_CATEGORY(lcIbase, "qt.sql.ibase")`, `FBVERSION SQL_DIALECT_V6`, fallback defines for older APIs (`SQL_BOOLEAN`, `SQLDA_CURRENT_VERSION`), feature gates (`FB_API_VER >= 40`, `IBASE_INT128_SUPPORTED`).
- Important classes: `QIBaseDriverPrivate`, `QIBaseResult`, `QIBaseResultPrivate`, `QIBaseEventBuffer`; global maps/mutex for event callback routing.
- Data conversion core: `qIBaseTypeName/qIBaseTypeName2`, `toTimeStamp/fromTimeStamp`, TZ-aware conversions for FB 4+, scaled numeric handling with `numericalPrecisionPolicy`, array encode/decode recursion, BLOB segmented read/write.
- Dependencies: Firebird/InterBase C client API (`ibase.h` functions), Qt Core/Sql + private SQL result/driver internals, C runtime allocation and math.
- Integration role: Backend for Qt SQL’s `QSqlDriver`/`QSqlResult`; exposes database capability flags, metadata APIs (`tables`, `record`, `primaryIndex`), SQL literal formatting, notification subscription APIs.
- Risks: Security annotation is `critical` (`data-parser`); extensive manual memory management (`malloc/free`, `new[]/delete[]`) and raw pointer casting increase correctness risk; callback/thread interaction relies on shared map+mutex and queued signal dispatch; dynamic SQL string assembly in metadata queries can be sensitive to identifier quoting assumptions.
- Risks: Numeric scaling and legacy API compatibility paths are complex and can produce precision/rounding edge cases, especially with `INT128` and policy conversions.
- Study notes: Transaction model supports both driver-level and per-result local transactions; FB4 timezone mapping initializes once via `RDB$TIME_ZONES`; event notifications resubscribe after each callback and track subscription state transitions (`Starting`→`Subscribed`).

### FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/ibase/qsql_ibase_p.h`
- Purpose: Private header declaring exported `QIBaseDriver` class interface and plugin visibility macros.
- Important symbols/config: `Q_EXPORT_SQLDRIVER_IBASE`, `static_assert(FB_API_VER >= 20)` (requires Firebird client API 2.0+), warning banner marking non-public API.
- Dependencies: `QtSql/qsqldriver.h`, `ibase.h`, Qt object system (`Q_OBJECT`, slots).
- Integration role: Contract between plugin entrypoint and implementation file; defines override surface for Qt SQL driver behavior (open/close, transaction, metadata, notifications, escaping, handle access).
- Risks: Explicitly private/internal API; high change risk across Qt versions.
- Study notes: Notification handling is part of driver contract (`subscribeToNotification`, `unsubscribeFromNotification`, `qHandleEventNotification` slot), not an external helper.

