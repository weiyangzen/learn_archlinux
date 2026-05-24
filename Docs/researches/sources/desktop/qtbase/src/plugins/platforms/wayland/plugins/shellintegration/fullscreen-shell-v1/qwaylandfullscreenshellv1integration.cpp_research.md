# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/fullscreen-shell-v1/qwaylandfullscreenshellv1integration.cpp

Source group: `group-014624-a9b5904e58b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/fullscreen-shell-v1/CMakeLists.txt`
- **Purpose**: Builds and registers the Wayland shell-integration plugin `QWaylandFullScreenShellV1IntegrationPlugin`.
- **Important symbols/configuration**:
  - `qt_internal_add_plugin(...)` with `OUTPUT_NAME fullscreen-shell-v1`
  - `PLUGIN_TYPE wayland-shell-integration` (discovery category in Qt Wayland plugin system)
  - `qt6_generate_wayland_protocol_client_sources(...)` from `fullscreen-shell-unstable-v1.xml`
  - `QT_LICENSE_ID QT_COMMERCIAL_OR_LGPL3`
- **Dependencies**:
  - Qt libs: `Qt::Core`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::WaylandClientPrivate`
  - Wayland client lib: `Wayland::Client`
  - Protocol XML under Qt’s bundled Wayland 3rdparty tree
- **Integration role**: Connects protocol codegen + plugin binary metadata so runtime can load this shell integration by key.
- **Risks**:
  - Protocol is explicitly unstable (`fullscreen-shell-unstable-v1.xml`), so compositor compatibility can vary.
  - Private Qt modules (`GuiPrivate`, `WaylandClientPrivate`) imply tighter coupling to Qt internals.
- **Study notes**: The generated header `qwayland-fullscreen-shell-unstable-v1.h` used later comes from this CMake codegen step.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/fullscreen-shell-v1/fullscreen-shell-v1.json`
- **Purpose**: Declares plugin key metadata.
- **Important symbols/configuration**:
  - `"Keys": ["fullscreen-shell-v1"]`
- **Dependencies**: Consumed by `Q_PLUGIN_METADATA(... FILE "fullscreen-shell-v1.json")` in `main.cpp`.
- **Integration role**: Enables Qt plugin loader/factory lookup by key string.
- **Risks**:
  - Key mismatch with factory logic or runtime config would make plugin undiscoverable.
- **Study notes**: This key must stay aligned with `create()` key comparison in `main.cpp`.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/fullscreen-shell-v1/main.cpp`
- **Purpose**: Implements plugin entry point and factory creation logic.
- **Important symbols/configuration**:
  - `QWaylandFullScreenShellV1IntegrationPlugin : QWaylandShellIntegrationPlugin`
  - `Q_PLUGIN_METADATA(IID ... FILE "fullscreen-shell-v1.json")`
  - `create(const QString &key, const QStringList &paramList)` returns integration only for `"fullscreen-shell-v1"`
- **Dependencies**:
  - Qt plugin system + `QWaylandShellIntegrationPlugin` private API
  - `QWaylandFullScreenShellV1Integration` concrete integration class
- **Integration role**: Runtime bridge from plugin key to instantiated shell integration object.
- **Risks**:
  - Ignores `paramList` entirely; no runtime tuning path here.
  - Exact string match on key; no aliases/fallbacks.
- **Study notes**: Minimal factory; behavior is intentionally binary (recognized key vs `nullptr`).

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/fullscreen-shell-v1/qwaylandfullscreenshellv1integration.cpp`
- **Purpose**: Implements shell integration lifecycle and shell-surface creation.
- **Important symbols/configuration**:
  - Constructor uses `QWaylandShellIntegrationTemplate(1)` (binds protocol global version 1)
  - Destructor calls `release()` when `isActive()`
  - `createShellSurface(QWaylandWindow *)` creates `QWaylandFullScreenShellV1Surface`
- **Dependencies**:
  - Templated Qt Wayland shell integration base
  - Surface implementation class
- **Integration role**: Owns protocol object and produces per-window shell surface adapters.
- **Risks**:
  - Lifecycle correctness depends on base-template active/bind semantics.
  - Version fixed at 1; no negotiation flexibility shown here.
- **Study notes**: This class is the core integration object returned by plugin factory.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/fullscreen-shell-v1/qwaylandfullscreenshellv1integration.h`
- **Purpose**: Declares the integration class and protocol inheritance structure.
- **Important symbols/configuration**:
  - `QWaylandFullScreenShellV1Integration` inherits:
    - `QWaylandShellIntegrationTemplate<QWaylandFullScreenShellV1Integration>`
    - `QtWayland::zwp_fullscreen_shell_v1` (generated protocol wrapper)
  - Declares `createShellSurface(...)` override
- **Dependencies**:
  - Wayland core headers
  - Qt Wayland private headers
  - Generated protocol header `qwayland-fullscreen-shell-unstable-v1.h`
- **Integration role**: Combines Qt shell integration interface with concrete Wayland protocol client object.
- **Risks**:
  - Reliance on private Qt headers limits API stability guarantees.
- **Study notes**: Dual inheritance pattern is typical in Qt Wayland protocol bindings.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/fullscreen-shell-v1/qwaylandfullscreenshellv1surface.cpp`
- **Purpose**: Creates and presents a fullscreen-shell surface for a `QWaylandWindow`.
- **Important symbols/configuration**:
  - Constructor stores `m_shell`, `m_window`
  - Resolves output via `m_window->waylandScreen()->output()`
  - Calls `m_shell->present_surface(..., present_method_default, output)`
- **Dependencies**:
  - `QWaylandWindow`, `QWaylandScreen`, Wayland output handle
  - Generated protocol method `present_surface`
- **Integration role**: Immediate protocol-side presentation call when shell surface object is constructed.
- **Risks**:
  - If screen/output is null, behavior depends on compositor handling of null output.
  - Uses default presentation method only; no alternate mode selection.
- **Study notes**: No additional state machine here; constructor performs the key protocol action.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/fullscreen-shell-v1/qwaylandfullscreenshellv1surface.h`
- **Purpose**: Declares shell-surface adapter class for fullscreen-shell-v1.
- **Important symbols/configuration**:
  - Inherits `QWaylandShellSurface`
  - `surfaceRole()` override returns `m_shell->object()` as `std::any`
  - Stores raw pointers to shell protocol object and window
- **Dependencies**:
  - Qt Wayland client globals/private shell/window headers
  - Generated fullscreen-shell protocol header
- **Integration role**: Provides Qt-side shell-surface identity/role mapping backed by protocol object.
- **Risks**:
  - Raw-pointer lifetime assumptions (shell/window must outlive usage).
  - `surfaceRole()` depends on valid `m_shell`; no null guard in override.
- **Study notes**: Very thin wrapper; responsibility is mostly role exposure and constructor-side setup done in `.cpp`.

