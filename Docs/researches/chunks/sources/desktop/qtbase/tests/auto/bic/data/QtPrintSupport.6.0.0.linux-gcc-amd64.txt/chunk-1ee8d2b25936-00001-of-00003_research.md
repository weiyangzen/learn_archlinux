## `sources/desktop/qtbase/tests/auto/bic/data/QtPrintSupport.6.0.0.linux-gcc-amd64.txt` (chunk 1/3)

**Purpose**
- ABI baseline dump for Qt 6.0.0 (`linux-gcc-amd64`) used by Qt’s BIC test suite.
- Records class layout facts (size/alignment), inheritance graphs, vtables/VTTs, and thunk entries for later compatibility comparison.

**Important symbols/configuration in this chunk**
- File naming encodes the ABI target: `QtPrintSupport`, version `6.0.0`, platform/compiler `linux-gcc-amd64`.
- Output format is compiler ABI-introspection style (`Class ... size=...`, `Vtable for ...`, `VTT for ...`).
- High-signal Qt ABI points shown here include:
  - Core object model: `QObject`, `QMetaObject`, `QCoreApplication`, `QGuiApplication`, `QEvent` hierarchy.
  - Model/view ABI surfaces: `QAbstractItemModel`, `QAbstractProxyModel`, `QSortFilterProxyModel`, `QStringListModel`, etc.
  - IO/process/threading: `QIODevice`, `QFileDevice`, `QFile`, `QProcess`, `QThread`, `QThreadPool`, `QFutureWatcherBase`.
  - Paint/GUI: `QPaintDevice`, `QImage`, `QPixmap`, `QWindow`, `QPaintDeviceWindow`, `QPainter`, `QPaintEngine`.
  - Print-related anchor in this chunk: `QPagedPaintDevice`, `QPdfWriter` (notably multiple inheritance + vtable thunks).

**Dependencies visible**
- Heavy C++ runtime surface: `std::*`, `__gnu_cxx::*`, `__cxxabiv1::*` (exceptions, RTTI, containers, threading, futures).
- glibc/pthread structs: `pthread_*`, `timespec`, `timeval`, etc.
- Broad Qt module reach: `QtCore`, `QtGui`, accessibility, OpenGL/context classes, plus print pipeline types.

**Integration role**
- Serves as a golden ABI snapshot consumed by automated BIC checks; tool/test compares current build dumps against this reference.
- Detects incompatible changes such as altered object size, vtable slot order, inheritance shape, or virtual method surface.

**Risks / caveats**
- Strongly toolchain/platform-coupled; changing GCC/libstdc++ or dump tooling can create noisy diffs unrelated to Qt source intent.
- Large transitive symbol set (especially `std::*`) can obscure truly relevant QtPrintSupport regressions.
- Multiple-inheritance thunk sections (`QWindow`, `QPaintDeviceWindow`, `QPdfWriter`) are fragile ABI hotspots.
- This is a partial chunk; file ends mid-record (`QPicture`), so complete module-specific conclusions require chunks 2/3 and 3/3.

**Study notes**
- Prioritize Qt-owned classes with virtuals and exported API over STL internals when triaging ABI diffs.
- For print compatibility, track `QPagedPaintDevice`/`QPdfWriter` layout and vtable entries first.
- Treat size/alignment changes and vtable slot movement as high-severity ABI signals; method body changes are not represented here.
