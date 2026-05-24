# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/wl-shell/qwaylandwlshellintegration.cpp

Source group: `group-014625-d6b04628bb6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/wl-shell/CMakeLists.txt`

- Purpose: Builds the deprecated Wayland `wl-shell` client integration as an internal Qt module plus a loadable shell-integration plugin.
- Important symbols/configuration:
  - `qt_internal_add_module(WlShellIntegrationPrivate)` with `CONFIG_MODULE_NAME wl_shell_integration`, `INTERNAL_MODULE`.
  - Sources: `qwaylandwlshellintegration*`, `qwaylandwlshellsurface*`.
  - Plugin target: `qt_internal_add_plugin(QWaylandWlShellIntegrationPlugin)` with `OUTPUT_NAME wl-shell-plugin`, `PLUGIN_TYPE wayland-shell-integration`.
  - Conditional link: `XKB::XKB` when `QT_FEATURE_xkbcommon`.
- Dependencies:
  - `Qt::GuiPrivate`, `Qt::WaylandClientPrivate`, `Wayland::Client`, optional `XKB::XKB`.
- Integration role: Produces the plugin artifact Qt Wayland loads for key `wl-shell`, wiring plugin entrypoint (`main.cpp`) to internal surface/integration classes.
- Risks:
  - Private/internal Qt APIs (`*Private`) increase upgrade fragility.
  - Deprecated protocol path kept alive; compatibility burden.
- Study notes:
  - `wl-shell.json` is not listed in `SOURCES` here but referenced by plugin metadata and qmake conversion comments.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/wl-shell/main.cpp`

- Purpose: Plugin factory entrypoint for the `wl-shell` shell integration.
- Important symbols/configuration:
  - `QWaylandWlShellIntegrationPlugin : QWaylandShellIntegrationPlugin`.
  - `Q_PLUGIN_METADATA(... FILE "wl-shell.json")`.
  - `create(const QString &key, const QStringList &paramList)` ignores args and returns `new QWaylandWlShellIntegration()`.
- Dependencies:
  - `qwaylandwlshellintegration_p.h`, `qwaylandshellintegrationplugin_p.h`.
- Integration role: Bridges Qt plugin loader and concrete `QWaylandWlShellIntegration` implementation.
- Risks:
  - Ignores `key/paramList`; no runtime validation/customization at this layer.
- Study notes:
  - `main.moc` include indicates Qt meta-object/plugin metadata generation is required.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/wl-shell/qwaylandwlshellintegration.cpp`

- Purpose: Implements protocol-level shell integration object (`wl_shell`) and shell-surface creation.
- Important symbols/configuration:
  - Constructor warns `wl-shell` is deprecated; recommends `xdg-shell` and env `QT_WAYLAND_SHELL_INTEGRATION`.
  - Destructor destroys `wl_shell` object if present.
  - `createShellSurface(...)` creates `QWaylandWlShellSurface`.
  - `nativeResourceForWindow("wl_shell_surface", ...)` exposes raw `wl_shell_surface*`.
- Dependencies:
  - `QWaylandWindow`, `QWaylandDisplay`, `QWaylandWlShellSurface`, Wayland C API via generated wrappers.
- Integration role: Adapter between Qt windowing internals and legacy `wl_shell` protocol global.
- Risks:
  - Returns raw native pointer; caller misuse/lifetime bugs possible.
  - `static_cast<QWaylandWindow *>(window->handle())` assumes Wayland handle type.
- Study notes:
  - This is the protocol-global side; per-window behavior lives in `qwaylandwlshellsurface.cpp`.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/wl-shell/qwaylandwlshellintegration_p.h`

- Purpose: Private class declaration for `QWaylandWlShellIntegration`.
- Important symbols/configuration:
  - Inherits `QWaylandShellIntegrationTemplate<QWaylandWlShellIntegration>` and `QtWayland::wl_shell`.
  - Overrides `createShellSurface` and `nativeResourceForWindow`.
  - Marked `Q_WAYLANDCLIENT_EXPORT`; header explicitly warns “not part of Qt API”.
- Dependencies:
  - Private Wayland client headers: `qwayland-wayland.h`, `qwaylandshellintegration_p.h`.
- Integration role: Defines the class contract used by plugin factory and module implementation.
- Risks:
  - Private ABI/API instability by design.
- Study notes:
  - Empty `private:` block suggests minimal class-local state; behavior mainly in base classes/protocol wrapper.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/wl-shell/qwaylandwlshellsurface.cpp`

- Purpose: Implements per-window `wl_shell_surface` behavior (toplevel/transient/popup, move/resize, configure/state handling).
- Important symbols/configuration:
  - Constructor chooses role:
    - popup via `setPopup(...)`,
    - transient via `updateTransientParent(...)`,
    - else toplevel via `setTopLevel()`.
  - `requestWindowStates(...)` drives maximize/fullscreen/toplevel transitions; warns minimization unsupported on `wl-shell`.
  - `applyConfigure()` reconciles `m_pending` vs `m_applied`, updates size/state, handles resize offsets for top/left edges.
  - Event callbacks:
    - `shell_surface_ping` -> `pong`.
    - `shell_surface_configure` updates pending size/edges then schedules apply.
    - `shell_surface_popup_done` posts `QCloseEvent`.
- Dependencies:
  - Core Wayland Qt client internals: window, display, input device, decorations, screen.
  - Qt event system (`QCoreApplication`, `QCloseEvent`), logging (`lcQpaWayland`).
- Integration role: Central window-management shim translating Qt window semantics to legacy `wl_shell_surface` protocol calls.
- Risks:
  - Input-device/serial dependence for popup/move/resize can fail if device state is absent.
  - Geometry math for transient/popup placement depends on decoration margins and parent validity.
  - Legacy protocol limitations (no minimize) can diverge from app expectations.
- Study notes:
  - Maintains `pending/applied` state “for similarity” with other shell impls, not because wl-shell requires it.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/wl-shell/qwaylandwlshellsurface_p.h`

- Purpose: Private class definition for `QWaylandWlShellSurface`.
- Important symbols/configuration:
  - Inherits `QWaylandShellSurface` and `QtWayland::wl_shell_surface`, with `Q_OBJECT`.
  - Public API overrides: `resize`, `move`, `setTitle`, `setAppId`, `applyConfigure`, `wantsDecorations`, `surfaceRole`.
  - Protected override: `requestWindowStates`.
  - Private helpers: `convertToResizeEdges`, `setTopLevel`, `updateTransientParent`, `setPopup`.
  - State fields: `m_applied`, `m_pending`, `m_normalSize`, `m_extendedWindow` (unused in shown cpp).
- Dependencies:
  - Private Qt Wayland client headers and `QSize`; forward decls for window/input/extended surface.
- Integration role: Declares the per-window shell-surface contract consumed by `QWaylandWindow` and integration class.
- Risks:
  - Raw pointers (`m_window`, `m_extendedWindow`) rely on external lifetime discipline.
  - Header guard comments/names are slightly inconsistent (`QWAYLANDWLSHELLSURFACE_H` vs closing comment text), low functional risk but maintenance noise.
- Study notes:
  - `surfaceRole()` returns `object()` in `std::any`, likely used for native-role plumbing across shell backends.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/wl-shell/wl-shell.json`

- Purpose: Declares plugin key used by Qt plugin discovery/selection.
- Important symbols/configuration:
  - `"Keys": ["wl-shell"]`.
- Dependencies:
  - Referenced by `Q_PLUGIN_METADATA(... FILE "wl-shell.json")` in `main.cpp`.
- Integration role: Enables selecting this backend when shell integration key is `wl-shell`.
- Risks:
  - Key mismatch would break runtime plugin resolution.
- Study notes:
  - Minimal metadata; behavior is entirely in compiled plugin code.

