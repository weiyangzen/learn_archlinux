# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/global/qwaylandclientextension_p.h

Source group: `group-014608-876cbb8d31ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/global/qwaylandclientextension.cpp`

- **Purpose:** Implements lifecycle and activation logic for Wayland client protocol extensions (`QWaylandClientExtension`) based on registry globals.
- **Important symbols/configuration:**  
  - `QWaylandClientExtensionPrivate::waylandIntegration`, `version`, `active`.  
  - `globalAdded` / `globalRemoved` toggle `active` by matching `global.interface` to `extensionInterface()->name`.  
  - `initialize()` scans existing globals and binds immediately if present.  
  - Constructor connects to `QWaylandDisplay::globalAdded/globalRemoved` and defers `initialize()` via `QMetaObject::invokeMethod(..., Qt::QueuedConnection)` to avoid virtual calls during construction.
- **Dependencies:** `qwaylandclientextension(_p).h`, `QWaylandDisplay` private API, `QWaylandIntegration` private API, Qt object/signals system, Wayland registry metadata (`RegistryGlobal`).
- **Integration role:** Bridges compositor-announced Wayland globals to extension object activation/binding; supports both plugin-provided and fallback-created Wayland integration.
- **Risks:**  
  - Uses private QtWayland client internals (stability/versioning risk).  
  - Fallback `new QWaylandIntegration("wayland")` introduces ownership/lifetime coupling not shown here.  
  - Activation is interface-name based; multiple globals with same interface or rebind semantics are not handled in this file.
- **Study notes:** Observe state transitions (`inactive -> bind -> active`, `active -> removed -> inactive`) and signal emission timing; constructor intentionally delays initialization for virtual safety.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/global/qwaylandclientextension.h`

- **Purpose:** Public API and template helper for implementing custom Wayland client extensions.
- **Important symbols/configuration:**  
  - `QWaylandClientExtension` abstract interface: `extensionInterface()`, `bind(...)`.  
  - Properties: `protocolVersion` (read-only externally, writable via protected `setVersion`), `active` (read-only).  
  - Signals: `versionChanged`, `activeChanged`; slot: `initialize()`.  
  - `QWaylandClientExtensionTemplate<T, destruct>` auto-wires protocol metadata and bind/init flow; optional `destruct` callback runs on deactivation and destruction.
  - Version negotiation in template `bind`: `min(compositor_version, protocol_declared_version, requested_version)` with warning if requested version exceeds protocol definition.
- **Dependencies:** QtCore `QObject`, exported QtWayland client symbols, forward-declared Wayland structs (`wl_interface`, `wl_registry`), `std::invoke`, Qt helpers (`qMin`, `qWarning`).
- **Integration role:** Provides the extension contract for generated/manual Wayland protocol wrappers and standardizes safe version selection before `init(...)`.
- **Risks:**  
  - `destruct` callback correctness is caller-defined; misuse can cause double cleanup or invalid state transitions.  
  - Template assumes `T` supplies `interface()` and `init(...)` with matching signatures; errors surface at compile time but can be subtle.
- **Study notes:** Key abstraction is “Qt object lifecycle + Wayland bind/init handshake”; template reduces boilerplate and centralizes protocol version clamping.

## `sources/desktop/qtbase/src/plugins/platforms/wayland/global/qwaylandclientextension_p.h`

- **Purpose:** Internal/private implementation declarations for extension state and registry event handling.
- **Important symbols/configuration:**  
  - `QWaylandClientExtensionPrivate` (inherits `QObjectPrivate`) with fields: `waylandIntegration`, `version = -1`, `active = false`.  
  - Internal handlers: `globalAdded(...)`, `globalRemoved(...)`.  
  - `QWaylandClientExtensionTemplatePrivate` currently thin subclass.
- **Dependencies:** Qt private object infrastructure (`qobject_p.h`), QtWayland private display/integration headers, public `QWaylandClientExtension`.
- **Integration role:** Encapsulates non-API state and behavior behind Qt d-pointer pattern used by `.cpp`.
- **Risks:** Explicitly marked non-public and unstable (“may change/remove without notice”); external consumers must not rely on it.
- **Study notes:** This file is mainly structural; behavior lives in `.cpp`. The d-pointer split is central to ABI management in Qt modules.

