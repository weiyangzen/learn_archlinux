# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/libhybris-egl-server/libhybriseglserverbufferintegration.cpp

Source group: `group-014619-8136738b9575`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `CMakeLists.txt`
- **Purpose:** Builds Wayland client-side hardware integration plugin `LibHybrisEglServerBufferPlugin` (`OUTPUT_NAME libhybris-egl-server`).
- **Important config/symbols:**  
  - `PLUGIN_TYPE wayland-graphics-integration-client`  
  - Links `EGL::EGL`, `Qt::Core`, `Qt::Gui`, `Qt::WaylandClientPrivate`, `Wayland::Client`.
  - Generates Wayland client protocol code from `libhybris-egl-server-buffer.xml`.
- **Dependencies:** Qt Wayland private APIs + EGL + Wayland client libs + generated protocol stubs.
- **Integration role:** Declares this as a loadable Qt plugin in the Wayland graphics integration path.
- **Risks:** Uses private Qt modules (`Qt::WaylandClientPrivate`), so ABI/API stability is weaker across Qt versions.
- **Study notes:** Protocol XML is central; behavior in `.cpp/.h` depends on generated interfaces from this step.

### `libhybris-egl-server.json`
- **Purpose:** Plugin metadata key registration.
- **Important config/symbols:** `"Keys": ["libhybris-egl-server"]`.
- **Dependencies:** Consumed by `Q_PLUGIN_METADATA` in `main.cpp`.
- **Integration role:** Key used by Qt plugin factory lookup for server-buffer integration backend selection.
- **Risks:** Key mismatch with runtime selection string would make plugin undiscoverable.
- **Study notes:** Keep key synchronized with any runtime config/env selecting Wayland buffer integration.

### `libhybriseglserverbufferintegration.cpp`
- **Purpose:** Implements libhybris-backed Wayland server-buffer import and GL texture binding.
- **Important symbols/configuration:**
  - `LibHybrisServerBuffer`: stores fd/int metadata, creates EGL image, exposes `toOpenGlTexture()`.
  - `libhybris_buffer_add_fd()`: waits for all fds, maps protocol format -> hybris pixel format, calls `eglHybrisCreateRemoteBuffer`, then `eglCreateImageKHR`.
  - `LibHybrisEglServerBufferIntegration::initializeEgl()`: resolves EGL/GL extension entry points dynamically.
  - Registry hook `wlDisplayHandleGlobal()` binds `qt_libhybris_egl_server_buffer` global (version `1`).
  - `server_buffer_created` callback wires Wayland object to `QWaylandServerBuffer` via `qt_server_buffer_set_user_data`.
- **Dependencies:** Wayland protocol-generated classes, Qt Wayland display/registry internals, EGL KHR image, GL OES EGL image, hybris native buffer extensions.
- **Integration role:** Runtime bridge from compositor-provided shared buffers (fds + metadata) to client OpenGL textures.
- **Risks:**
  - `initializeEgl()` sets `m_egl_initialized = true` before successful completion, preventing clean retry after partial failure.
  - `toOpenGlTexture()` proceeds even without current GL context (warns only).
  - `m_texture` is heap-allocated and not deleted in shown destructor (possible lifetime/leak concern unless managed elsewhere).
  - FD ownership/closure is not explicit; potential descriptor lifetime ambiguity.
  - Limited format handling (only RGBA32 path; unknown defaults silently to RGBA8888 with warning).
- **Study notes:** Trace generated protocol events for fd delivery ordering; verify whether protocol/libhybris transfers fd ownership.

### `libhybriseglserverbufferintegration.h`
- **Purpose:** Declares plugin integration classes and inline wrappers around dynamically loaded EGL/hybris functions.
- **Important symbols/configuration:**
  - Fallback typedefs for `EGL_KHR_image`, `GL_OES_EGL_image`, `EGL_HYBRIS_native_buffer` if headers lack them.
  - `LibHybrisServerBuffer` derives from `QWaylandServerBuffer` + generated `qt_libhybris_buffer`.
  - `LibHybrisEglServerBufferIntegration` derives from `QWaylandServerBufferIntegration` + generated `qt_libhybris_egl_server_buffer`.
  - Inline wrappers: `eglCreateImageKHR`, `eglDestroyImageKHR`, `glEGLImageTargetTexture2DOES`, `eglHybrisCreateRemoteBuffer`.
- **Dependencies:** Qt Wayland private headers, EGL/EGL extensions, generated Wayland protocol header `qwayland-libhybris-egl-server-buffer.h`.
- **Integration role:** Contract layer between Qt Wayland plugin API and libhybris EGL buffer import mechanics.
- **Risks:**
  - Wrapper behavior depends on prior `initializeEgl`; unresolved pointers only warn at runtime.
  - Heavy use of private Qt headers increases fragility across Qt updates.
- **Study notes:** Good checkpoint for understanding object model and callback flow before diving into implementation details.

### `main.cpp`
- **Purpose:** Declares and exports the Qt plugin class.
- **Important symbols/configuration:**
  - `LibHybrisEglServerBufferPlugin : QWaylandServerBufferIntegrationPlugin`.
  - `Q_PLUGIN_METADATA(... FILE "libhybris-egl-server.json")`.
  - `create(...)` returns `new LibHybrisEglServerBufferIntegration()`.
- **Dependencies:** Qt plugin system + Wayland server buffer integration plugin interface.
- **Integration role:** Entry point loaded by Qt to instantiate this backend.
- **Risks:** `create()` ignores `system` and `paramList`; no runtime parameterization/validation.
- **Study notes:** Behavior is entirely delegated to integration class; this file is mostly registration glue.

