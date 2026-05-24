# Research: sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.1.0.linux-gcc-amd64.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.1.0.linux-gcc-amd64.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.1.0.linux-gcc-amd64.txt/chunk-e90bbe40d2e6-00001-of-00002_research.md` |
| 2 | 262144-331757 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.1.0.linux-gcc-amd64.txt/chunk-e90bbe40d2e6-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e90bbe40d2e6-00001-of-00002`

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

### Chunk 2: `chunk-e90bbe40d2e6-00002-of-00002`

## CHUNK Notes — `sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.1.0.linux-gcc-amd64.txt` (bytes `262144-331757`)

### Purpose
This chunk is ABI layout data (class size/alignment, inheritance, vtables, thunks) for a Qt 6.1.0 Linux/GCC AMD64 build, used as a **golden baseline** for binary compatibility checking in `qtbase/tests/auto/bic`.

### Important Symbols / Configuration Observed
- File-level configuration is encoded in name: `QtOpenGL.6.1.0.linux-gcc-amd64`.
- Repeated ABI descriptors:
  - `Class <name> size=<n> align=<n>`
  - `Vtable for <name>` with concrete slot ordering
  - Base graph with `primary-for` and vptr offsets.
- High-signal classes in this chunk:
  - Window/rendering: `QRasterWindow`, `QOpenGLWindow`, `QPaintDeviceWindow`, `QWindow`, `QSurface`, `QPaintDevice`.
  - OpenGL API wrappers: `QOpenGLShader`, `QOpenGLShaderProgram`, `QOpenGLFramebufferObject`, `QOpenGLVertexArrayObject`, `QOpenGLPaintDevice`, `QAbstractOpenGLFunctions`.
  - Versioned GL backend tables: `QOpenGLFunctions_<ver>_{Core,Deprecated}Backend` (1.0 through 4.5) with large size deltas.
  - Model/text/utility: `QStandardItemModel`, `QText*`, `QUndo*`, `QValidator` family.
- Abstractness markers visible:
  - `QSyntaxHighlighter` and `QValidator` vtables include `__cxa_pure_virtual` entries.

### Dependencies
- Heavy reliance on Qt object model (`QObject`, `metaObject`, `qt_metacast`, `qt_metacall`) and event virtuals.
- Qt GUI/painting stack (`QWindow`, `QPaintDevice`, `QPaintDeviceWindow`, text/document/model subsystems).
- OpenGL function dispatch infrastructure (`QOpenGLVersionFunctionsBackend`, core/deprecated backend structs).
- C++ runtime/libstdc++ internals appear via `__gnu_cxx::__stoa...::_Save_errno/_Range_chk` helper class entries.

### Integration Role
- Acts as a **reference snapshot** consumed by ABI/BIC tests.
- Detects breaking changes in:
  - class memory layout,
  - inheritance topology,
  - virtual method slot order,
  - thunk offsets in multiple inheritance.
- Especially critical for plugin/DSO compatibility and downstream binary consumers.

### Risks
- Highly toolchain-sensitive: GCC/libstdc++/ABI-flag differences can produce false positives.
- Architecture-specific values (amd64 sizes/alignments) are not portable baselines for other targets.
- OpenGL backend structs are large and versioned; small internal changes can trigger noisy ABI diffs.
- This is chunk `00002-of-00002`; interpretation is partial without prior chunk context.

### Study Notes
- `QOpenGLWindow`/`QRasterWindow` show multi-base vtable partitions with negative offsets (`-16`, `-40`) and thunked destructors, a good example of Qt MI ABI complexity.
- `QObject`-derived classes consistently expose metaobject + event virtual sequence before class-specific slots.
- Backend `Functions` struct sizes scale with GL version capability, reflecting function-pointer table growth and ABI surface area.
