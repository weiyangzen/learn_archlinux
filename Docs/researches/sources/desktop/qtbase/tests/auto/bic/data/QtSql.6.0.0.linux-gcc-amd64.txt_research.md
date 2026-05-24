# Research: sources/desktop/qtbase/tests/auto/bic/data/QtSql.6.0.0.linux-gcc-amd64.txt

Source group: `group-014891-a8f044849863`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/bic/data/QtSql.6.0.0.linux-gcc-amd64.txt`

### Purpose
- Static ABI baseline snapshot for QtSql on **Qt 6.0.0 / Linux / GCC / amd64** (from filename).
- Records C++ object layout details: class size/alignment, inheritance graphs, vtables/VTTs, and virtual member slots.
- Used as reference data in Qt’s binary compatibility (`bic`) auto-tests, not as runtime code.

### Important Symbols / Configuration
- SQL-facing ABI-critical types are present with full virtual layouts:
  - `QSqlDriver`, `QSqlResult`, `QSqlDriverPlugin`
  - `QSqlDatabase`, `QSqlQuery`, `QSqlRecord`, `QSqlField`, `QSqlIndex`, `QSqlError`
  - Model stack: `QSqlQueryModel`, `QSqlTableModel`, `QSqlRelationalTableModel`
- File encodes platform/toolchain tuple in name: `6.0.0.linux-gcc-amd64`; this is effectively the compatibility target.
- Vtable slot ordering and class sizes are explicit; these are the highest-sensitivity ABI signals.

### Dependencies
- Heavy transitive dependency footprint appears in dump output:
  - `std` / `__gnu_cxx` / libstdc++ internals
  - glibc / pthread structs
  - broad QtCore types (`QObject`, model/view classes, IO, threading, containers, metaobject system)
- Confirms QtSql ABI is tightly coupled to QtCore ABI surface and C++ runtime ABI.

### Integration Role
- Serves as golden test input in `qtbase/tests/auto/bic/data`.
- BIC tooling compares current build-generated ABI metadata against this baseline to detect incompatible API/ABI drift.

### Risks
- Toolchain/version sensitivity: compiler or libstdc++ drift can create non-functional ABI diffs.
- Architecture sensitivity: baseline valid only for `amd64` target tuple.
- Noise risk: massive inclusion of non-QtSql types can obscure SQL-relevant regressions.
- Maintenance risk: intentional ABI changes require coordinated baseline updates.

### Study Notes
- Prioritize reviewing deltas in:
  - `QSqlDriver` and `QSqlResult` virtual tables (driver/plugin contract).
  - `QSql*Model` inheritance/vtable chains (model/view compatibility).
  - Class size/alignment changes in exported/public SQL classes.
- Treat baseline as generated artifact; edit only when compatibility policy explicitly allows changes.

