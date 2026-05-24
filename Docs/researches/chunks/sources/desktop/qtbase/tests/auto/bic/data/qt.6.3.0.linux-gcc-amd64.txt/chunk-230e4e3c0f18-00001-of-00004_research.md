## CHUNK Notes — `sources/desktop/qtbase/tests/auto/bic/data/qt.6.3.0.linux-gcc-amd64.txt` (bytes 0–262144)

### Purpose
This chunk is an ABI snapshot dump (class layouts + vtables/VTTs) for Qt 6.3.0 on Linux/GCC amd64, used as baseline data for binary compatibility (`tests/auto/bic`). It records object model details that must remain stable for ABI-sensitive Qt APIs.

### Important symbols/configuration in this chunk
- Extensive `Class ... size=... align=...` records for:
  - `std` / libstdc++ internals (`std::exception`, `std::filesystem`, `std::thread`, `std::future`, etc.)
  - QtCore/QtGui/QtDBus types (`QObject`, `QEvent`, `QIODevice`, `QFile`, `QThread`, `QAbstractItemModel`, `QWindow`, `QImage`, `QPixmap`, accessibility interfaces, DBus interfaces, etc.)
- Virtual dispatch metadata:
  - `Vtable for ...` entries (including pure virtual slots and overrides).
  - `VTT` and construction vtables for iostream/stringstream families.
- Inheritance/offset-sensitive examples:
  - Deep QObject-derived hierarchies.
  - Multi-inheritance case: `QWindow` includes `QObject` and `QSurface` with secondary vptr/offset-adjustor entries.
- Environment fingerprint implied by content/path:
  - Qt `6.3.0`, Linux, GCC, amd64, Itanium C++ ABI style symbols.

### Dependencies observed
- Toolchain/runtime ABI surfaces:
  - GCC/libstdc++ (`std::__cxx11`, PSTL, filesystem, threading).
  - glibc/pthread structs (`pthread_*`, `timespec`, `__locale_struct`, etc.).
- Qt modules represented in symbol set:
  - Core/object model/event loop/concurrency/IO/model-view.
  - GUI/event/input/painting/accessibility.
  - DBus and concurrent facilities.

### Integration role
This file is test data, not product logic. BIC tests likely compare current generated ABI dumps against this baseline to detect:
- size/alignment changes,
- vtable slot shifts,
- inheritance/layout/offset changes.

### Risks
- Highly platform/toolchain specific: small compiler/libstdc++ changes can create large diffs unrelated to intentional Qt API changes.
- Baseline churn is expensive: touching virtual methods/base class order can break ABI and invalidate many entries.
- Noise risk from non-Qt symbols (std/libc internals) can obscure meaningful Qt ABI regressions.

### Study notes
- Prioritize Qt public/semipublic classes (`QObject`, `QEvent` families, `QIODevice` tree, model/proxy models, `QWindow`) over internal `std::__*` records.
- Track vtable slot order and base-class offsets; these are primary ABI break indicators.
- Treat this as generated artifact; manual edits are error-prone and usually inappropriate.
