# Research: sources/desktop/qtbase/tests/auto/bic/data/QtSql.6.2.0.linux-gcc-amd64.txt

Source group: `group-014893-f20daedc3bcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/tests/auto/bic/data/QtSql.6.2.0.linux-gcc-amd64.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/bic/data/QtSql.6.2.0.linux-gcc-amd64.txt)

- **Purpose**
  - ABI snapshot for QtSql on a specific target tuple (`Qt 6.2.0`, `linux`, `gcc`, `amd64`), capturing class sizes, alignment, inheritance, and vtable layouts for binary compatibility checks.

- **Important symbols / configuration**
  - File naming encodes the ABI baseline dimensions: module/version/platform/toolchain/arch.
  - Records include `Class ... size=... align=...`, base class trees, and `Vtable for ...` entries.
  - QtSql-relevant ABI surface is explicitly present near the lower portion: `QSqlDriver`, `QSqlDriverPlugin`, `QSqlResult`, `QSqlQueryModel`, `QSqlTableModel`, `QSqlRelationalTableModel`, `QSqlDatabase`, `QSqlQuery`, `QSqlField`, `QSqlRecord`, `QSqlIndex`, `QSqlError`.
  - Pure-virtual slots (`__cxa_pure_virtual`) in vtables identify required subclass contracts.

- **Dependencies visible in snapshot**
  - Heavy transitive dependence on `QtCore` (`QObject`, `QIODevice`, model/view classes, threading, containers, meta-object system).
  - C++ runtime and STL ABI (`std::exception` hierarchy, `std::filesystem`, threading/futures, iostream internals).
  - glibc/pthread types (`pthread_*`, `timespec`, locale/file structs).

- **Integration role**
  - Acts as golden data consumed by `qtbase/tests/auto/bic` to detect ABI drift in exported/publicly relevant types.
  - Especially important for inheritance-heavy QtSql model classes where vtable order and overridden method set must stay stable across compatible releases.

- **Risks**
  - Baseline is toolchain- and platform-specific; mismatched compiler/libstdc++ versions can create noise.
  - Very broad transitive symbol capture increases churn risk from non-QtSql internals.
  - Any change in class layout/vtable order in public QtSql types is a potential binary break and should be reviewed as compatibility-impacting.

- **Study notes**
  - Prioritize diffing QtSql class blocks first, then inherited Qt model/view bases affecting them.
  - Treat method order in `QSql*` vtables as ABI contract, not just API surface.
  - Ignore incidental pointer-like dump values; focus on structural facts (size/alignment/base/vtable entries).

