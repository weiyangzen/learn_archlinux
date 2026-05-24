# Research: sources/desktop/qtbase/tests/manual/xcb_gl_integration/xcb_gl_integration.pro

Source group: `group-017399-2563d565c74e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/xcb_gl_integration/CMakeLists.txt`

### Purpose
Defines a **manual test binary** `xcb_gl_integration` in Qt’s CMake build, intended for interactive/platform-specific validation rather than automated CI assertions.

### Important symbols / configuration
- `qt_internal_add_manual_test(xcb_gl_integration ...)`
- `GUI` target type.
- `SOURCES`: `main.cpp`
- `INCLUDE_DIRECTORIES`: local `.` only.
- `LIBRARIES`:
  - `Qt::Gui`
  - `Qt::GuiPrivate` (private API dependency, test-only style)

### Dependencies
- Qt internal CMake API (`qt_internal_add_manual_test`)
- Qt GUI module and private GUI internals

### Integration role
Acts as the CMake entrypoint for this manual test under `qtbase/tests/manual/...`, wiring the executable into Qt’s internal test build layout.

### Risks
- Reliance on `Qt::GuiPrivate` ties test to private/internal API surface that may shift across versions.
- Manual test designation means behavior is likely not continuously enforced by automated pipelines.

### Study notes
- Compare with `.pro` file to track dual build-system maintenance.
- If porting/removing qmake support, this file is likely the canonical modern build description.

---

## FILE: `sources/desktop/qtbase/tests/manual/xcb_gl_integration/main.cpp`

### Purpose
Creates a minimal GUI/OpenGL setup and prints platform-native GL/EGL/GLX handles to inspect which XCB GL integration path is active.

### Important symbols / configuration
- `QGuiApplication app(argc, argv);`
- `QWindow window; window.setSurfaceType(QSurface::OpenGLSurface); window.create();`
- `QOpenGLContext context; context.create();`
- `QPlatformNativeInterface *ni = QGuiApplication::platformNativeInterface();`
- Native resource queries:
  - `"egldisplay"` via `nativeResourceForWindow(...)`
  - `"eglcontext"`, `"eglconfig"`, `"glxcontext"`, `"glxconfig"` via `nativeResourceForContext(...)`
- Output via `qDebug()` pointer-like values (or null)

### Dependencies
- Public Qt GUI APIs: `QGuiApplication`, `QWindow`, `QOpenGLContext`
- QPA/native bridge: `qplatformnativeinterface.h` (platform abstraction internals)
- Runtime platform plugin behavior (especially XCB + EGL/GLX availability)

### Integration role
Serves as a diagnostic probe for Qt platform integration on desktop/X11 stacks, helping developers verify whether EGL or GLX resources are provided by the active backend.

### Risks
- No explicit error checks after `window.create()` / `context.create()`; null/invalid resources are only implicitly visible in debug output.
- Resource-key strings are backend-specific conventions; portability outside relevant platform plugins is limited.
- Uses native-interface querying patterns that can be fragile when backend internals evolve.

### Study notes
- Good candidate to run when debugging “wrong GL backend selected” issues.
- Inspect output combinations (EGL-only, GLX-only, mixed, all null) to infer integration path and misconfiguration.

---

## FILE: `sources/desktop/qtbase/tests/manual/xcb_gl_integration/xcb_gl_integration.pro`

### Purpose
Legacy qmake project file for building the same manual test executable.

### Important symbols / configuration
- `TEMPLATE = app`
- `TARGET = xcb_gl_integration`
- `INCLUDEPATH += .`
- `QT += gui-private`
- `SOURCES += main.cpp`

### Dependencies
- qmake toolchain
- Qt GUI private module exposure (`gui-private`), matching the CMake private dependency intent

### Integration role
Provides backward/parallel build support for environments still using qmake-based workflows in Qt’s test tree.

### Risks
- Potential drift against CMake configuration if maintained inconsistently.
- Private module usage (`gui-private`) can break more easily across internal refactors.

### Study notes
- Verify parity with `CMakeLists.txt` when modifying includes/libs/sources.
- In modern Qt workflows, this is often secondary to CMake but still relevant for compatibility.

