# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandshellintegrationfactory_p.h

Source group: `group-014628-12304c9fbfb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandclientshellapi_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandclientshellapi_p.h)
- Purpose: Aggregator header exposing the client-shell extension surface for Wayland shell integrations.
- Important symbols/configuration: Re-exports `QWaylandShellSurface`, `QWaylandShellIntegration`, `QWaylandShellIntegrationPlugin`; includes explicit warning that this is private implementation detail, plus note that source compatibility is supported but ABI compatibility may break.
- Dependencies: Includes three private QtWaylandClient headers.
- Integration role: Single include point for plugin/extension authors implementing client-side shell protocols.
- Risks: Consumers may incorrectly treat it as stable public API; ABI break risk is explicitly documented.
- Study notes: Distinguish between “not Qt API” warning and the narrower “supported API for shell extensions” promise.

### [sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandshellintegration.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandshellintegration.cpp)
- Purpose: Implements base-class non-inline logic for shell integration.
- Important symbols/configuration: `QWaylandShellIntegration::~QWaylandShellIntegration() = default;` with ABI-preservation comment (“must stay empty until Qt 7”); `wlSurfaceForWindow()` delegates to `QWaylandWindow::wlSurface()`.
- Dependencies: `qwaylandshellintegration_p.h`, `qwaylanddisplay_p.h`, `qwaylandwindow_p.h`.
- Integration role: Central helper to bridge Qt window objects to raw Wayland `wl_surface*`.
- Risks: Raw pointer exposure (`wl_surface*`) relies on caller respecting window/surface lifetime.
- Study notes: The destructor comment is an ABI maintenance breadcrumb tied to earlier inline behavior.

### [sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandshellintegration_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandshellintegration_p.h)
- Purpose: Defines the core shell-integration interface and template helper for Wayland protocol extensions.
- Important symbols/configuration:  
  - `QWaylandShellIntegration` abstract API: `initialize()`, `createShellSurface()`, `nativeResourceForWindow()`, `wlSurfaceForWindow()`.  
  - `QWaylandShellIntegrationTemplate<T>` mixes `QWaylandClientExtension` with shell integration.  
  - `bind()` performs protocol version negotiation via `qMin(ver, qMin(T::interface()->version, this->version()))` and warns if requested version exceeds protocol interface version.
- Dependencies: QtWayland client extension base, Qt private/global headers, Wayland forward declarations (`wl_surface`, `wl_registry`).
- Integration role: Base contract and reusable wiring for concrete shell protocol integrations (e.g., xdg-shell-like plugins).
- Risks: Version mismatch handling is runtime-warning based; plugin authors must implement `T::interface()` and `init(...)` correctly or binding can fail subtly.
- Study notes: `nativeResourceForWindow()` default no-op (`nullptr`) indicates optional per-integration native exports.

### [sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandshellintegrationfactory.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandshellintegrationfactory.cpp)
- Purpose: Plugin discovery and instantiation factory for shell integrations.
- Important symbols/configuration:  
  - `Q_GLOBAL_STATIC_WITH_ARGS(QFactoryLoader, qwsifLoader, (..., "/wayland-shell-integration", Qt::CaseInsensitive))`.  
  - `keys()` returns loader key map values.  
  - `create()` uses `qLoadPlugin<...>()`, then calls `initialize(display)` and returns `nullptr` on init failure.
- Dependencies: Factory header, plugin/interface headers, QtCore private `qfactoryloader_p.h`, QtCore app/dir headers.
- Integration role: Runtime selection of shell integration backend by name.
- Risks: Returns raw pointer ownership to caller; failed `initialize()` drops plugin instance and returns `nullptr`, so callers must handle missing integration path.
- Study notes: Plugin search subpath is fixed (`/wayland-shell-integration`) and case-insensitive key matching is enabled.

### [sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandshellintegrationfactory_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandshellintegrationfactory_p.h)
- Purpose: Declares factory API for listing and creating Wayland shell integration plugins.
- Important symbols/configuration: `QWaylandShellIntegrationFactory::keys()` and `create(name, display, args)`.
- Dependencies: Private `QWaylandDisplay` header, QtWayland global export macro, `QStringList`.
- Integration role: Public-to-module entry point used by platform code to resolve a concrete integration.
- Risks: Private header; signature stability is not guaranteed across Qt internals.
- Study notes: `args` default is empty list, enabling simple plugin creation path.

### [sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandshellintegrationplugin.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandshellintegrationplugin.cpp)
- Purpose: Implements QObject-based plugin base ctor/dtor.
- Important symbols/configuration: Trivial constructor forwarding `parent`; explicit destructor; includes generated `moc_qwaylandshellintegrationplugin_p.cpp`.
- Dependencies: `qwaylandshellintegrationplugin_p.h`, Qt MOC output.
- Integration role: Provides concrete translation unit for vtable/metaobject linkage of plugin base class.
- Risks: Minimal logic; primary risk is build-system/MOC wiring correctness.
- Study notes: Presence of direct MOC include indicates this TU owns metaobject compilation for the class.

### [sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandshellintegrationplugin_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/platforms/wayland/shellintegration/qwaylandshellintegrationplugin_p.h)
- Purpose: Declares abstract plugin interface class used by factory loader.
- Important symbols/configuration:  
  - IID macro `QWaylandShellIntegrationFactoryInterface_iid` set to `org.qt-project.Qt.WaylandClient.QWaylandShellIntegrationFactoryInterface.5.3`.  
  - Abstract `create(const QString &key, const QStringList &paramList)`.
- Dependencies: Qt plugin/factory headers, QObject, private global header for exports.
- Integration role: Contract implemented by dynamically loaded shell integration plugins.
- Risks: IID string is compatibility-critical; mismatch between plugin metadata and loader IID prevents discovery/instantiation.
- Study notes: Class is intentionally minimal; per-plugin behavior lives entirely in subclasses implementing `create()`.

