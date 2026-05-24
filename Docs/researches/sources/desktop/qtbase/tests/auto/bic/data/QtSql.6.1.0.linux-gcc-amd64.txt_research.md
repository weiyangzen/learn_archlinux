# Research: sources/desktop/qtbase/tests/auto/bic/data/QtSql.6.1.0.linux-gcc-amd64.txt

Source group: `group-014892-90cf4ae4392c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/bic/data/QtSql.6.1.0.linux-gcc-amd64.txt`

**Purpose**
- ABI snapshot/baseline for `QtSql` on **Qt 6.1.0 + Linux + GCC + amd64**.
- Captures class layouts (`size`, `align`, inheritance), vtables, VTTs, and key virtual symbol surfaces used by binary compatibility checks in `qtbase/tests/auto/bic`.

**Important symbols / configuration**
- Filename encodes platform/toolchain target: `QtSql.6.1.0.linux-gcc-amd64`.
- Strong focus on exported Qt SQL types and model stack:
  - `QSqlDriver`, `QSqlDriverPlugin`, `QSqlResult` (many pure virtual slots), `QSqlDatabase`, `QSqlQuery`, `QSqlError`, `QSqlField`, `QSqlRecord`, `QSqlIndex`.
  - Model classes and vtables: `QSqlQueryModel`, `QSqlTableModel`, `QSqlRelationalTableModel` (override-heavy virtual APIs).
- Also records transitive ABI surfaces from QtCore and STL/runtime (`QObject`, `QAbstractItemModel`, `QIODevice`, `std::*`, pthread/glibc structs), since they affect layout and virtual inheritance.

**Dependencies**
- Depends on compiler ABI and standard library ABI (GCC/libstdc++, Itanium C++ ABI conventions).
- Pulls in QtCore object/model/event/type system and system libc/pthread structures.
- Not source logic; this is generated structural metadata consumed by ABI/BIC tests.

**Integration role**
- Serves as “golden data” for automated compatibility regression detection.
- Test tooling compares current build metadata against this baseline to flag ABI breaks (size/align changes, vtable order changes, inheritance shifts, added/removed virtuals).

**Risks**
- High sensitivity to toolchain/version drift (GCC/libstdc++ changes can alter non-Qt symbols and produce noise).
- Architecture- and config-specific; using wrong baseline file can create false positives/negatives.
- Large transitive symbol surface increases churn risk even for unrelated internals.

**Study notes**
- Prioritize SQL-facing polymorphic classes (`QSqlDriver`, `QSqlResult`, SQL models) when evaluating compatibility impact.
- Treat vtable slot ordering and object layout as critical ABI contract points.
- Separate Qt-owned ABI changes from environment-induced churn (STL/glibc/runtime entries).

