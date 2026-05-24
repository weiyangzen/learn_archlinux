## CHUNK Notes: `sources/desktop/qtbase/tests/auto/bic/data/QtOpenGL.6.2.0.linux-gcc-amd64.txt` (chunk `00002/00002`)

### Purpose
- This is an ABI baseline dump for Qt 6.2.0 (`linux-gcc-amd64`), used by Qt’s BIC tests to lock binary layout and virtual dispatch contracts.
- The chunk records class `size/align`, inheritance trees, vtable slot order, thunks, and pure-virtual markers.

### Important Symbols / Configuration Signals
- Strong `QObject`/meta-object footprint: repeated `metaObject`, `qt_metacast`, `qt_metacall`, and `QPrivateSignal` inner types across many classes.
- Multiple-inheritance ABI details are explicit via thunks and adjusted vptrs (examples: `QOffscreenSurface`, `QPaintDeviceWindow`, `QRasterWindow`, `QOpenGLWindow` with `-16` / `-40` offsets).
- Abstract API contracts are visible through `__cxa_pure_virtual` slots (notably `QPaintEngine`, `QValidator`, `QSyntaxHighlighter`).
- OpenGL function binding surface is large and versioned:
  - `QOpenGLFunctionsPrivate::Functions` (1152 bytes), `QOpenGLExtraFunctionsPrivate::Functions` (1728 bytes).
  - Versioned backend tables from `QOpenGLFunctions_1_0_CoreBackend` through `4_5_CoreBackend`, plus deprecated tracks; sizes vary widely (e.g., `1_0_DeprecatedBackend::Functions` = 2064 bytes).
- Graphics/text/model types with ABI-sensitive vtables appear here: `QOpenGLWindow`, `QOpenGLShaderProgram`, `QPdfWriter`, `QStandardItemModel`, `QText*` hierarchy, validators.
- libstdc++ template instantiations (`__gnu_cxx::__stoa...::_Save_errno/_Range_chk`) also appear, showing toolchain-exposed symbols in the dump.

### Dependencies Observed
- Core Qt object model: `QObject`, `QAbstractItemModel`, `QWindow`, `QSurface`, `QPaintDevice`, `QPagedPaintDevice`.
- Qt OpenGL stack: `QOpenGLContext`, `QOpenGLFunctions*`, shaders, FBO, VAO, debug logger.
- Platform GL interfaces: `QNativeInterface::QGLXContext` and `QEGLContext` indicate backend-specific integration points.
- C++ runtime/compiler ABI dependencies: vtable layout and `__gnu_cxx` helper types tied to GCC/libstdc++ behavior.

### Integration Role
- Acts as a golden ABI reference consumed by compatibility tests; diffs against this file flag potential binary breaks in QtOpenGL/related exported classes.
- Captures cross-module ABI surface, not just rendering classes (also model/view, text, printing, validators), which broadens regression detection.

### Risks
- Any change in class size/alignment, inheritance order, virtual method ordering, or thunk offsets can break downstream binary compatibility.
- Multiple inheritance classes (`QOpenGLWindow`, `QPaintDeviceWindow`, etc.) are especially fragile due to secondary vtables and this-adjustor thunks.
- Toolchain/platform sensitivity: GCC/libstdc++ ABI artifacts in baseline mean compiler or standard library changes may create noisy diffs.
- This is a partial chunk; conclusions should be merged with chunk `00001/00002` before final ABI impact decisions.

### Study Notes
- Prioritize review of high-fanout ABI classes: `QOpenGLWindow`, `QPaintEngine`, `QOpenGLFunctions*`, `QPdfWriter`, `QStandardItemModel`.
- Treat vtable index stability as first-class: slot shifts are often more dangerous than internal implementation changes.
- For future diffs, separate “Qt API-level” changes from “toolchain-instantiation noise” (`__gnu_cxx::__stoa*`).
