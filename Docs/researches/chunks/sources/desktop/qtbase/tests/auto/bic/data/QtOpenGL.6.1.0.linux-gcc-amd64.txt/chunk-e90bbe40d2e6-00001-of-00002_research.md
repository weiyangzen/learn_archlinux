## `sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.1.0.linux-gcc-amd64.txt` (chunk 1/2)

### Purpose
This is an ABI/layout snapshot for Qt 6.1.0 on Linux (`gcc`, `amd64`), likely used by Qt’s BIC (binary compatibility) tests to detect class layout/vtable/signature regressions across builds.

### Important symbols / configuration seen in this chunk
- Core ABI fields repeated per type: `size`, `align`, base layout, inheritance graph, vptr offsets, and full vtable slot listings.
- Toolchain/target assumptions embedded in data:
  - LP64 object model (`size=8` pointers, many `align=8` classes).
  - GCC/libstdc++ naming (`__gnu_cxx`, `std::__detail`, mangled thunk symbols like `_ZThn16_...`).
- Large class families covered:
  - C++ runtime/STL (`std::exception` tree, `std::thread`, `std::future`, alloc/hash internals).
  - QtCore object/metaobject/event/model stack (`QObject`, `QMetaObject`, `QAbstractItemModel`, proxy/list/table models).
  - Qt GUI/event/painter stack (`QEvent` descendants, `QWindow`, `QPaintDevice`, `QImage`, `QPixmap`, `QPainter`, `QPdfWriter`).
  - Qt OpenGL surface/context symbols (`QOpenGLContext`, `QOpenGLFunctions`, `QOpenGLExtraFunctions`, native GLX/EGL interfaces).

### Dependencies inferred from symbols
- `libstdc++` ABI (exceptions, RTTI, containers, futures/threading internals).
- glibc/pthread structures (`pthread_*`, `timespec`, `_IO_FILE`, locale structs).
- Qt modules coexisting in the snapshot: at least QtCore + QtGui + QtOpenGL related types.

### Integration role
- Serves as a golden reference input for automated compatibility checks in `tests/auto/bic`.
- High-value checks in this data:
  - vtable ordering and presence of pure virtuals.
  - object size/alignment changes.
  - multiple-inheritance offsets/thunks (notably `QWindow`, `QOffscreenSurface`, `QPaintDeviceWindow`, `QPdfWriter`).

### Risks / caveats
- Extremely toolchain-sensitive: compiler/libstdc++ updates can change many entries without source-level API changes.
- Platform-specific baseline (`linux-gcc-amd64`) cannot be reused across other compilers/architectures.
- High churn/noise from private/internal symbols (`QtPrivate`, `std::__detail`) can mask meaningful public ABI breaks.
- This is only chunk 1/2; conclusions about full file coverage must wait for chunk 2.

### Study notes
- For ABI triage, prioritize public Qt classes and their vtables/sizes over STL internals.
- Pay special attention to classes with multiple inheritance + thunks; these are common ABI break hotspots.
- Compare future snapshots by grouping diffs into:
  1. public Qt API classes,
  2. Qt private/internal classes,
  3. toolchain/runtime artifacts.
