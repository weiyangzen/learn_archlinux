# Research: sources/desktop/qtbase/src/plugins/sqldrivers/qt_cmdline.cmake

Source group: `group-014648-995e683fcd1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/sqldrivers/.cmake.conf`
- **Purpose:** Defines the module version used when this subtree is built as a standalone CMake project.
- **Important symbols/config:** `QT_REPO_MODULE_VERSION "6.12.0"`.
- **Dependencies:** Consumed by `CMakeLists.txt` via `include(.cmake.conf)`.
- **Integration role:** Supplies `project(... VERSION ...)` input for standalone plugin builds.
- **Risks:** Version drift if this file is not kept aligned with qtbase/module release metadata.
- **Study notes:** Minimal but critical for packaging/versioned `find_package(Qt6 <version>)` behavior.

### `sources/desktop/qtbase/src/plugins/sqldrivers/.qmake.conf`
- **Purpose:** Makes `sqldrivers` buildable both inside qtbase and as a detached/standalone qmake subtree.
- **Important symbols/config:** `SQLDRV_SRC_TREE`, `QTBASE_SRC_TREE`, `QTBASE_BLD_TREE`, `CONFIG += sqldrivers_standalone`; `_QMAKE_CONF_` rewrite trick.
- **Dependencies:** Relies on qmake functions/macros like `shadowed()`, `section()`, `dirname()`, and includes qtbase root `.qmake.conf`.
- **Integration role:** Restores normal qtbase config resolution when a matching shadow build with `.qmake.cache` exists; otherwise marks standalone mode.
- **Risks:** Path slicing (`-4`) assumes stable directory depth; fragile if tree layout changes.
- **Study notes:** The early `isEmpty(_QMAKE_CONF_): return()` is for pre-scan/spec-loading behavior.

### `sources/desktop/qtbase/src/plugins/sqldrivers/CMakeLists.txt`
- **Purpose:** Top-level build orchestrator for Qt SQL driver plugins.
- **Important symbols/config:**  
  - `QT_PARENT_PROJECT_NAME`, `QT_STANDALONE_PROJECT_NAME` for dual-mode build behavior.  
  - Standalone path: `project(...)`, `find_package(Qt6 ... BuildInternals Core Sql)`, `qt_build_repo_begin/end`.  
  - Feature framework: `qt_feature_module_begin/end`, `include(configure.cmake)`.  
  - Conditional plugin inclusion: `add_subdirectory(...)` for `psql/mysql/odbc/oci/db2/sqlite/ibase/mimer`.
- **Dependencies:** Qt internal CMake APIs, feature flags from `configure.cmake`, per-driver subdirectories.
- **Integration role:** Bridges feature detection to actual plugin target inclusion.
- **Risks:** Missing/misdetected features silently skip subdirs; standalone and in-tree logic divergence is possible.
- **Study notes:** Uses `NO_MODULE` feature-module mode and emits public/private config headers (`qtsqldrivers-config*.h`).

### `sources/desktop/qtbase/src/plugins/sqldrivers/README`
- **Purpose:** License/distribution notice for proprietary-client-backed drivers.
- **Important symbols/config:** Mentions DB2, MySQL, Oracle drivers not shipped in Qt Open Source Editions.
- **Dependencies:** Legal/licensing constraints from third-party client libraries.
- **Integration role:** Documents why some drivers may be build-time available but not distributed in OSS binaries.
- **Risks:** Users may misinterpret missing binaries as build failure rather than licensing policy.
- **Study notes:** Short but important context for packaging and compliance decisions.

### `sources/desktop/qtbase/src/plugins/sqldrivers/configure.cmake`
- **Purpose:** Detects DB client libraries, defines SQL-driver feature flags, and emits configure summary/reporting.
- **Important symbols/config:**  
  - Input knob: `INPUT_sqlite` (`undefined|qt|system`).  
  - Discovery: `qt_find_package(...)` for DB2, MySQL, PostgreSQL, Oracle OCI, ODBC, SQLite3 wrapper, Interbase, Mimer.  
  - Features: `qt_feature("sql-*")`, `qt_feature("system-sqlite" ... SYSTEM_LIBRARY ...)`.  
  - Reporting: summary entries and MinGW+OCI warning.
- **Dependencies:** External client SDKs/libs, Qt feature system, optional vcpkg integration (`VCPKG_PORT`, `VCPKG_ADD_TO_FEATURE`).
- **Integration role:** Produces `QT_FEATURE_sql_*` gates consumed by `CMakeLists.txt` to include driver subdirectories.
- **Risks:**  
  - Environment-dependent detection can change built plugin set unexpectedly.  
  - `sql-odbc` requires `QT_FEATURE_datestring` in addition to ODBC presence.  
  - MinGW + Oracle explicitly warned as likely failing.
- **Study notes:** `system-sqlite` is not autodetected unless conditions are met and option is set; default `sql-sqlite` is enabled via `VCPKG_DEFAULT`.

### `sources/desktop/qtbase/src/plugins/sqldrivers/qt_cmdline.cmake`
- **Purpose:** Declares configure-time command-line options mapped to SQL-driver features.
- **Important symbols/config:**  
  - String options: `mysql_config`, `psql_config`.  
  - Feature toggles: `sql-db2`, `sql-ibase`, `sql-mysql`, `sql-oci`, `sql-odbc`, `sql-psql`, `sql-sqlite`, `sql-mimer`.  
  - Enum mapping: `sqlite` controls `system-sqlite` with mapping `qt->no`, `system->yes`.
- **Dependencies:** Qt command-line option parsing and feature-control mechanism.
- **Integration role:** User-facing switch layer that drives feature state evaluated in `configure.cmake`.
- **Risks:** Confusion between `sql-sqlite` (enable driver) and `system-sqlite` (choose provider).
- **Study notes:** Option names align with configure summary feature keys, easing traceability from CLI to build result.

