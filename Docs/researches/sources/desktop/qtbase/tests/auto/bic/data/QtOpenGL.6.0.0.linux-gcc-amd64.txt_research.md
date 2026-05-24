# Research: sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.0.0.linux-gcc-amd64.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.0.0.linux-gcc-amd64.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.0.0.linux-gcc-amd64.txt/chunk-f79ef482ac7c-00001-of-00002_research.md` |
| 2 | 262144-331757 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.0.0.linux-gcc-amd64.txt/chunk-f79ef482ac7c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f79ef482ac7c-00001-of-00002`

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

### Chunk 2: `chunk-f79ef482ac7c-00002-of-00002`

## `sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.0.0.linux-gcc-amd64.txt` (chunk `00002/00002`)

- **Purpose**
  - This chunk is ABI-baseline data (not implementation code): class sizes, alignments, inheritance layout, and vtable slot maps used by Qt’s BIC (binary compatibility) tests for QtOpenGL on Linux/GCC/amd64.
  - It captures the expected binary shape of exported/public Qt types so regressions can be detected by diffing generated ABI dumps against this reference.

- **Important symbols/configuration observed**
  - Rich RTTI/vtable records for GUI/text classes and OpenGL classes, including:
    - `QRasterWindow`, `QOpenGLWindow` with multi-inheritance layout (`QPaintDeviceWindow` + `QWindow` + `QSurface` + `QPaintDevice`) and non-zero base offsets (`-16`, `-40` thunks).
    - `QStandardItemModel` large model vtable surface (`index/parent/data/setData/roleNames/mime/drop/sort/...`).
    - Abstract/pure-virtual markers:
      - `QSyntaxHighlighter` vtable contains `__cxa_pure_virtual`.
      - `QValidator` vtable contains `__cxa_pure_virtual` for `validate`, with `fixup` concrete.
  - OpenGL API exposure is represented by many versioned backend structs:
    - `QOpenGLFunctions_X_Y_CoreBackend` and `_DeprecatedBackend` with per-version `Functions` payload sizes (large variability, e.g. 1.0 deprecated is very large).
    - `QAbstractOpenGLFunctions::initializeOpenGLFunctions` present as key virtual API init point.
  - Utility/std template artifacts appear at the end (`__gnu_cxx::__stoa...::_Save_errno/_Range_chk`), reflecting toolchain-emitted ABI symbols included in dump output.

- **Dependencies implied by this ABI surface**
  - Core Qt object/metaobject system: `QObject`, `metaObject`, `qt_metacast`, `qt_metacall`.
  - Windowing/paint stack: `QWindow`, `QSurface`, `QPaintDevice`, `QPaintDeviceWindow`.
  - OpenGL stack: `QOpenGL*` wrappers and version-function backends/factory/profile types.
  - C++ ABI/runtime components: RTTI (`_ZTI*`), vtables (`_ZTV*`), thunk symbols (`_ZThn*`), `__cxa_pure_virtual`, libstdc++ templates.

- **Integration role in repository**
  - Serves as golden reference input for automated binary-compatibility tests under `qtbase/tests/auto/bic/data`.
  - Likely consumed by a test harness that compares current build ABI dumps to detect source changes that would break ABI guarantees for Qt 6.0.0 compatibility expectations.

- **Risks / fragility**
  - Highly platform/toolchain specific (`linux-gcc-amd64`): compiler version/flags can alter layout names/thunks and create noise.
  - Any virtual function reorder/add/remove, base-class change, or size/alignment change will trip BIC checks.
  - Presence of stdlib template internals can produce churn across libstdc++ revisions, increasing false-positive risk if not normalized by tooling.
  - As this is only chunk 2/2, upstream context (header metadata or earlier class groups) is missing from this view.

- **Study notes**
  - For ABI reviews, prioritize:
    - class `size/align`,
    - vtable ordering,
    - base offsets/thunks in multi-inheritance classes.
  - Cross-check `QOpenGLWindow` vs `QRasterWindow` layouts to understand paint/device/window ABI patterns reused across Qt GUI surfaces.
  - Treat backend `Functions` struct size changes as strong signal of OpenGL API surface evolution.
