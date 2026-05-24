## CHUNK Notes: `sources/desktop/qtbase/tests/auto/bic/data/qt.6.0.0.linux-gcc-amd64.txt` (bytes 0–262144)

### Purpose
This chunk is an ABI snapshot, not source code. It records C++ class layout and virtual table metadata (size/alignment, inheritance offsets, vtable slot order) for Qt 6.0.0 on Linux/GCC/amd64, likely as a baseline for Qt’s binary compatibility (`bic`) tests.

### Important symbols / configuration
- Filename encodes target matrix: `qt.6.0.0` + `linux-gcc-amd64`.
- Repeated record types:
  - `Class ... size=... align=...`
  - `Vtable for ...` with slot indices
  - Itanium ABI symbols like `_ZTV*`, `_ZTI*`, and `__cxa_pure_virtual`.
- Strong ABI-significant data present:
  - Object size/alignment (`QObject`, `QWindow`, `QAbstractItemModel`, etc.)
  - Base-class offsets and primary-base selection
  - Vtable ordering and overridden/pure virtual entries
  - Multiple-inheritance thunk entries (notably `QWindow`, `QOffscreenSurface` via `QSurface`)

### Dependencies visible in this chunk
- C++ runtime / STL internals: `std::*`, `__gnu_cxx::*`, `__cxxabiv1::*`
- libc/pthread/glibc structs: `pthread_*`, `timeval`, `_IO_FILE`, etc.
- Qt modules spanning:
  - Core (`QObject`, `QThread`, `QFile`, `QVariant`, `QMetaObject`, etc.)
  - GUI (`QWindow`, `QImage`, `QPixmap`, input events)
  - DBus (`QDBus*`)
  - Concurrent/threading (`QtConcurrent::*`, `QFutureInterfaceBase`)
  - Accessibility (`QAccessible*`)

### Integration role
This file acts as a golden ABI manifest consumed by automated compatibility tests. Current build output is expected to match these signatures; deltas indicate possible ABI breaks requiring review.

### Risks / caveats
- Highly environment-sensitive: compiler version, STL/libc ABI mode, arch, and build flags can change output.
- Includes many toolchain/internal types; noisy diffs can obscure true Qt API ABI regressions.
- Chunk is partial (`00001-of-00004`), so conclusions about full coverage must wait for later chunks.
- Any unexpected size/vtable shift in public Qt classes can break downstream binary consumers/plugins.

### Study notes
- Prioritize public/extension-facing classes first (`QObject` hierarchy, model/view classes, IO/device classes, `QWindow`, event classes, DBus interfaces).
- Track three ABI invariants per class: `sizeof/alignof`, base offsets, and vtable slot order.
- Treat classes showing thunks/secondary vptrs (multiple inheritance) as high-risk for accidental ABI drift.
- Ignore raw address values (`0x...`); they are runtime-specific and non-semantic.
