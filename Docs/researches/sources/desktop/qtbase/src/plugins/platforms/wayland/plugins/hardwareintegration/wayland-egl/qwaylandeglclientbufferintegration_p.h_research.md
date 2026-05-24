# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/wayland-egl/qwaylandeglclientbufferintegration_p.h

Source group: `group-014622-9055a4392a30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/wayland-egl/CMakeLists.txt`
- **Purpose:** Builds the Wayland EGL client buffer integration plugin (`QWaylandEglClientBufferPlugin`), output as `qt-plugin-wayland-egl`.
- **Important symbols/config:** `PLUGIN_TYPE wayland-graphics-integration-client`; conditional define `QT_EGL_NO_X11` when `QT_FEATURE_egl && !QT_FEATURE_egl_x11`.
- **Dependencies:** `EGL::EGL`, `Wayland::Client`, `Wayland::Egl`, `Qt::WaylandClientPrivate`, `Qt::OpenGLPrivate`, plus core Qt libs and `dl`.
- **Integration role:** Registers this backend into Qt Wayland graphics integration plugin system.
- **Risks:** Build/runtime feature mismatches if EGL/Wayland packages or Qt feature flags differ from target runtime.
- **Study notes:** `wayland-egl.json` is intentionally not in `SOURCES` here but used by plugin metadata.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/wayland-egl/main.cpp`
- **Purpose:** Plugin entry/factory class for Qt plugin loader.
- **Important symbols/config:** `QWaylandEglClientBufferPlugin`, `Q_PLUGIN_METADATA(... FILE "wayland-egl.json")`, factory `create(...)`.
- **Dependencies:** `QWaylandClientBufferIntegrationPlugin` private API and `QWaylandEglClientBufferIntegration`.
- **Integration role:** Connects plugin key discovery to concrete backend object creation.
- **Risks:** Minimal; depends on metadata key correctness.
- **Study notes:** No argument-based selection logic; always instantiates `QWaylandEglClientBufferIntegration`.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/wayland-egl/qwaylandeglclientbufferintegration.cpp`
- **Purpose:** Core EGL/Wayland integration manager (display init, context/window/offscreen creation, native handles).
- **Important symbols/config:** `initialize()`, `createPlatformOpenGLContext()`, `createPlatformOffscreenSurface()`, `nativeResource*()`, `m_eglDisplay`, `m_supportsThreading`.
- **Dependencies:** EGL APIs, Wayland display handle, Qt EGL helpers (`QEGLPlatformContext`, `QEGLPbuffer`, format/config helpers), `QWaylandGLContext`, `QWaylandEglWindow`.
- **Integration role:** Central bridge between Qt Wayland client abstractions and EGL primitives.
- **Risks:** Runtime behavior depends on EGL extension matrix and env vars (`EGL_PLATFORM`, `QT_OPENGL_NO_SANITY_CHECK`); `eglTerminate` called in destructor regardless of earlier init path; context downcasts assume expected concrete type.
- **Study notes:** Initialization path has layered fallback: `eglGetPlatformDisplay` (if configured) -> `eglGetPlatformDisplayEXT` (if extensions) -> legacy `eglGetDisplay` with optional `EGL_PLATFORM=wayland`.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/wayland-egl/qwaylandeglclientbufferintegration_p.h`
- **Purpose:** Interface declaration for the integration class.
- **Important symbols/config:** Overrides for validity, threading support, window/context/offscreen creation, native resource access; `eglDisplay()` accessor.
- **Dependencies:** `QWaylandClientBufferIntegration` private API, EGL types via local include.
- **Integration role:** Contract used by plugin/factory and Wayland platform code.
- **Risks:** Private header/API (internal stability expectations, not public ABI).
- **Study notes:** Internal state is compact: `m_display`, `m_eglDisplay`, `m_supportsThreading`.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/wayland-egl/qwaylandeglinclude_p.h`
- **Purpose:** Shared low-level include shim for EGL + Wayland types/prototypes.
- **Important symbols/config:** `EGL_EGLEXT_PROTOTYPES` enabled before including Qt EGL header.
- **Dependencies:** `wayland-client-core.h`, `wayland-egl-core.h`, `QtGui/private/qt_egl_p.h`, C `string.h`.
- **Integration role:** Ensures consistent EGL extension prototype visibility across translation units.
- **Risks:** Include-order sensitivity; changing this can break symbol declarations subtly.
- **Study notes:** `qwaylandglcontext_p.h` explicitly requires this first.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/wayland-egl/qwaylandeglwindow.cpp`
- **Purpose:** EGL-backed Wayland window/surface lifecycle and decoration content FBO handling.
- **Important symbols/config:** `createSurface()`, `updateSurfaceSize()`, `invalidateSurface()`, `contentFBO()`, `m_eglSurfaceLock`, `m_bufferSizeLock`, env `QT_WAYLAND_DISABLE_RESIZECHECK`.
- **Dependencies:** Wayland EGL window APIs (`wl_egl_window_*`), EGL surface APIs, Qt window/surface internals, `QOpenGLFramebufferObject`.
- **Integration role:** Per-window native surface manager used by GL context during `makeCurrent`/swap.
- **Risks:** Multi-threaded render/main-thread coordination is lock-sensitive; resize/invalid-size paths are critical; decoration FBO lifetime must track surface invalidation.
- **Study notes:** Keeps dual size state (`m_bufferSize` vs `m_appliedBufferSize`) to coordinate cross-thread resizing safely.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/wayland-egl/qwaylandeglwindow_p.h`
- **Purpose:** Private class declaration for EGL Wayland window wrapper.
- **Important symbols/config:** Window type override (`Egl`), explicit surface/FBO APIs, `needToUpdateContentFBO()`, synchronization primitives.
- **Dependencies:** `QWaylandWindow` private base, client buffer integration header, EGL/GL types.
- **Integration role:** Defines per-window interface consumed by `QWaylandGLContext`.
- **Risks:** `mutable` members used from const methods increase concurrency audit burden.
- **Study notes:** Encapsulates both native surface handle and decoration composition state.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/wayland-egl/qwaylandglcontext.cpp`
- **Purpose:** EGL platform context implementation for Wayland windows/offscreen surfaces, including swap path and decoration compositing.
- **Important symbols/config:** `QWaylandGLContext::{initialize,makeCurrent,swapBuffers,doneCurrent,runGLChecks}`, `DecorationsBlitter`, env vars `QT_WAYLAND_FORCE_NONBLOCKING_SWAP_SUPPORT`, `QT_WAYLAND_ENABLE_DONECURRENT_WORKAROUND`.
- **Dependencies:** Qt EGL platform context internals, Wayland display/window/subsurface internals, OpenGL shader/buffer/functions stack, Wayland EGL window/surface APIs.
- **Integration role:** Execution-time heart of GL rendering on Wayland-EGL: binds API per thread, ensures valid wl_egl_window, handles resizing, swaps, and optional decoration blit.
- **Risks:** Highly stateful and thread-sensitive (`eglBindAPI`, current context/surface save-restore, surface recreation on 0x0); GPU/vendor-specific workarounds imply platform fragility; non-blocking swap emulation can impact responsiveness.
- **Study notes:** Decoration rendering uses a separate EGL context to avoid mutating app GL state; for decorated windows, content is rendered into FBO then blitted with decoration image.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/wayland-egl/qwaylandglcontext_p.h`
- **Purpose:** Private declaration of Wayland-specific EGL platform context.
- **Important symbols/config:** Tracks `m_decorationsContext`, `m_blitter`, `m_supportNonBlockingSwap`, `m_api`, temporary offscreen `wl_surface`/`wl_egl_window`, reconnection watcher.
- **Dependencies:** `QEGLPlatformContext`, Wayland display private API, platform OpenGL context interfaces.
- **Integration role:** Defines extension points overriding Qt EGL base behavior for Wayland specifics.
- **Risks:** Internal/private API coupling to multiple Qt private headers can break with upstream refactors.
- **Study notes:** Header structure mirrors the `.cpp` lifecycle: init/setup, makeCurrent/doneCurrent, swap, temporary offscreen support.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/wayland-egl/wayland-egl.json`
- **Purpose:** Plugin discovery key manifest.
- **Important symbols/config:** `"Keys": ["wayland-egl"]`.
- **Dependencies:** Consumed by `Q_PLUGIN_METADATA` in `main.cpp`.
- **Integration role:** Enables Qt plugin loader to match and instantiate this backend by key.
- **Risks:** Key mismatch would silently break backend discovery/selection.
- **Study notes:** Single-key manifest; no extra plugin options encoded here.

