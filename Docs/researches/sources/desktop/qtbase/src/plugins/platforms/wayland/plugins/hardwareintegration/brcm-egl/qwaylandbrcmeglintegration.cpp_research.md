# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/brcm-egl/qwaylandbrcmeglintegration.cpp

Source group: `group-014616-753fdf906d27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/brcm-egl/CMakeLists.txt`
- **Purpose**: Builds the `QWaylandBrcmEglClientBufferPlugin` Wayland client graphics-integration plugin (`OUTPUT_NAME brcm-egl`).
- **Important symbols/config**:
  - `PLUGIN_TYPE wayland-graphics-integration-client`
  - Source set: integration, window, GL context, plugin entrypoint (`main.cpp`)
  - `qt6_generate_wayland_protocol_client_sources(... brcm.xml)` generates client bindings for Broadcom Wayland extension protocol.
- **Dependencies**: `EGL::EGL`, `Wayland::Client`, `Qt::Core`, `Qt::Gui`, `Qt::WaylandClientPrivate`, `${CMAKE_DL_LIBS}`.
- **Integration role**: Wiring layer that makes this plugin discoverable and links in generated Wayland protocol code.
- **Risks**: Uses private Qt Wayland APIs (`Qt::WaylandClientPrivate`), so ABI/source compatibility is more fragile across Qt versions.
- **Study notes**: `brcm-egl.json` is intentionally not compiled, but used at runtime via plugin metadata.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/brcm-egl/brcm-egl.json`
- **Purpose**: Declares plugin key(s) for runtime selection.
- **Important symbols/config**: `"Keys": ["brcm"]`.
- **Dependencies**: Consumed by Qt plugin metadata loader (`Q_PLUGIN_METADATA` in `main.cpp`).
- **Integration role**: Lets Wayland client buffer integration factory resolve this backend when `brcm` is requested.
- **Risks**: Key mismatch with caller/config would make plugin undiscoverable.
- **Study notes**: Minimal manifest; no versioning or capability fields.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/brcm-egl/main.cpp`
- **Purpose**: Plugin entrypoint class implementing `QWaylandClientBufferIntegrationPlugin`.
- **Important symbols/config**:
  - `QWaylandBrcmEglClientBufferPlugin`
  - `Q_PLUGIN_METADATA(... FILE "brcm-egl.json")`
  - `create(...)` returns `new QWaylandBrcmEglIntegration()`.
- **Dependencies**: Qt Wayland private plugin interface + integration implementation header.
- **Integration role**: Factory bridge from Qt plugin loader to concrete BRCM integration object.
- **Risks**: `create()` ignores `system` and `paramList`; no runtime feature gating here.
- **Study notes**: Behavior is intentionally simple; capability checks happen later in integration init.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/brcm-egl/qwaylandbrcmeglintegration.cpp`
- **Purpose**: Core backend integration: Wayland global binding (`qt_brcm`), EGL init, BRCM extension proc resolution, context/window creation hooks.
- **Important symbols/config**:
  - `wlDisplayHandleGlobal(...)` binds `qt_brcm_interface` when interface name is `"qt_brcm"`.
  - `initialize(...)` performs `eglGetDisplay/eglInitialize` and resolves:
    - `eglFlushBRCM`
    - `eglCreateGlobalImageBRCM`
    - `eglDestroyGlobalImageBRCM`
  - `createEglWindow`, `createPlatformOpenGLContext`, `createOpenGLContext`, `nativeResource*`.
- **Dependencies**: Wayland registry APIs, generated `wayland-brcm-client-protocol.h`, EGL + BRCM extensions, Qt Wayland display/context abstractions.
- **Integration role**: Central state holder (`m_eglDisplay`, `m_waylandBrcm`) used by window/context classes.
- **Risks**:
  - Destructor always calls `eglTerminate(m_eglDisplay)` even if display may be invalid (`EGL_NO_DISPLAY`).
  - No explicit cleanup for `m_waylandBrcm` binding shown.
  - If BRCM proc resolution fails, functionality degrades or aborts init path.
- **Study notes**: `nativeResourceForContext` assumes `context` is `QWaylandBrcmGLContext` (static cast), so caller type discipline matters.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/brcm-egl/qwaylandbrcmeglintegration.h`
- **Purpose**: Declares the BRCM EGL integration class interface and shared state.
- **Important symbols/config**:
  - Class `QWaylandBrcmEglIntegration : QWaylandClientBufferIntegration`
  - Overrides: `initialize`, `supportsThreadedOpenGL=true`, `supportsWindowDecoration=false`, `createPlatformOpenGLContext`, `createOpenGLContext`, `nativeResource*`
  - Public BRCM proc pointers: `eglFlushBRCM`, `eglCreateGlobalImageBRCM`, `eglDestroyGlobalImageBRCM`.
- **Dependencies**: Qt Wayland private headers, Wayland C client types, EGL core + ext + `eglext_brcm.h`.
- **Integration role**: Contract shared by plugin factory and concrete window/context implementations.
- **Risks**: Public mutable proc pointers increase misuse surface; raw pointers and C handles require strict lifecycle discipline.
- **Study notes**: Forward declaration `struct qt_brcm;` aligns with generated protocol binding use.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/brcm-egl/qwaylandbrcmeglwindow.cpp`
- **Purpose**: Implements EGL-backed Wayland window + BRCM buffer lifecycle and swap path.
- **Important symbols/config**:
  - Internal `QWaylandBrcmBuffer` wraps `wl_buffer`, tracks release via listener.
  - `createEglSurfaces()`:
    - chooses double/triple buffering from `QSurfaceFormat::swapBehavior`
    - builds EGL config via `q_configFromGLFormat`
    - creates BRCM global images (`eglCreateGlobalImageBRCM`)
    - creates pixmap surfaces (`eglCreatePixmapSurface`)
    - exports them as Wayland buffers via `qt_brcm_create_buffer`
  - `swapBuffers()` flushes (`eglFlushBRCM` or `glFlush/glFinish`), commits, then blocks waiting release on next buffer.
- **Dependencies**: Qt Wayland window/buffer internals, EGL convenience helpers, BRCM EGL extension APIs, generated BRCM Wayland protocol.
- **Integration role**: Render target and present path implementation used by BRCM GL context.
- **Risks**:
  - `waitForRelease()` blocks dispatch loop (`wl_display_dispatch_queue`) and can stall.
  - `qFatal` on surface creation failure is hard crash.
  - Potential resource leak: `m_eventQueue` is created but not explicitly destroyed here.
  - `destroyEglSurfaces()` skips client-side global image destroy (comment says server does it); ownership assumptions are critical.
- **Study notes**: Format is force-adjusted to RGBA8 via `brcmFixFormat`, potentially diverging from requested format.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/brcm-egl/qwaylandbrcmeglwindow.h`
- **Purpose**: Declares BRCM EGL window class and buffer/surface state.
- **Important symbols/config**:
  - `QWaylandBrcmEglWindow : QWaylandWindow`
  - Core methods: `makeCurrent`, `swapBuffers`, `createEglSurfaces`, `destroyEglSurfaces`
  - Fixed-size arrays for up to triple buffering: `m_globalImages[3*5]`, `m_eglSurfaces[3]`, `m_buffers[3]`.
- **Dependencies**: Qt Wayland window base, BRCM integration class, EGL types.
- **Integration role**: Stateful peer used by `QWaylandBrcmGLContext` for current/swap operations.
- **Risks**:
  - Raw arrays/pointers and manual lifecycle management.
  - Members `m_waylandEglWindow` / `m_parentWindow` appear unused in provided code (maintenance ambiguity).
- **Study notes**: Buffer count logic relies on runtime format swap behavior (double vs triple).

## `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/brcm-egl/qwaylandbrcmglcontext.cpp`
- **Purpose**: Implements platform OpenGL ES context creation/binding/swap for BRCM backend.
- **Important symbols/config**:
  - `QWaylandBrcmGLContext(EGLDisplay, QSurfaceFormat, share)`
  - Binds API `EGL_OPENGL_ES_API`.
  - Context attrs force GLES version 1 or 2 from requested major version.
  - `makeCurrent/swapBuffers` delegate to `QWaylandBrcmEglWindow`.
  - `getProcAddress` fallback: `eglGetProcAddress` then `dlsym(RTLD_DEFAULT, ...)`.
- **Dependencies**: Qt EGL convenience (`q_configFromGLFormat`, `q_glFormatFromConfig`), Qt QPA GL context interfaces, `dlfcn`.
- **Integration role**: Context layer between Qt rendering stack and BRCM window/surface backend.
- **Risks**:
  - No explicit checks after `eglCreateContext`.
  - `static_cast<QWaylandBrcmEglWindow *>` assumes correct surface type.
  - Hard-coded GLES API choice; no desktop GL path.
- **Study notes**: Reuses `brcmFixFormat` from window module, coupling config policy across files.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/brcm-egl/qwaylandbrcmglcontext.h`
- **Purpose**: Declares BRCM GL context class implementing Qt platform OpenGL context interface.
- **Important symbols/config**:
  - Overrides: `swapBuffers`, `makeCurrent`, `doneCurrent`, `getProcAddress`, `format`.
  - Accessors: `eglConfig()`, `eglContext()`.
  - State: `m_eglDisplay`, `m_context`, `m_config`, `m_format`.
- **Dependencies**: Qt Wayland display header, QPA platform OpenGL context API, EGL types.
- **Integration role**: Type used by integration for new/shared contexts and by native-resource queries.
- **Risks**: Raw EGL handles with manual destruction expectations; correctness depends on consistent construction path.
- **Study notes**: Default constructor exists; most meaningful initialization is in EGLDisplay/format constructor path.

