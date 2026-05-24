# Research: sources/desktop/qtbase/tests/auto/bic/data/QtCore.6.1.0.linux-gcc-amd64.txt

Source group: `group-014883-d0c622e5e63b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtCore.6.1.0.linux-gcc-amd64.txt`

**Purpose**
- Golden ABI snapshot for `QtCore` 6.1.0 on Linux/GCC/amd64, used by Qt’s BIC (binary compatibility) tests.
- Captures class layout and polymorphic ABI facts: `size`, `align`, inheritance chains, vtables/VTTs, and mangled ABI symbols.

**Important symbols/configuration**
- Filename encodes target baseline: `QtCore.6.1.0.linux-gcc-amd64`.
- Contains ABI-critical records for:
  - STL/libstdc++ types (`std::exception`, `std::type_info`, `std::ios_base`, threading/future classes).
  - libc/pthread/glibc structs (`timespec`, `pthread_*`, `_IO_FILE`, locale/time structs).
  - Core Qt types (`QObject`, `QEvent`, `QIODevice`, `QFile*`, `QThread`, `QAbstractItemModel` family, `QSortFilterProxyModel`, `QVariant`, `QString`, etc.).
- Vtable entry order is explicitly listed (e.g., `_ZTV...`), which is a primary ABI contract for virtual classes.

**Dependencies**
- Strongly tied to toolchain/ABI stack: GCC C++ ABI (Itanium mangling), `libstdc++`, glibc, pthread.
- Reflects QtCore build outputs and meta-object-enabled classes (`metaObject`, `qt_metacast`, `qt_metacall` entries).

**Integration role**
- Serves as reference data for automated compatibility checks in `tests/auto/bic`.
- Test logic likely diffs current generated ABI dump vs this baseline to flag binary-breaking changes in public/protected class ABI.

**Risks**
- Highly environment-sensitive: compiler, stdlib, libc, or ABI flag changes can cause churn without intentional Qt API change.
- Mixing internal/private and public types can produce noisy diffs; reviewers must separate expected platform drift from true Qt ABI breaks.
- Virtual method insertion/reordering and class size/alignment changes are high-impact ABI break vectors.

**Study notes**
- For triage, prioritize diffs in:
  - `size/align/base size` of exported Qt classes.
  - vtable slot order for polymorphic classes (`QObject` lineage, model/view, I/O, threading).
  - inheritance depth changes (especially for widely subclassed types).
- Treat this file as ABI contract data, not behavior/spec documentation.

