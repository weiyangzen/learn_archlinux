## CHUNK: `sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.0.0.linux-gcc-amd64.txt` (bytes 0–262144)

### Purpose
- This chunk is a generated ABI baseline dump (class layout + vtables + inheritance) for a Linux/GCC/amd64 build tied to `QtOpenGL` version `6.0.0`.
- It is test fixture data for binary compatibility checks (BIC): later builds are compared against this snapshot to detect ABI breaks.

### Important symbols / configuration captured
- ABI metadata includes `size`, `align`, base-layout, vtable slots, pure virtual markers, and thunks.
- Platform/toolchain fingerprint is embedded by filename and symbol style: `linux-gcc-amd64`, Itanium ABI mangling, libstdc++ internals (`std::__...`, `__gnu_cxx`).
- Major Qt hierarchies visible in this chunk:
  - Core object/metaobject/event stack: `QObject`, `QMetaObject`, `QEvent` and many event subclasses.
  - Model/view ABI surface: `QAbstractItemModel`, `QAbstractProxyModel`, `QSortFilterProxyModel`, `QStringListModel`, etc.
  - I/O and process stack: `QIODevice`, `QFileDevice`, `QFile`, `QProcess`, `QBuffer`.
  - Threading/concurrency: `QThread`, `QThreadPool`, `QFutureInterfaceBase`, `QMutex` family.
  - GUI/paint stack: `QPaintDevice`, `QImage`, `QPixmap`, `QWindow`, `QPaintEngine`, `QPdfWriter`.
  - OpenGL-related surface: `QOpenGLContext`, `QOpenGLContextGroup`, `QOpenGLFunctions`, `QOpenGLExtraFunctions`, native GL interfaces (`QNativeInterface::QGLXContext`, `QEGLContext`).

### Dependencies and integration role
- Strongly depends on transitive ABI from QtCore/QtGui and C++ runtime, not only “OpenGL-only” types.
- Serves as golden data in Qt test infrastructure; test code likely parses/compares this text against current builds to enforce ABI stability across releases.

### Risks / caveats
- Highly environment-sensitive: compiler version, stdlib ABI mode, architecture, and build flags can change many entries.
- Because transitive types are included, unrelated internal changes in dependent modules may produce noisy diffs.
- This chunk is partial (ends mid-entry), so full-module conclusions require chunk 2.
- Over-reliance on textual ordering can be brittle if generator output ordering changes.

### Study notes
- Treat this file as machine-generated fixture; do not hand-edit unless intentionally updating ABI baseline.
- For ABI investigations, focus first on exported Qt types and vtable slot changes rather than libstdc++ internals.
- Correlate suspicious changes with class families seen here: `QObject` meta-call chain, model/view virtual tables, `QPaintDevice`/`QSurface` multiple inheritance, and OpenGL function wrapper classes.
