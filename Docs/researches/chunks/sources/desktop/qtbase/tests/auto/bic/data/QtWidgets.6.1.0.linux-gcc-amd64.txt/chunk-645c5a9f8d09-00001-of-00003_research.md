## Chunk Notes: `sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.1.0.linux-gcc-amd64.txt` (chunk 1/3)

### Purpose
This chunk is an ABI baseline snapshot, not executable source. It records class layout and virtual table metadata for a Linux GCC AMD64 build labeled `QtWidgets.6.1.0`, used for binary compatibility checking.

### Important symbols / configuration signals
- Repeating record format:
  - `Class <name>` with `size`, `align`, `base size`, inheritance chain.
  - `Vtable for <name>` with slot order and symbol names.
  - `VTT` / construction vtable entries for multiple inheritance cases.
- Toolchain/platform coupling is explicit in the filename and symbol style:
  - `linux-gcc-amd64`
  - libstdc++ internal names (`std::__...`, `__gnu_cxx::__...`)
  - glibc/pthread structs (`__pthread_mutex_s`, `timespec`, etc.).
- Major Qt ABI surfaces visible in this chunk:
  - Core object model: `QObject`, `QMetaObject`, signals/meta-call slots.
  - Event hierarchy: `QEvent` → input/pointer/mouse/key/touch subclasses.
  - Model/view stack: `QAbstractItemModel`, proxy models, list/table models.
  - IO/process/file classes: `QIODevice`, `QFile*`, `QProcess`.
  - Threading/concurrency: `QThread`, `QThreadPool`, futures, mutexes.
  - GUI/paint stack: `QPaintDevice`, `QWindow`, `QImage`, `QPixmap`, `QPainter`, `QPdfWriter`.
  - Accessibility interfaces/events (`QAccessible*`).

### Dependencies
- C++ runtime ABI (libstdc++) and glibc ABI are embedded in the dump.
- QtWidgets baseline transitively includes many `QtCore` and `QtGui` types, so compatibility checks span module boundaries in practice.
- Multiple inheritance-sensitive classes (`QWindow`, `QPaintDeviceWindow`, `QPdfWriter`) depend on stable vtable/VTT layout.

### Integration role
This file is test data for Qt’s BIC (binary incompatible change) auto-tests. The test suite compares current generated ABI metadata against this baseline to detect binary breaks across releases.

### Risks
- Highly brittle to compiler/stdlib/platform drift; regenerating with different GCC/libstdc++ can cause noisy diffs unrelated to API intent.
- Any change in class size, alignment, inheritance, or virtual method order can break ABI and should be treated as high impact.
- Because this is chunked (1/3), interpretation is partial; complete judgments need the remaining chunks.
- Manual review is error-prone due to volume; scripted diffing is mandatory.

### Study notes
- Treat this as a golden ABI artifact, not design documentation.
- Prioritize exported/instantiable Qt class changes over internal `std::__*` noise when triaging diffs.
- For follow-up chunks, track continuity of large hierarchies (`QEvent`, model/view, paint) and watch for first point of structural change (size/vtable slot shifts).
