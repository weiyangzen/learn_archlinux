# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/shm-emulation-server/shmserverbufferintegration.cpp

Source group: `group-014620-934adab419bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/shm-emulation-server/CMakeLists.txt`

- **Purpose**: Builds a Qt Wayland client-side graphics-integration plugin named `shm-emulation-server` (`ShmServerBufferPlugin` target).
- **Important symbols/config**:
  - `qt_internal_add_plugin(...)` with `PLUGIN_TYPE wayland-graphics-integration-client`.
  - `OUTPUT_NAME shm-emulation-server` must match plugin key/selection path.
  - `qt6_generate_wayland_protocol_client_sources(...)` generates client stubs from:
    - `server-buffer-extension.xml`
    - `shm-emulation-server-buffer.xml`
- **Dependencies**:
  - Qt libs: `Qt::Core`, `Qt::Gui`, `Qt::OpenGL`, `Qt::WaylandClientPrivate`.
  - Wayland client lib: `Wayland::Client`.
- **Integration role**: Declares this module as a loadable Wayland hardware-integration backend and wires protocol codegen required by `QtWayland::qt_shm_emulation_server_buffer`.
- **Risks/notes**:
  - Uses private Qt Wayland APIs (`Qt::WaylandClientPrivate`), so ABI/API stability risk across Qt versions.
  - `.pro` ignored keys indicate migration from qmake; JSON metadata file still required for runtime plugin key mapping.

---

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/shm-emulation-server/main.cpp`

- **Purpose**: Plugin entrypoint/factory for creating the integration object.
- **Important symbols/config**:
  - `ShmServerBufferPlugin : QWaylandServerBufferIntegrationPlugin`.
  - `Q_PLUGIN_METADATA(... FILE "shm-emulation-server.json")`.
  - `create(const QString&, const QStringList&)` returns `new ShmServerBufferIntegration()`.
- **Dependencies**:
  - `qwaylandserverbufferintegrationplugin_p.h` (private plugin interface).
  - Local `shmserverbufferintegration.h`.
- **Integration role**: Runtime discovery/load unit; Qt plugin loader resolves metadata IID/key and instantiates integration.
- **Risks/notes**:
  - Ignores `system` and `paramList`; no runtime configuration path here.
  - Lifetime ownership delegated to Qt plugin/system loader conventions.

---

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/shm-emulation-server/shm-emulation-server.json`

- **Purpose**: Declares plugin lookup key.
- **Important symbols/config**:
  - `"Keys": ["shm-emulation-server"]`.
- **Integration role**: Key used by Wayland/Qt plugin selection to map requested backend name to this plugin.
- **Risks/notes**:
  - Key mismatch with build output or runtime config would make plugin undiscoverable.

---

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/shm-emulation-server/shmserverbufferintegration.cpp`

- **Purpose**: Implements shared-memory-backed server buffer objects and Wayland protocol event handling.
- **Important symbols/config**:
  - `createTextureFromShm(...)`: attaches `QSharedMemory`, maps protocol format to `QImage::Format`, creates `QOpenGLTexture`.
  - `ShmServerBuffer::toOpenGlTexture()`: lazy texture creation/caching.
  - `ShmServerBufferIntegration::initialize(...)`: registers Wayland global listener.
  - `wlDisplayHandleGlobal(...)`: binds `qt_shm_emulation_server_buffer` global at version `1`.
  - `shm_emulation_server_buffer_server_buffer_created(...)`: constructs `ShmServerBuffer`, stores via `qt_server_buffer_set_user_data`.
- **Dependencies**:
  - Qt: `QSharedMemory`, `QImage`, `QOpenGLTexture`, `QOpenGLContext`, Wayland private display/buffer APIs.
  - Generated Wayland wrapper methods from protocol XML.
- **Integration role**: Bridges compositor-provided shm buffer descriptors (`key`, size, stride, format) into client-side GL textures consumable by Qt rendering.
- **Risks**:
  - Potential resource leak: no explicit deletion path shown for `QOpenGLTexture* m_texture`.
  - `QSharedMemory` attach/lock failure only logs warnings; caller gets `nullptr` texture.
  - Format handling is narrow (`RGBA32`, `A8` known); unknown formats default to RGBA with warning.
  - Warns but still creates texture without current GL context, which may fail/behave unexpectedly.
  - Concurrency/lifetime assumptions around shared memory segment validity are implicit.
- **Study notes**:
  - Track where `qt_server_buffer` user data is destroyed to validate buffer/texture cleanup.
  - Verify compositor/client agreement on `bytes_per_line` and format enum values from protocol.

---

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/hardwareintegration/shm-emulation-server/shmserverbufferintegration.h`

- **Purpose**: Declares buffer object and integration class for shm emulation protocol.
- **Important symbols/config**:
  - `ShmServerBuffer : QWaylandServerBuffer` with overridden `toOpenGlTexture()`.
  - Stores `m_key` (shared memory key), `m_bpl`, lazy `m_texture`.
  - `ShmServerBufferIntegration : QWaylandServerBufferIntegration, QtWayland::qt_shm_emulation_server_buffer`.
  - Overrides:
    - `initialize(QWaylandDisplay*)`
    - `serverBuffer(qt_server_buffer*)`
    - protocol callback `...server_buffer_created(...)`
  - Static registry callback `wlDisplayHandleGlobal(...)`.
- **Dependencies**:
  - Private headers: `qwayland-wayland.h`, `qwaylandserverbufferintegration_p.h`, `qwaylanddisplay_p.h`.
  - Generated protocol header: `qwayland-shm-emulation-server-buffer.h`.
- **Integration role**: Type contract tying Qt Wayland server-buffer abstraction to generated protocol client implementation.
- **Risks/notes**:
  - Heavy reliance on Qt private headers/protocol-generated types increases upgrade fragility.
  - Raw pointer members (`m_texture`, `m_display`) imply ownership/lifetime discipline must be enforced externally.

