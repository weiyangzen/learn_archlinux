# Research: sources/desktop/qtbase/src/plugins/platforms/minimalegl/qminimaleglbackingstore.cpp

Source group: `group-014585-01e5374109eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/minimalegl/CMakeLists.txt`
- **Purpose:** Build and register the `qminimalegl` Qt platform plugin (`QPA` backend).
- **Important symbols/config:**
  - `qt_find_package(EGL MODULE)`
  - `qt_internal_add_plugin(QMinimalEglIntegrationPlugin ... PLUGIN_TYPE platforms ... DEFAULT_IF "minimalegl" IN_LIST QT_QPA_PLATFORMS)`
  - `DEFINES QT_EGL_NO_X11`
  - `qt_internal_extend_target(... CONDITION QT_FEATURE_opengl ...)` adds backing store sources and `Qt::OpenGL`.
- **Dependencies:** `Qt::Core`, `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `EGL::EGL`, conditionally `Qt::OpenGL`.
- **Integration role:** Build-time wiring that makes this backend selectable as `-platform minimalegl`.
- **Risks:** Hard dependency on EGL; behavior differs when `QT_FEATURE_opengl` is off (no backing store path).

### FILE: `sources/desktop/qtbase/src/plugins/platforms/minimalegl/main.cpp`
- **Purpose:** Plugin entrypoint/factory for platform integration.
- **Important symbols/config:**
  - `QMinimalEglIntegrationPlugin : QPlatformIntegrationPlugin`
  - `Q_PLUGIN_METADATA(... FILE "minimalegl.json")`
  - `create()` returns `new QMinimalEglIntegration` only when platform key equals `"minimalegl"` (case-insensitive).
- **Dependencies:** QPA plugin interfaces, `qminimaleglintegration.h`.
- **Integration role:** Runtime plugin discovery and instantiation.
- **Risks:** Unknown keys silently return `nullptr`; no param parsing (`paramList` unused).

### FILE: `sources/desktop/qtbase/src/plugins/platforms/minimalegl/minimalegl.json`
- **Purpose:** Declares plugin key(s) exposed to Qt plugin loader.
- **Important symbols/config:** `"Keys": ["minimalegl"]`.
- **Dependencies:** Consumed by Qt plugin metadata system.
- **Integration role:** Binds `-platform minimalegl` to this plugin binary.
- **Risks:** Key mismatch with factory string would break loading (currently aligned).

### FILE: `sources/desktop/qtbase/src/plugins/platforms/minimalegl/qminimaleglbackingstore.cpp`
- **Purpose:** OpenGL-backed `QPlatformBackingStore` implementation for paint/flush lifecycle.
- **Important symbols/config:**
  - Owns `QOpenGLContext` (`setFormat`, `setScreen`, `create`)
  - `beginPaint()` does `makeCurrent()` and allocates `QOpenGLPaintDevice`
  - `flush()` uses `swapBuffers(window)`
  - `endPaint()` deletes paint device
- **Dependencies:** `QtGui/QOpenGLContext`, `QtOpenGL/QOpenGLPaintDevice`, QPA backing store API.
- **Integration role:** Enables QWidget-style painting path on top of EGL/OpenGL.
- **Risks:** Per-paint allocation/free of `QOpenGLPaintDevice`; minimal error handling for context creation/swap; `resize()` is a no-op.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/minimalegl/qminimaleglbackingstore.h`
- **Purpose:** Declares backing store adapter class.
- **Important symbols/config:** Overrides `paintDevice`, `beginPaint`, `endPaint`, `flush`, `resize`.
- **Dependencies:** `qpa/qplatformbackingstore.h`, forward declarations for GL types.
- **Integration role:** Interface contract used by integration factory.
- **Risks:** Raw pointer ownership (`m_context`, `m_device`) requires strict lifecycle correctness.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/minimalegl/qminimaleglintegration.cpp`
- **Purpose:** Core platform integration object implementing windowing, backing store, GL context, font DB, event dispatcher, style hints.
- **Important symbols/config:**
  - Constructor: `mScreen(new QMinimalEglScreen(EGL_DEFAULT_DISPLAY))`, `handleScreenAdded`
  - Capabilities: returns true for `ThreadedPixmaps`, `OpenGL`, `ThreadedOpenGL`
  - `createPlatformWindow()` -> `QMinimalEglWindow`, immediately `requestActivateWindow()`
  - `createPlatformBackingStore()` -> `QMinimalEglBackingStore` when OpenGL enabled
  - `createPlatformOpenGLContext()` delegates to screen’s `platformContext()`
  - `styleHint(ShowIsFullScreen)=true`
- **Dependencies:** QPA integration APIs, screen/window/backingstore classes, Unix/Windows event dispatcher privates, generic Unix font DB private API.
- **Integration role:** Main bridge between Qt GUI stack and the minimalegl platform backend.
- **Risks:** `mScreen` ownership/deletion path is not explicit in destructor (only `handleScreenRemoved` + font DB delete); uses private Qt headers (ABI/internal changes risk).

### FILE: `sources/desktop/qtbase/src/plugins/platforms/minimalegl/qminimaleglintegration.h`
- **Purpose:** Declares `QMinimalEglIntegration` API surface.
- **Important symbols/config:** Overrides for capability reporting, window/backing store/context creation, font DB, dispatcher, style hints.
- **Dependencies:** QPA integration/screen headers.
- **Integration role:** Contract consumed by plugin factory and Qt platform abstraction.
- **Risks:** Stores raw pointers (`mFontDb`, `mScreen`) with manual lifecycle.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/minimalegl/qminimaleglscreen.cpp`
- **Purpose:** EGL display/surface bootstrap plus screen geometry/format reporting and platform GL context provisioning.
- **Important symbols/config:**
  - `QMinimalEglContext : QEGLPlatformContext` maps any platform surface to screen-wide `EGLSurface`
  - Constructor binds `EGL_OPENGL_ES_API`, gets display, initializes EGL
  - `createAndSetPlatformContext()`:
    - Reads `QT_QPA_EGLFS_DEPTH` (`16` -> RGB565; else 24/8 depth/stencil + RGB32)
    - Reads `QT_QPA_EGLFS_MULTISAMPLE` (enables 4x samples)
    - Uses `q_configFromGLFormat`, `eglCreateWindowSurface`, queries surface `EGL_WIDTH/HEIGHT`
    - Creates `QMinimalEglContext` and sets `m_geometry`
  - Lazy init from `geometry()`, `format()`, `platformContext()`
- **Dependencies:** EGL API, Qt private EGL helpers (`qeglconvenience_p.h`, `qeglplatformcontext_p.h`), optional OpenKODE path.
- **Integration role:** Low-level rendering target initialization for the whole backend.
- **Risks:** Fatal-exit behavior on EGL failures (`qFatal`); unconditional warning logs; potential resource leak of `m_platformContext` (not deleted in destructor); singleton-like surface model may limit multi-window semantics.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/minimalegl/qminimaleglscreen.h`
- **Purpose:** Declares screen abstraction storing EGL display/surface and pixel format/geometry state.
- **Important symbols/config:** `platformContext()`, `surface()`, lazy `createAndSetPlatformContext()` overloads.
- **Dependencies:** `qpa/qplatformscreen.h`, private EGL header `qt_egl_p.h`.
- **Integration role:** Shared screen object used by integration and window/context code.
- **Risks:** Mutable lazy-init via `const_cast`; raw `QPlatformOpenGLContext*` ownership ambiguity.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/minimalegl/qminimaleglwindow.cpp`
- **Purpose:** Minimal platform window object; enforces fullscreen geometry and OpenGL surface type.
- **Important symbols/config:**
  - Static serial generates `WId`
  - Constructor syncs window geometry to `screen()->availableGeometry()`
  - `setGeometry()` ignores requested rect and forces fullscreen
  - `w->setSurfaceType(QSurface::OpenGLSurface)`
- **Dependencies:** QPA window base, `QWindowSystemInterface`.
- **Integration role:** Window-side policy layer for this backend (fullscreen-only, GL-only).
- **Risks:** No windowed mode; geometry requests are overridden, which may break apps expecting normal resize/move behavior.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/minimalegl/qminimaleglwindow.h`
- **Purpose:** Declares `QMinimalEglWindow`.
- **Important symbols/config:** Overrides `setGeometry` and `winId`; stores `m_winid`.
- **Dependencies:** `qpa/qplatformwindow.h` and integration header.
- **Integration role:** Type used by integration factory for platform windows.
- **Risks:** Tight coupling via including integration header (heavier-than-needed include dependency).

