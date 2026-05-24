# Research: sources/desktop/qtbase/src/sql/qt_cmdline.cmake

Source group: `group-014685-016294fcbe34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/sql/CMakeLists.txt`

**Purpose**
- Defines and builds the Qt `Sql` module, including core SQL kernel classes and optional SQL model classes.
- Registers SQL driver plugin type support (`PLUGIN_TYPES sqldrivers`).

**Important symbols/configuration**
- `qt_internal_add_module(Sql ...)` is the primary module declaration.
- Core sources include `QSqlDatabase`, `QSqlDriver`, `QSqlQuery`, `QSqlResult`, `QSqlRecord`, `QSqlError`, etc. (via `kernel/*` files).
- Compile hardening/style defines: `QT_NO_CAST_FROM_ASCII`, `QT_NO_FOREACH`, `QT_NO_CONTEXTLESS_CONNECT`, etc.
- `LIBRARIES Qt::CorePrivate`, `PUBLIC_LIBRARIES Qt::Core`, and `PRIVATE_MODULE_INTERFACE Qt::CorePrivate`.
- `NO_PCH_SOURCES "compat/removed_api.cpp"` excludes one compat file from PCH.
- `PRECOMPILED_HEADER "../corelib/global/qt_pch.h"` sets shared PCH.
- Conditional extension:
  - MSVC+i386 adds linker base option `"/BASE:0x62000000"`.
  - `QT_FEATURE_sqlmodel` gates SQL model/view sources (`QSqlTableModel`, `QSqlQueryModel`, relational model/delegate).
- Docs and snippets are added conditionally (`qt_internal_add_docs`, `QT_BUILD_DOC_SNIPPETS`).

**Dependencies**
- Hard dependency on Qt Core (`Qt::Core` and private Core APIs).
- Optional dependency path on item model infrastructure via `QT_FEATURE_sqlmodel`.

**Integration role**
- This is the module assembly point connecting source layout, feature flags, docs, plugin type declaration, and platform-specific linker behavior.

**Risks**
- Reliance on `Qt::CorePrivate` increases private API coupling and upgrade sensitivity.
- Feature-gated model sources can cause unexpected missing classes if `sqlmodel` is off.
- Platform-specific linker base tweak is niche and may be fragile for legacy toolchain/arch combinations.

**Study notes**
- Start from this file to map all SQL module classes and compile-time feature boundaries.
- Cross-check `QT_FEATURE_sqlmodel` origin in `configure.cmake` to understand when model classes exist.

---

## `sources/desktop/qtbase/src/sql/configure.cmake`

**Purpose**
- Declares configurable feature(s) for Qt SQL and contributes them to configure-time summaries.

**Important symbols/configuration**
- `qt_feature("sqlmodel" PUBLIC ...)`:
  - Label: “SQL item models”
  - Purpose: model classes backed by SQL DBs
  - Condition: `QT_FEATURE_itemmodel`
- Summary hooks:
  - `qt_configure_add_summary_section(NAME "Qt Sql")`
  - `qt_configure_add_summary_entry(ARGS "sqlmodel")`
  - `qt_configure_end_summary_section()`

**Dependencies**
- `sqlmodel` is explicitly dependent on global/itemmodel feature availability (`QT_FEATURE_itemmodel`).

**Integration role**
- Feeds configure-time feature resolution that later controls source inclusion in `CMakeLists.txt` (`qt_internal_extend_target(... CONDITION QT_FEATURE_sqlmodel ...)`).

**Risks**
- If `itemmodel` is disabled, SQL model APIs are silently unavailable; downstream code may fail at build time if assuming presence.
- No additional tests/libraries declared here, so validation for this feature depends on broader build/test layers.

**Study notes**
- Track `QT_FEATURE_itemmodel` definition upstream for full enablement matrix.
- Use configure summary output to confirm effective feature state in a build.

---

## `sources/desktop/qtbase/src/sql/qt_cmdline.cmake`

**Purpose**
- Placeholder for module-specific command-line configure options.

**Important symbols/configuration**
- File is currently empty (no command-line options or mappings defined).

**Dependencies**
- None declared in this file.

**Integration role**
- Indicates Qt SQL currently exposes no extra module-specific configure CLI flags here.

**Risks**
- No direct risk from content itself; potential confusion if maintainers expect SQL-specific CLI toggles to exist.

**Study notes**
- If future SQL feature flags require direct user toggles, this is the expected insertion point.

