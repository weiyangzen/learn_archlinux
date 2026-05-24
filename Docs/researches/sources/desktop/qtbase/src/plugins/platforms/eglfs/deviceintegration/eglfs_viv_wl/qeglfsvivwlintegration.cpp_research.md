# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_viv_wl/qeglfsvivwlintegration.cpp

Source group: `group-014575-ef7b83ed86ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_viv_wl/CMakeLists.txt`
**Purpose**
- Declares and builds the `QEglFSVivWaylandIntegrationPlugin` Qt plugin for EGLFS device integration on Vivante + Wayland server stack.

**Important symbols/configuration**
- `qt_internal_add_plugin(...)` with:
- `OUTPUT_NAME qeglfs-viv-wl-integration`
- `PLUGIN_TYPE egldeviceintegrations`
- `SOURCES`: integration class + plugin entrypoint.
- `DEFINES`: `EGL_API_FB=1`, `LINUX=1` (enables Vivante fb API code paths).
- `INCLUDE_DIRECTORIES ../../api` (shared EGLFS integration API headers).

**Dependencies**
- `Wayland::Server`
- `Qt::Core`, `Qt::CorePrivate`
- `Qt::Gui`, `Qt::GuiPrivate`
- `Qt::EglFSDeviceIntegrationPrivate`

**Integration role**
- Registers this backend as a loadable EGLFS device integration plugin in Qt’s platform plugin ecosystem.

**Risks**
- Relies on private Qt modules (`*Private`), which are less ABI-stable across Qt versions.
- Build/link failure risk if Wayland server or Vivante-specific headers/libs are unavailable.

**Study notes**
- Track where `egldeviceintegrations` are discovered/selected at runtime to understand plugin selection precedence.

---

### FILE: `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_viv_wl/eglfs_viv_wl.json`
**Purpose**
- Provides plugin metadata key for runtime lookup.

**Important symbols/configuration**
- `"Keys": [ "eglfs_viv_wl" ]`

**Dependencies**
- Consumed by `Q_PLUGIN_METADATA(... FILE "eglfs_viv_wl.json")` in plugin entrypoint.

**Integration role**
- Enables selecting this integration via EGLFS device integration key matching.

**Risks**
- Key mismatch with user/runtime selection would make plugin effectively unreachable.

**Study notes**
- Cross-check against env/config mechanism used by EGLFS to pick integration keys.

---

### FILE: `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_viv_wl/qeglfsvivwlintegration.cpp`
**Purpose**
- Implements Vivante+Wayland-specific EGLFS device integration lifecycle, display/window creation, and screen geometry query.

**Important symbols/configuration**
- `platformInit()`:
- Calls base `QEglFSDeviceIntegration::platformInit()`.
- Environment logic:
- If `FB_MULTI_BUFFER` is unset and `QT_EGLFS_IMX6_NO_FB_MULTI_BUFFER` is unset, sets `FB_MULTI_BUFFER=2` and warns.
- Creates Wayland display via `wl_display_create()`.
- Creates native Vivante display via `fbGetDisplay(mWaylandDisplay)`.
- Reads geometry via `fbGetDisplayGeometry(...)` into `mScreenSize`.
- `platformDestroy()`: `wl_display_destroy(mWaylandDisplay)`.
- `createNativeWindow(...)`: `fbCreateWindow(...)`.
- `destroyNativeWindow(...)`: `fbDestroyWindow(window)`.
- `platformDisplay()`, `screenSize()`, `wlDisplay()` expose internal handles/state.

**Dependencies**
- Vivante EGL extensions/API: `<EGL/eglvivante.h>` (`fbGetDisplay`, `fbCreateWindow`, etc.).
- Wayland server: `<wayland-server.h>`.
- Qt EGLFS integration base class APIs.

**Integration role**
- Bridge layer from Qt EGLFS abstractions to Vivante framebuffer-native primitives while embedding a Wayland display handle.

**Risks**
- No explicit null/error checks after `wl_display_create()`, `fbGetDisplay()`, `fbCreateWindow()`, or geometry query.
- `platformDestroy()` assumes `mWaylandDisplay` validity; double-destroy/partial-init paths could be fragile.
- Environment-variable mutation in-process may have side effects for callers expecting full external control.
- `mNativeDisplay`/`mWaylandDisplay` are not visibly initialized in constructor here; correctness depends on call order guarantees.

**Study notes**
- Validate lifecycle order guarantees from `QEglFSDeviceIntegration` manager.
- Confirm expected semantics of `EGL_API_FB` and Vivante fb API in current target BSP/driver versions.

---

### FILE: `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_viv_wl/qeglfsvivwlintegration.h`
**Purpose**
- Declares `QEglFSVivWaylandIntegration`, a concrete `QEglFSDeviceIntegration` implementation.

**Important symbols/configuration**
- Overrides:
- `platformInit`, `platformDestroy`
- `screenSize`
- `createNativeWindow`, `destroyNativeWindow`
- `platformDisplay`
- `wlDisplay`
- State members:
- `QSize mScreenSize`
- `EGLNativeDisplayType mNativeDisplay`
- `wl_display *mWaylandDisplay`

**Dependencies**
- `private/qeglfsdeviceintegration_p.h`
- Forward declaration of `wl_display`.

**Integration role**
- Contract boundary between Qt’s EGLFS plugin interface and Vivante/Wayland-specific backend implementation.

**Risks**
- Raw native handles/pointers with manual lifecycle management.
- Member initialization not shown in header; safety relies on disciplined init/destroy flow.

**Study notes**
- Inspect whether default constructor exists elsewhere and whether members are zero-initialized defensively.

---

### FILE: `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_viv_wl/qeglfsvivwlmain.cpp`
**Purpose**
- Defines the Qt plugin entry class that instantiates the integration object.

**Important symbols/configuration**
- `QEglFSVivWaylandIntegrationPlugin : QEglFSDeviceIntegrationPlugin`
- `Q_PLUGIN_METADATA(IID ... FILE "eglfs_viv_wl.json")`
- `create()` returns `new QEglFSVivWaylandIntegration`.
- Includes generated MOC file `qeglfsvivwlmain.moc`.

**Dependencies**
- Qt plugin system (`Q_OBJECT`, metadata IID).
- `qeglfsvivwlintegration.h`.

**Integration role**
- Runtime factory registration point enabling Qt to load this backend dynamically.

**Risks**
- Metadata IID/key mismatches would break discoverability.
- Factory always heap-allocates; ownership must be correctly managed by Qt plugin framework (expected, but implicit).

**Study notes**
- Compare with sibling EGLFS integration plugins to confirm consistent factory patterns and key naming conventions.

