# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandclientbufferintegrationfactory.cpp

Source group: `group-014610-e4e84784a8c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandclientbufferintegration.cpp`
- **Purpose:** Minimal implementation unit for `QWaylandClientBufferIntegration` base class ctor/dtor.
- **Important symbols/config:** `QWaylandClientBufferIntegration::{QWaylandClientBufferIntegration, ~QWaylandClientBufferIntegration}` are intentionally empty.
- **Dependencies:** Private header `qwaylandclientbufferintegration_p.h`; no runtime logic.
- **Integration role:** Provides vtable anchor/object code for the abstract client buffer integration interface.
- **Risks:** None in this file; behavior/risk is entirely in subclasses.
- **Study notes:** Treat as boilerplate glue for ABI/build completeness.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandclientbufferintegration_p.h`
- **Purpose:** Private abstract interface for Wayland **client-side buffer integration** backend in QtWayland client plugin stack.
- **Important symbols/config:**
  - `class QWaylandClientBufferIntegration` (exported, non-public API).
  - Pure virtuals: `initialize(QWaylandDisplay*)`, `createEglWindow(QWindow*)`.
  - GL/EGL-gated pure virtuals under `QT_CONFIG(opengl) && QT_CONFIG(egl)`:
    `createPlatformOpenGLContext(...)`, `createOpenGLContext(...)`.
  - Capability probes with defaults: `isValid()`, `supportsThreadedOpenGL()`, `supportsWindowDecoration()`, `canCreatePlatformOffscreenSurface()`.
  - Native handles enum: `NativeResource { EglDisplay, EglConfig, EglContext }`.
- **Dependencies:** QtCore private global, QtWaylandClient global, optional EGL/OpenGL private platform context types, Wayland client display/window abstractions.
- **Integration role:** Contract implemented by backend plugins (e.g., EGL/device-specific) loaded by factory; central pivot for context/window creation on Wayland.
- **Risks:** Private header stability warning; compile-time feature flags can remove methods and change plugin obligations; wrong native resource handling can break rendering/context sharing.
- **Study notes:** Map each concrete integration plugin against this contract and feature guards first.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandclientbufferintegrationfactory.cpp`
- **Purpose:** Runtime discovery/instantiation factory for client buffer integration plugins.
- **Important symbols/config:**
  - Global loader `qwcbifLoader` via `Q_GLOBAL_STATIC_WITH_ARGS(QFactoryLoader, ...)`.
  - Interface IID: `QWaylandClientBufferIntegrationFactoryInterface_iid`.
  - Plugin search subdir: `"/wayland-graphics-integration-client"`.
  - API: `keys()` returns available plugin keys; `create(name,args)` instantiates via `qLoadPlugin`.
- **Dependencies:** `QFactoryLoader`, plugin interface class, integration base class.
- **Integration role:** Connects platform startup logic to concrete backend plugin selected by key.
- **Risks:** Misconfigured plugin path/IID/key causes silent backend unavailability; load-time failures propagate to rendering init.
- **Study notes:** Cross-check where `create()` is called and what key selection policy is used.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandclientbufferintegrationfactory_p.h`
- **Purpose:** Private declaration of client buffer integration factory API.
- **Important symbols/config:** `QWaylandClientBufferIntegrationFactory::{keys, create}` static methods.
- **Dependencies:** QtWaylandClient export macro, `QStringList`, forward declaration of integration class.
- **Integration role:** Header consumed by callers that need plugin enumeration/creation without exposing implementation details.
- **Risks:** Private API churn; no safety wrappers for invalid names/args at interface level.
- **Study notes:** Pair with `.cpp` for actual loader mechanics.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandclientbufferintegrationplugin.cpp`
- **Purpose:** Base QObject plugin class implementation for client buffer integration plugins.
- **Important symbols/config:** `QWaylandClientBufferIntegrationPlugin` ctor/dtor; includes generated MOC file.
- **Dependencies:** Plugin private header, Qt meta-object system.
- **Integration role:** Supplies QObject base and RTTI/metaobject plumbing for concrete plugin implementations.
- **Risks:** None here; concrete plugin metadata (`Q_PLUGIN_METADATA`) lives in subclasses.
- **Study notes:** MOC inclusion indicates this class participates in Qt plugin/object ecosystem even with minimal logic.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandclientbufferintegrationplugin_p.h`
- **Purpose:** Private plugin interface definition for creating client buffer integrations.
- **Important symbols/config:**
  - IID macro: `"org.qt-project.Qt.WaylandClient.QWaylandClientBufferIntegrationFactoryInterface.5.3"`.
  - Abstract factory method: `create(const QString &key, const QStringList &paramList)`.
- **Dependencies:** Qt plugin/factory headers, QObject, QtWaylandClient export macros.
- **Integration role:** Contract implemented by loadable plugin shared libraries; used by `QFactoryLoader`/`qLoadPlugin`.
- **Risks:** IID mismatch breaks discovery; key handling inconsistencies across plugins can cause wrong backend selection.
- **Study notes:** Verify concrete plugins advertise this IID and honor argument semantics.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandhardwareintegration.cpp`
- **Purpose:** Client wrapper for Wayland `qt_hardware_integration` protocol object; stores advertised backend names.
- **Important symbols/config:**
  - Inherits generated protocol wrapper: `QtWayland::qt_hardware_integration`.
  - Constructor binds version `1`: `qt_hardware_integration(registry, id, 1)`.
  - Event handlers: `hardware_integration_client_backend`, `hardware_integration_server_backend`.
  - Accessors: `clientBufferIntegration()`, `serverBufferIntegration()`.
- **Dependencies:** Wayland registry object, generated protocol header from QtWayland, Qt strings.
- **Integration role:** Receives compositor-provided preferred backend identifiers and exposes them to client-side selection logic.
- **Risks:** Protocol version hardcoded to `1`; if compositor behavior diverges, advertised names may be absent/unexpected.
- **Study notes:** Trace who consumes `m_client_buffer`/`m_server_buffer` to understand backend fallback strategy.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandhardwareintegration_p.h`
- **Purpose:** Private declaration of `QWaylandHardwareIntegration` protocol adapter.
- **Important symbols/config:** Inheritance from `QtWayland::qt_hardware_integration`; override hooks for backend name events; internal storage `m_client_buffer`, `m_server_buffer`.
- **Dependencies:** Generated Wayland protocol header `qwayland-hardware-integration.h`, QtWaylandClient globals.
- **Integration role:** Type-safe boundary between raw Wayland protocol callbacks and Qt-side backend selection state.
- **Risks:** Private API and protocol coupling; protocol schema changes would require regen + adapter updates.
- **Study notes:** Companion generated protocol class is key context not shown here.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandserverbufferintegration.cpp`
- **Purpose:** Base implementations for server-buffer abstraction and server-buffer integration interface.
- **Important symbols/config:**
  - `QWaylandServerBuffer` default ctor/dtor, accessors for `format`, `size`, `userData`.
  - `QWaylandServerBufferIntegration` ctor/dtor (empty).
- **Dependencies:** Private header; relies on subclass to implement GPU texture conversion.
- **Integration role:** Provides shared state helpers for concrete server-buffer objects received from compositor extensions.
- **Risks:** `userData` is raw `void*` with unmanaged lifetime/type safety; potential misuse across ownership boundaries.
- **Study notes:** Real behavior is in subclasses implementing `toOpenGlTexture()` and mapping protocol buffers.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandserverbufferintegration_p.h`
- **Purpose:** Private interfaces for **server-side provided buffer** consumption on client.
- **Important symbols/config:**
  - `QWaylandServerBuffer::Format { RGBA32, A8, Custom }`.
  - Pure virtual `QOpenGLTexture *toOpenGlTexture()`.
  - Mutable metadata: protected `m_format`, `m_size`; generic `userData`.
  - `QWaylandServerBufferIntegration` pure virtuals:
    `initialize(QWaylandDisplay*)`, `serverBuffer(struct qt_server_buffer*)`.
- **Dependencies:** `QSize`, OpenGL headers/types, generated Wayland server-buffer extension header.
- **Integration role:** Backend contract for turning compositor-exported `qt_server_buffer` objects into usable GL textures.
- **Risks:** Tight OpenGL coupling; resource lifetime/synchronization hazards likely in concrete implementations; `Custom` format handling may be backend-specific and fragile.
- **Study notes:** Investigate concrete integrations for texture ownership, thread affinity, and release semantics.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandserverbufferintegrationfactory.cpp`
- **Purpose:** Factory loader for server buffer integration plugins.
- **Important symbols/config:**
  - Global loader `qwsbifLoader` with IID `QWaylandServerBufferIntegrationFactoryInterface_iid`.
  - Same plugin subdir as client buffer integration: `"/wayland-graphics-integration-client"`.
  - `keys()` and `create(name,args)` with `qLoadPlugin`.
- **Dependencies:** `QFactoryLoader`, server-buffer plugin interface.
- **Integration role:** Enables runtime selection/instantiation of backend that handles compositor server buffers.
- **Risks:** Same discovery/load risks as client factory; shared directory means naming collisions must be managed by IID/key separation.
- **Study notes:** Confirm how caller chooses between multiple keys and what fallback path exists.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandserverbufferintegrationfactory_p.h`
- **Purpose:** Private declaration of server buffer integration factory.
- **Important symbols/config:** Static `keys()` and `create(...)` for `QWaylandServerBufferIntegration`.
- **Dependencies:** QtWaylandClient globals, `QStringList`, forward declaration.
- **Integration role:** Narrow API used by platform code to load server-buffer backend plugins.
- **Risks:** Private ABI/API churn; no explicit error channel in signature.
- **Study notes:** Error handling must be inferred from null returns at call sites.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandserverbufferintegrationplugin.cpp`
- **Purpose:** Minimal QObject plugin base implementation for server buffer integration plugins.
- **Important symbols/config:** `QWaylandServerBufferIntegrationPlugin` ctor/dtor and MOC include.
- **Dependencies:** Plugin private header, Qt MOC/object system.
- **Integration role:** Base class object code for plugin DSOs implementing server buffer integration creation.
- **Risks:** No direct logic risk here.
- **Study notes:** Keep in mind concrete plugin subclasses carry metadata and creation logic.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/hardwareintegration/qwaylandserverbufferintegrationplugin_p.h`
- **Purpose:** Private plugin interface definition for server buffer integrations.
- **Important symbols/config:**
  - IID macro: `"org.qt-project.Qt.WaylandClient.QWaylandServerBufferIntegrationFactoryInterface.5.3"`.
  - Abstract creator: `create(const QString &key, const QStringList &paramList)`.
- **Dependencies:** Qt plugin/factory infrastructure, QObject.
- **Integration role:** Discovery boundary used by `QFactoryLoader` to instantiate concrete server-buffer integration plugin implementations.
- **Risks:** IID or key mismatches prevent loading; argument interpretation differences can create backend-specific behavior drift.
- **Study notes:** Compare with client plugin interface; architecture is intentionally parallel for client/server buffer tracks.

