# Research: sources/desktop/qtbase/src/plugins/sqldrivers/oci/CMakeLists.txt

Source group: `group-014653-2d56cbd5ea2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/sqldrivers/oci/CMakeLists.txt`
- **Purpose:** Builds the Oracle SQL driver plugin as `qsqloci` (`QOCIDriverPlugin`) under Qt SQL driver plugins.
- **Important symbols/config:**
  - `qt_internal_add_plugin(QOCIDriverPlugin ...)`
  - `PLUGIN_TYPE sqldrivers`, `OUTPUT_NAME qsqloci`
  - Defines `QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_TO_ASCII` (stricter string conversions).
  - Links `Oracle::OCI`, `Qt::Core`, `Qt::CorePrivate`, `Qt::SqlPrivate`.
  - `qt_internal_force_macos_intel_arch(QOCIDriverPlugin)` for macOS arch constraint.
- **Dependencies:** Oracle OCI SDK and Qt internal/private SQL/Core APIs.
- **Integration role:** Registers build artifact consumed by Qt plugin loader for `QOCI` driver key.
- **Risks:** Uses private Qt libs (`CorePrivate`, `SqlPrivate`) so ABI/internal API coupling is high across Qt versions.
- **Study notes:** Confirm where `Oracle::OCI` target is defined in parent build; this file assumes discovery is already handled.

### `sources/desktop/qtbase/src/plugins/sqldrivers/oci/README`
- **Purpose:** Minimal build prerequisite note.
- **Important symbols/config:** Requires Oracle development headers/libs; points to Qt SQL driver plugin docs (`sql-driver.html`).
- **Dependencies:** Oracle client SDK install.
- **Integration role:** Human-facing setup hint for enabling this plugin.
- **Risks:** No version/platform specifics; easy to misconfigure include/lib paths.
- **Study notes:** Cross-check with Qt SQL docs for platform-specific OCI setup and runtime client requirements.

### `sources/desktop/qtbase/src/plugins/sqldrivers/oci/main.cpp`
- **Purpose:** Qt plugin entrypoint/factory for OCI SQL driver.
- **Important symbols/config:**
  - `QOCIDriverPlugin : QSqlDriverPlugin`
  - `Q_PLUGIN_METADATA(... FILE "oci.json")`
  - `create(const QString &name)` returns `QOCIDriver` only for `"QOCI"`.
- **Dependencies:** `QSqlDriverPlugin`, `qsql_oci_p.h`, plugin metadata JSON.
- **Integration role:** Bridge between Qt plugin discovery and concrete `QOCIDriver` creation.
- **Risks:** Returns raw pointer ownership to Qt SQL framework (expected pattern); key matching is exact.
- **Study notes:** `using namespace Qt::StringLiterals` enables `_L1` literal for cheap key compare.

### `sources/desktop/qtbase/src/plugins/sqldrivers/oci/oci.json`
- **Purpose:** Plugin key manifest.
- **Important symbols/config:** `"Keys": ["QOCI"]`.
- **Dependencies:** Consumed by Qt plugin system + `Q_PLUGIN_METADATA`.
- **Integration role:** Declares connection driver name applications use in `QSqlDatabase::addDatabase("QOCI")`.
- **Risks:** Key mismatch would make plugin undiscoverable by expected driver name.
- **Study notes:** Keep in sync with `main.cpp` string check.

### `sources/desktop/qtbase/src/plugins/sqldrivers/oci/qsql_oci.cpp`
- **Purpose:** Full Oracle OCI-backed implementation of Qt SQL driver/result behavior (`QOCIDriver`, `QOCIResult`), including connection/session lifecycle, binding, fetch, metadata, transactions, batch execution, and type conversion.
- **Important symbols/config:**
  - Compile/runtime knobs:
    - `QOCI_DYNAMIC_CHUNK_SIZE`, `QOCI_PREFETCH_MEM`
    - `QOCI_THREADED` (enables OCI threaded mode; comment warns race risk)
    - UTF-16 charset constants (`QOCIEncoding`, `qOraCharset`, `qOraCharsetForm`).
  - Core classes:
    - `QOCIDriverPrivate`: OCI handles (`OCIEnv`, `OCISvcCtx`, `OCIServer`, `OCISession`, `OCITrans`, `OCIError`), auth/prefetch/server version/user state.
    - `QOCIResultPrivate`: statement handle, bind/out-value machinery, charset setting, prefetch attrs.
    - `QOCICols`: column define metadata, piecewise/LOB reads, row materialization.
    - `QOCIDateTime`, `QOCIRowId` wrappers for OCI descriptors.
  - Key routines:
    - `QOCIDriver::open/close`, `begin/commit/rollbackTransaction`
    - `QOCIResult::prepare/exec/gotoNext/execBatch`
    - Type conversion helpers `qDecodeOCIType`, `qMakeOCINumber`, `qMakeLongLong`, LOB reader `qReadLob`.
    - Metadata APIs: `tables`, `record`, `primaryIndex`, `maximumIdentifierLength`.
    - Option parser: `OCI_ATTR_PREFETCH_ROWS`, `OCI_ATTR_PREFETCH_MEMORY`, `OCI_AUTH_MODE`.
- **Dependencies:**
  - Oracle OCI C API (`oci.h`) and runtime client.
  - Qt SQL internals (`QSqlCachedResultPrivate`, `QSqlDriverPrivate`), Qt Core types, optional `QRegularExpression` and `QTimeZone`.
- **Integration role:** Implements the `QOCI` backend behind Qt’s generic SQL abstractions (`QSqlDriver`/`QSqlResult`) and plugin interface.
- **Risks:**
  - **Threading:** `QOCI_THREADED` is enabled despite in-file warning about untested cross-thread query use/races.
  - **Memory/lifetime complexity:** extensive manual OCI descriptor/handle allocation/free and temporary storage for binds/out params.
  - **Type/encoding edge cases:** heavy UTF-16 and OCI charset handling; subtle bugs possible on mixed charset servers.
  - **Precision semantics:** NUMBER mapping varies by `NumericalPrecisionPolicy`; downstream behavior can change silently.
  - **Error-path coverage:** many OCI calls log warnings; some fallback/ignore behavior (e.g., `OCI_SUCCESS_WITH_INFO`, truncation) may hide issues.
- **Study notes:**
  - Trace execution path in order: `open` -> `createResult` -> `prepare/exec` -> `gotoNext`.
  - Focus review on `bindValue`, `execBatch`, `readPiecewise`, `readLOBs` for correctness and ownership.
  - Compare metadata SQL (`all_tables`, `all_synonyms`, `all_views`) with privilege-limited Oracle users.

### `sources/desktop/qtbase/src/plugins/sqldrivers/oci/qsql_oci_p.h`
- **Purpose:** Private header declaring OCI Qt driver/result classes and interfaces.
- **Important symbols/config:**
  - `QOCIDriver` subclass of `QSqlDriver` with overrides for connection, metadata, SQL formatting, transactions.
  - `QOCIResult` subclass of `QSqlCachedResult` with prepare/exec/fetch/batch overrides.
  - Forward declarations of `OCIEnv`, `OCISvcCtx`, private classes; `Q_EXPORT_SQLDRIVER_OCI` export macro.
  - Warning block explicitly marks file as non-public API.
- **Dependencies:** QtSql public + private headers; OCI types are opaque forward decls here.
- **Integration role:** Contract between plugin factory and implementation units (`main.cpp`, `qsql_oci.cpp`).
- **Risks:** Private API status means instability across Qt releases; external consumers should not depend on this header.
- **Study notes:** Good map of driver surface area before deep dive into `.cpp` implementation.

