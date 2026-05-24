# Research: sources/desktop/qtbase/src/sql/doc/src/qsqldatatype-table.qdoc

Source group: `group-014692-2a03bf9c5aca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/sql/doc/src/dontdocument.qdoc`
- **Purpose:** QDoc suppression stub; marks `QTypeInfo` with `\dontdocument` in the SQL doc set.
- **Important symbols/config:** `\dontdocument (QTypeInfo)` only.
- **Dependencies:** QDoc parser behavior for `\dontdocument`; no runtime Qt SQL dependency.
- **Integration role:** Prevents unrelated/global type docs from appearing in this module’s generated output.
- **Risks:** If overused or mis-scoped, can hide useful API docs and make module docs feel incomplete.
- **Study notes:** Treat as doc-build hygiene, not product behavior.

## `sources/desktop/qtbase/src/sql/doc/src/qsqldatatype-table.qdoc`
- **Purpose:** Reference page (`sql-types.html`) mapping DBMS column types to recommended Qt/C++ input/output types.
- **Important symbols/config:** QDoc `\page`, per-DB `\section2`, and large `\table` blocks for DB2, InterBase, MySQL, OCI, ODBC, PostgreSQL, SQLite, Mimer.
- **Dependencies:** Relies on Qt core type vocabulary (`qint*`, `qreal`, `QString`, `QByteArray`, `QDate`, `QTime`, `QDateTime`, `QUuid`) and driver behavior assumptions.
- **Integration role:** Canonical lookup linked from SQL programming docs when converting `QVariant` values and choosing bind types.
- **Risks:** Type advice can age as driver implementations evolve; precision/timezone caveats are easy to miss; some entries are “recommended” not strict DB input legality.
- **Study notes:** Read as interoperability guidance, then verify with the specific driver docs and actual schema constraints.

## `sources/desktop/qtbase/src/sql/doc/src/qt6-changes.qdoc`
- **Purpose:** Migration page (`qtsql-changes-qt6.html`) summarizing Qt 5→6 SQL API changes.
- **Important symbols/config:** Focuses on `QSqlQuery::boundValues()` return-type change (map-style access to ordered list semantics).
- **Dependencies:** Tied to Qt 6 API contract and upgrade docs (`ingroup changes-qt-5-to-6`).
- **Integration role:** Upgrade checkpoint for source-compatibility adjustments in app code using prepared/bound queries.
- **Risks:** Example blocks appear partially redundant/inconsistent, which can confuse exact before/after migration steps.
- **Study notes:** Confirm real current signature and usage directly in `QSqlQuery` class docs when migrating.

## `sources/desktop/qtbase/src/sql/doc/src/qtsql-toc.qdoc`
- **Purpose:** Table-of-contents page (`qtsql-toc.html`) for SQL module topic navigation.
- **Important symbols/config:** QDoc `\list` tree of topic links, including drivers, data types, programming guide, and Qt 5→6 changes.
- **Dependencies:** Link targets must match other page titles/anchors.
- **Integration role:** Navigation hub that improves discoverability of conceptual docs.
- **Risks:** Link text/title drift can silently break doc navigation if pages are renamed.
- **Study notes:** Keep synchronized whenever adding/removing SQL topic pages.

## `sources/desktop/qtbase/src/sql/doc/src/qtsql.qdoc`
- **Purpose:** Main module landing page (`qtsql-index.html`) plus module declaration (`\module QtSql`).
- **Important symbols/config:** `\qtcmakepackage Sql`, `\qtvariable sql`, includes from `module-use.qdocinc`, references to examples, API classes, and attributions list.
- **Dependencies:** Shared include fragments (`module-use.qdocinc`), module metadata consumed by Qt docs tooling, and attribution list generation.
- **Integration role:** Entry point tying build instructions, guides, examples, API reference, licensing, and module-evolution links.
- **Risks:** If metadata or include fragments diverge from build system reality, onboarding/build instructions become misleading.
- **Study notes:** This file defines the module’s public doc contract and naming; update carefully with any packaging/build-system changes.

## `sources/desktop/qtbase/src/sql/doc/src/sql-driver.qdoc`
- **Purpose:** Deep operational guide for SQL driver support, building, configuration, per-driver behavior, and troubleshooting.
- **Important symbols/config:** Driver IDs (`QMYSQL`, `QOCI`, `QODBC`, `QPSQL`, `QDB2`, `QSQLITE`, `QMIMER`, `QIBASE`), many `\target` anchors, connection-option tables, snippet references, and build flags (`qt-cmake`, `FEATURE_system_sqlite`, etc.).
- **Dependencies:** External DB client SDKs/libs, platform toolchains, environment variables, and numerous snippet source files.
- **Integration role:** Core bridge between Qt SQL abstraction and real DB backend setup/deployment; heavily referenced from programming docs.
- **Risks:** High staleness surface (DB versions, SDK packaging, security/TLS options, platform paths); timezone semantics differ by driver and can cause data interpretation bugs.
- **Study notes:** Use this as driver-specific truth, but validate against current DB vendor docs and exact Qt version in use.

## `sources/desktop/qtbase/src/sql/doc/src/sql-programming.qdoc`
- **Purpose:** Multi-page conceptual/tutorial guide: overview, connecting, executing SQL, model classes, table views, and form mapping.
- **Important symbols/config:** QDoc `\group database` plus pages (`sql-programming.html`, `sql-connecting.html`, `sql-sqlstatements.html`, `sql-model.html`, `sql-presenting.html`, `sql-forms.html`), heavy use of code snippets and cross-links.
- **Dependencies:** `QSqlDatabase`, `QSqlQuery`, model/view stack (`QSqlQueryModel`, `QSqlTableModel`, `QSqlRelationalTableModel`, delegates), and snippet files under examples.
- **Integration role:** Primary learning path from low-level query execution to model/view integration and UI data binding.
- **Risks:** Conceptual guidance can hide driver-specific caveats (transactions, forward-only behavior, type conversions, locking); snippet drift can break trust if examples no longer compile/run.
- **Study notes:** Best read sequentially with `sql-driver.qdoc` for backend caveats and `qsqldatatype-table.qdoc` for conversion expectations.

