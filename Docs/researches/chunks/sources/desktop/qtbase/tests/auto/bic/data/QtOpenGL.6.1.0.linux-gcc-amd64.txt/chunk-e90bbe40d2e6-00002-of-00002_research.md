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
