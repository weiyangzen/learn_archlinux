# Research: sources/desktop/qtbase/src/plugins/sqldrivers/mimer/qsql_mimer.cpp

Source group: `group-014651-6e3a834a10d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/mimer/CMakeLists.txt`
- **Purpose**: Defines the Qt SQL driver plugin target for Mimer (`qsqlmimer`).
- **Important symbols/config**:
  - `qt_internal_add_plugin(QMimerSQLDriverPlugin)`
  - `PLUGIN_TYPE sqldrivers`, `OUTPUT_NAME qsqlmimer`
  - Compile defines harden QString/connect usage: `QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_TO_ASCII`, `QT_NO_CONTEXTLESS_CONNECT`.
- **Dependencies**:
  - External: `MimerSQL::MimerSQL`
  - Qt: `Qt::Core`, `Qt::SqlPrivate`
- **Integration role**: Registers/builds the loadable SQL driver backend used by `QSqlDatabase` via Qt plugin system.
- **Risks**: Uses private Qt SQL API (`Qt::SqlPrivate`), so tighter coupling to Qt internals/version changes.
- **Study notes**: `mimer.json` is listed as ignored in generated conversion notes, but still required at runtime by plugin metadata.

## FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/mimer/README`
- **Purpose**: Build prerequisite note.
- **Important symbols/config**: Requires `mimerapi.h` and Mimer dev libs to compile.
- **Dependencies**: Mimer SQL SDK installation.
- **Integration role**: Documents how this plugin is optional/external compared with built-in Qt modules.
- **Risks**: Build failures are expected if SDK headers/libs are missing.
- **Study notes**: Confirms `qsql_mimer.h` directly includes `mimerapi.h`, so no abstraction layer for SDK detection.

## FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/mimer/main.cpp`
- **Purpose**: Plugin entry point/factory.
- **Important symbols/config**:
  - `QMimerSQLDriverPlugin : QSqlDriverPlugin`
  - `Q_PLUGIN_METADATA(... FILE "mimer.json")`
  - `create()` returns `QMimerSQLDriver` only when key is `"QMIMER"`.
- **Dependencies**: Qt plugin system + `qsql_mimer.h`.
- **Integration role**: Bridges Qt SQL driver factory interface to concrete Mimer driver instantiation.
- **Risks**: Driver key mismatch (`QMIMER`) would make plugin undiscoverable by name.
- **Study notes**: Uses `Qt::StringLiterals` and `_L1` for efficient key comparison.

## FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/mimer/mimer.json`
- **Purpose**: Declares plugin key(s) for discovery.
- **Important symbols/config**: `"Keys": ["QMIMER"]`.
- **Dependencies**: Consumed by `Q_PLUGIN_METADATA` in `main.cpp`.
- **Integration role**: Enables `QSqlDatabase::addDatabase("QMIMER")`.
- **Risks**: Any rename must stay synchronized with `create()` key check.
- **Study notes**: Single-key plugin, no aliases.

## FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/mimer/qsql_mimer.cpp`
- **Purpose**: Core Mimer SQL driver/result implementation (connection, execution, metadata, type mapping, transactions, LOB I/O).
- **Important symbols/config**:
  - Classes: `QMimerSQLDriver`, `QMimerSQLResult`, plus private companions.
  - Error funnel: `qMakeError(...)` maps Mimer errors into `QSqlError`.
  - Type mapping helpers:
    - `mimerMapColumnTypes(int32_t)` (internal category enum)
    - `qDecodeMSQLType(int32_t)` (to `QMetaType`)
    - `qLookupMimDataType(QStringView)` (schema type text → Mimer constant)
  - LOB chunk constants:
    - set: `lobChunkMaxSizeSet=1048500`
    - fetch: `lobChunkMaxSizeFetch=65536`
  - Feature flags in `hasFeature()` define Qt SQL behavior contract.
- **Dependencies**:
  - External C API: `mimerapi.h` functions (`MimerBeginSession8`, `MimerExecute`, `MimerGetLob`, etc.).
  - Qt SQL private internals: `qsqlresult_p.h`, `qsqldriver_p.h`.
  - QtCore/QtSql value/time/locale utilities.
- **Integration role**:
  - Runtime adapter between Qt’s generic SQL API and Mimer’s session/statement API.
  - Handles query prepare/exec, bound params (including batch), cursor navigation, metadata reflection (`tables`, `record`, `primaryIndex`), transactions.
- **Risks**:
  - **Security surface**: marked `Qt-Security score:critical reason:data-parser`; parses/decodes many DB-returned types and large LOB streams.
  - Raw SQL string concatenation in metadata queries (`record`, `primaryIndex`) may be sensitive to identifier quoting edge cases.
  - Subtle correctness risk in `record()`: `field.setRequired(t.value(3).toBool())` appears to use precision column, not `required` column (query column 2).
  - Batch path assumes `values.first()` exists; empty batch inputs could be fragile if callers violate expected shape.
  - LOB/string chunking logic is complex; UTF-8 split handling for CLOB writes is manual and error-prone.
- **Study notes**:
  - Prepared statement fallback: if prepare fails with `MIMER_STATEMENT_CANNOT_BE_PREPARED`, code executes directly.
  - `MIMER_SEQUENCE_ERROR` is used to detect SELECT-like flows and then open cursor.
  - Named placeholders intentionally disabled despite backend support due to Qt-side SQL parsing limitations (comment in `hasFeature`).

## FILE: `sources/desktop/qtbase/src/plugins/sqldrivers/mimer/qsql_mimer.h`
- **Purpose**: Public driver class declaration for plugin export.
- **Important symbols/config**:
  - `QMimerSQLDriver : QSqlDriver` overrides core virtuals (`open/close/createResult/tables/record/primaryIndex/transactions/...`).
  - Export macro toggles for plugin vs shared symbol use: `Q_EXPORT_SQLDRIVER_MIMER`.
  - Includes `<mimerapi.h>` in public header.
- **Dependencies**:
  - QtSql base types (`QSqlDriver`, `QSqlResult`, `QSqlIndex`, `QSqlRecord`).
  - Mimer SDK types (`MimerSession`).
- **Integration role**: Interface contract consumed by plugin factory (`main.cpp`) and implemented in `qsql_mimer.cpp`.
- **Risks**: Public header directly exposes third-party SDK dependency, increasing compile-time coupling.
- **Study notes**: `friend class QMimerSQLResultPrivate` indicates tight driver/result private-state coupling for session handle access.

