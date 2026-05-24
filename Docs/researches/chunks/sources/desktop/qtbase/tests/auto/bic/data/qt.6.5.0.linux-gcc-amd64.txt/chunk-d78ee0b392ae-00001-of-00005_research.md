## `sources/desktop/qtbase/tests/auto/bic/data/qt.6.5.0.linux-gcc-amd64.txt` (chunk `d78ee0b392ae-00001-of-00005`)

### Purpose
This chunk is a **binary layout baseline** for Qt’s BIC (binary/source compatibility) auto-tests on **Qt 6.5.0 / Linux / GCC / amd64**.  
It records ABI-relevant facts: class sizes, alignment, inheritance layout, vtables, VTT/construction vtables, and symbol names.

### Important Symbols / Configuration Signals
- Repeated records:
  - `Class <name>`, `size=`, `align=`, `base size=`
  - `Vtable for <name>` with entries and function slots
  - `VTT` and construction vtables for multiple inheritance iostream families
- ABI/toolchain fingerprints:
  - Itanium ABI mangling (`_ZTV...`, `_ZTI...`)
  - libstdc++ dual-ABI markers (`std::__cxx11::...`)
  - GCC/libstdc++ internals (`std::__detail::*`, `__gnu_cxx::*`)
- Platform/runtime structures appear directly:
  - glibc/pthread/time structs (`timespec`, `pthread_*`, `_IO_FILE`, etc.)
- Broad Qt surface covered in this chunk:
  - Core object model/events (`QObject`, `QEvent` hierarchy)
  - Models/proxies (`QAbstractItemModel`, `QSortFilterProxyModel`, etc.)
  - IO/process/filesystem (`QIODevice`, `QFileDevice`, `QFile`, `QProcess`)
  - Concurrency (`QThread`, `QThreadPool`, futures)
  - DBus (`QDBus*`)
  - GUI/input/painting/accessibility (`QImage`, `QPixmap`, `QAccessible*`)

### Dependencies
- Strongly tied to:
  - Exact Qt version (`6.5.0`)
  - Target triple (`linux-gcc-amd64`)
  - GCC/libstdc++ + glibc + Itanium C++ ABI behavior
- Implicitly depends on enabled Qt modules at build time (Core/Gui/DBus/etc.), since their types appear in the dump.

### Integration Role
- Serves as a **golden ABI snapshot** used by Qt test tooling to detect ABI drift/regressions between builds.
- Any change in class layout/vtable ordering/symbol-level ABI can be flagged against this baseline.

### Risks
- **High brittleness by environment**: compiler/libstdc++/glibc or build flag changes can alter output without source-level API changes.
- **Noise-heavy diffs**: huge generated text makes review difficult; meaningful ABI breaks can be buried.
- **Dual-ABI sensitivity** (`__cxx11`) can produce compatibility mismatches if baseline/toolchain ABI modes differ.
- This is only chunk 1/5, so conclusions about full-file coverage should remain provisional.

### Study Notes
- Treat this as generated ABI metadata, not hand-maintained source.
- For investigations, prioritize:
  1. `size/align` changes,
  2. base-class order changes,
  3. vtable slot movement or added pure virtuals.
- Group analysis by subsystem (std/libc, QtCore, QtGui, QtDBus, Accessibility) to reduce cognitive load.
