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
