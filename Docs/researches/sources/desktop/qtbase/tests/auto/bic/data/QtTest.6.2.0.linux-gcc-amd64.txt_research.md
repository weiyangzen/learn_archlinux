# Research: sources/desktop/qtbase/tests/auto/bic/data/QtTest.6.2.0.linux-gcc-amd64.txt

Source group: `group-014896-debc52ee5406`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtTest.6.2.0.linux-gcc-amd64.txt`

### Purpose
This is an ABI baseline snapshot for the QtTest module on **Qt 6.2.0 / Linux / GCC / amd64** (encoded in filename).  
It records C++ type layout and polymorphic ABI facts (class size/alignment, inheritance, vtables/VTT), used to detect binary compatibility regressions across builds/releases.

### Important symbols / configuration signals
- **Configuration encoded by path/name**: `QtTest.6.2.0.linux-gcc-amd64` fixes Qt version + compiler family + OS + architecture.
- **ABI facts captured**:
  - `Class ... size=... align=...` for data layout stability.
  - Base-class chains and `primary-for` relationships (inheritance ABI).
  - `Vtable for ...` entries and virtual slot ordering.
  - `VTT` / construction vtables for multiple-inheritance stream classes.
- **High-impact Qt types present** (examples): `QObject`, `QCoreApplication`, `QAbstractItemModel` family, `QIODevice`/`QFile` family, threading types (`QThread`, `QThreadPool`), animation/model/proxy classes, plus `QSignalSpy`/`QTestEventLoop`.
- **Toolchain/runtime types also included**: many `std::*`, `__gnu_cxx::*`, pthread/glibc structs, showing this snapshot is sensitive to libstdc++/libc ABI details.

### Dependencies
- QtCore/QtTest exported C++ symbols.
- GCC/libstdc++ ABI (names like `std::__cxx11::...`, `__gnu_cxx::...`).
- glibc/pthread data structures.
- 64-bit SysV ABI assumptions (pointer sizes, alignment rules).

### Integration role in repository
- Serves as **golden reference data** under `tests/auto/bic/data`.
- Consumed by Qt’s BIC (binary compatibility) test tooling to compare current build ABI against this reference.
- A change in this file usually means intentional ABI evolution, toolchain/environment drift, or an ABI break needing review.

### Risks
- **Environment brittleness**: regenerating with different compiler/libstdc++/glibc can cause large diffs unrelated to Qt source changes.
- **False positives/noise**: auto-generated dumps are huge; benign upstream runtime ABI shifts can mask real Qt ABI regressions.
- **Review difficulty**: volume and mangled/runtime symbols make manual auditing hard without filtering.
- **Version skew risk**: mixing baselines from different Qt/toolchain targets can invalidate BIC checks.

### Study notes
- Prioritize diffs in:
  - Qt public classes’ `size/align`,
  - virtual method order in vtables,
  - inheritance graph changes.
- Treat `std`/glibc structural churn as secondary unless it affects exported Qt-facing ABI checks.
- When investigating a diff, first confirm build tuple matches filename tuple (`Qt version + OS + compiler + arch`) before concluding ABI regression.

