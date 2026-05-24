# Research: sources/desktop/qtbase/src/plugins/sqldrivers/mysql/CMakeLists.txt

Source group: `group-014652-8f72843cc0d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/mysql/CMakeLists.txt`
- **Purpose:** Builds the `QMYSQLDriverPlugin` Qt SQL driver plugin (`qsqlmysql`) under `sqldrivers`.
- **Important symbols/config:** `qt_internal_add_plugin`, plugin sources (`main.cpp`, `qsql_mysql.cpp`, `qsql_mysql_p.h`), strict Qt defines (`QT_NO_CAST_*`, `QT_NO_CONTEXTLESS_CONNECT`), `qt_internal_force_macos_intel_arch`.
- **Dependencies:** Links against `MySQL::MySQL`, `Qt::Core`, `Qt::CorePrivate`, `Qt::SqlPrivate`.
- **Integration role:** Declares this as a loadable SQL backend plugin for Qt’s driver factory system.
- **Risks/study notes:** Build will fail without MySQL dev package/CMake target; use of private Qt libs means tighter coupling to Qt internals/versioning.

### FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/mysql/README`
- **Purpose:** Minimal build prerequisite note.
- **Important symbols/config:** Requires MySQL headers/libraries installed before compiling.
- **Dependencies:** External MySQL client development files.
- **Integration role:** Points maintainers to Qt SQL driver plugin docs (`sql-driver.html`).
- **Risks/study notes:** No troubleshooting/version matrix here; real compatibility details are in code and broader Qt SQL docs.

### FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/mysql/main.cpp`
- **Purpose:** Plugin entry point that exposes driver factory behavior to Qt.
- **Important symbols/config:** `QMYSQLDriverPlugin` (`QSqlDriverPlugin` subclass), `Q_PLUGIN_METADATA` with IID and `mysql.json`, `create()` accepts `"QMYSQL"` and `"QMARIADB"`.
- **Dependencies:** `QSqlDriverPlugin` API and private MySQL driver header (`qsql_mysql_p.h`).
- **Integration role:** Bridges Qt plugin loader to concrete `QMYSQLDriver` instances.
- **Risks/study notes:** Returns raw pointer ownership to Qt plugin/SQL framework; string key matching must stay consistent with `mysql.json`.

### FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/mysql/mysql.json`
- **Purpose:** Declares driver keys advertised by the plugin.
- **Important symbols/config:** `"Keys": ["QMYSQL", "QMARIADB"]`.
- **Dependencies:** Consumed by Qt plugin metadata system.
- **Integration role:** Must align with `create()` dispatch in `main.cpp`.
- **Risks/study notes:** Key mismatch would make driver undiscoverable under expected names.

### FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/mysql/qsql_mysql.cpp`
- **Purpose:** Full MySQL/MariaDB Qt SQL driver implementation (`QMYSQLDriver` + `QMYSQLResult`) over MySQL C API.
- **Important symbols/config:**  
- `QMYSQLDriverPrivate` holds `MYSQL*`, db name, prepared-query support flag.  
- `QMYSQLResultPrivate` manages result metadata/buffers and prepared statement bind state.  
- Type conversion helpers (`qDecodeMYSQLType`, date/time parsing, bitfield decode).  
- Prepared statement path (`prepare`, `exec`, bind input/output, blob rebinding).  
- Connection options parser maps Qt `connOpts` string to `mysql_options`.  
- Charset setup prefers `utf8mb4`, fallback `utf8`; transaction methods issue SQL statements.  
- **Dependencies:** MySQL client C API (`mysql.h` functions/types), Qt Core/Sql including private headers (`qsqldriver_p.h`, `qsqlresult_p.h`), Qt meta/object and type system.
- **Integration role:** Core runtime behavior for Qt `QSqlDatabase` when `QMYSQL`/`QMARIADB` is selected; handles connection lifecycle, query execution, metadata, and value formatting.
- **Risks:** Manual memory and pointer-heavy buffer management increases lifetime/cleanup bug risk; static global connection/init counters are not obviously synchronized; SQL built with string concatenation in schema queries (`tables`, parts of `record`) depends on escaping choices; version-conditional code paths for MySQL/MariaDB can diverge subtly; `setUtcTimeZone()` condition appears suspicious (`execute` guarded by failed `prepare`).
- **Study notes:** Focus on dual execution modes (prepared vs non-prepared), cleanup paths (`cleanup`, `nextResult`), option parsing semantics, and MySQL version guards (`MYSQL_VERSION_ID`, MariaDB macros).

### FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/mysql/qsql_mysql_p.h`
- **Purpose:** Private header declaring `QMYSQLDriver` class interface for this plugin.
- **Important symbols/config:** `QMYSQLDriver` inherits `QSqlDriver`; overrides feature detection, open/close, result creation, schema metadata methods, transaction methods, identifier escaping, and value formatting; `Q_EXPORT_SQLDRIVER_MYSQL` export macro switches for plugin/non-plugin builds.
- **Dependencies:** Qt SQL driver abstractions and MySQL C API type `MYSQL`.
- **Integration role:** Contract between plugin entry point and implementation source; not public Qt API (explicit warning in file).
- **Risks/study notes:** Private-header status means ABI/API can change between Qt versions; callers should treat this as internal implementation detail only.

