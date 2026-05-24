# Research: sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.2.0.linux-gcc-amd64.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.2.0.linux-gcc-amd64.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.2.0.linux-gcc-amd64.txt/chunk-c44f5286ffc0-00001-of-00002_research.md` |
| 2 | 262144-324740 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.2.0.linux-gcc-amd64.txt/chunk-c44f5286ffc0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c44f5286ffc0-00001-of-00002`

## CHUNK Notes: `sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.2.0.linux-gcc-amd64.txt` (bytes `0-262144`)

### Purpose
This is a generated ABI baseline dump for Qt 6.2.0 (`QtGui`) on Linux/GCC/x86_64.  
It records binary layout details (class size/alignment, inheritance graphs, vtables/VTTs, thunks) used by Qt’s binary compatibility (`bic`) tests.

### Important symbols / configuration observed
- Extensive ABI records for:
  - `std`/`__gnu_cxx` runtime types (`std::exception`, iostream internals, filesystem, threading/future types).
  - POSIX/glibc structs (`pthread_*`, `timeval`, `timespec`, `_IO_FILE`, etc.).
  - Core Qt object model: `QObject`, `QCoreApplication`, `QGuiApplication`, `QMetaObject`.
  - Qt model/view stack: `QAbstractItemModel`, `QAbstractProxyModel`, `QSortFilterProxyModel`, `QStringListModel`, etc.
  - Qt IO/process/filesystem classes: `QIODevice`, `QFileDevice`, `QFile`, `QProcess`, `QSaveFile`, `QTemporaryFile`.
  - Event hierarchy: `QEvent` → `QInputEvent` → `QPointerEvent`/`QSinglePointEvent` and concrete events (`QMouseEvent`, `QWheelEvent`, `QTouchEvent`, etc.).
  - GUI/rendering types: `QPaintDevice`, `QImage`, `QPixmap`, `QBitmap`, `QColor`, `QTransform`, `QFont`, text layout classes.
  - Accessibility interfaces and events (`QAccessible*`).
- ABI-sensitive markers:
  - `size=`, `align=`, base layout chains.
  - Vtable slot ordering and pure virtual markers (`__cxa_pure_virtual`).
  - Itanium ABI symbols (`_ZTV*`, `_ZTI*`, `_ZTT*`, construction vtables).
  - `std::__cxx11` namespace usage indicates GNU C++11 ABI mode assumptions.
- Chunk ends mid-symbol (`QIma...`), confirming this is only part 1/2.

### Dependencies
- Strongly tied to:
  - GCC/libstdc++ ABI implementation details.
  - glibc/pthread and Linux system ABI.
  - QtCore + QtGui exported/public class layouts.
- Not portable as-is across compiler versions, libc variants, or non-amd64 targets.

### Integration role in repository
- Serves as golden reference data for automated ABI regression checks in `tests/auto/bic`.
- Test tooling likely diffs current build-generated ABI dump against this file to detect binary-incompatible changes in QtGui.

### Risks / caveats
- High false-positive risk if toolchain or build config drifts (GCC/libstdc++/glibc updates).
- Internal STL/runtime symbols are noisy; many changes may be external-toolchain-driven, not Qt API regressions.
- Any class size, alignment, inheritance, or vtable slot reorder in exported Qt types can signal ABI break.
- Since this is chunked/truncated, conclusions about complete coverage must wait for chunk 2.

### Study notes
- For ABI review, prioritize Qt exported classes over `std::__*` internals.
- Watch especially:
  - vtable order in polymorphic Qt types,
  - object size/alignment changes,
  - multiple-inheritance adjustments (e.g., `QWindow` with `QObject` + `QSurface` thunks),
  - event/model class hierarchy stability.
- Treat this file as generated test artifact, not hand-maintained source logic.

### Chunk 2: `chunk-c44f5286ffc0-00002-of-00002`

## `sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.2.0.linux-gcc-amd64.txt` (chunk `c44f5286ffc0-00002-of-00002`)

**Purpose**
- This chunk is ABI snapshot data (class layout + vtable layout) for QtGui on Linux/GCC/amd64, used by Qt’s binary compatibility tests (`tests/auto/bic`).
- It records concrete ABI facts: `size`, `align`, inheritance offsets, vtable slot order, and thunk symbols.

**Important symbols / configuration captured here**
- Heavy `QObject`-derived API surface: `QMovie`, `QOffscreenSurface`, `QOpenGLContext(Group)`, `QShortcut`, `QStyleHints`, `QText*`, `QUndo*`, validators.
- Graphics/paint ABI core:
  - `QPaintEngine` vtable with multiple pure virtual slots (`__cxa_pure_virtual`).
  - `QPagedPaintDevice`, `QPdfWriter`, `QPicture`, `QPaintDeviceWindow`, `QRasterWindow`.
- Complex multiple inheritance ABI (high-risk):
  - `QPaintDeviceWindow` (`QWindow` + `QPaintDevice`) with secondary vptr regions and `_ZThn*` thunks.
  - `QRasterWindow` and `QPdfWriter` similarly show adjusted-this thunks and non-zero base offsets.
- OpenGL/native interface ABI:
  - `QNativeInterface::QGLXContext` / `QEGLContext` nearly-empty interface types with pure virtual behavior.
- Model/text framework ABI:
  - `QStandardItem`, `QStandardItemModel`, `QTextObject`/`QTextFrame`/`QTextList`/`QTextTable`, `QSyntaxHighlighter`.
- Toolchain noise but ABI-relevant presence:
  - Many `__gnu_cxx::__stoa...::_Save_errno/_Range_chk` instantiations (libstdc++ template artifacts in symbol dump).

**Dependencies and coupling visible from chunk**
- Strong coupling to QtCore meta-object system (`metaObject`, `qt_metacast`, `qt_metacall`).
- Coupling across QtGui subsystems: windowing/surface, painting, OpenGL context management, model/view, text, undo/redo, input validation.
- Compiler/ABI dependence on GCC Itanium C++ ABI (mangled `_ZTV`, `_ZTI`, `_ZThn` symbols).

**Integration role in repository**
- Acts as a golden reference for automated ABI regression checks: current build output is compared to this file to detect binary-incompatible API/ABI changes.

**Risks**
- Any change to virtual method order, base-class order/offset, class size/alignment, or thunk generation can break ABI compatibility.
- Multiple inheritance classes (`QPaintDeviceWindow`, `QRasterWindow`, `QPdfWriter`) are especially fragile.
- Compiler/version differences can introduce symbol/layout drift, so fixture updates must be deliberate and reviewed.

**Study notes**
- For BC triage, prioritize: exported polymorphic classes, MI types, and classes with pure virtual contracts.
- Track these fields first: `size/align`, vtable slot index changes, `_ZThn*` thunk presence, and secondary vptr offsets (`-16`, `-40` blocks).
- Treat this as observational ABI data only; behavior/semantics are not encoded in this artifact.
