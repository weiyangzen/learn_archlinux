# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/inputdeviceintegration/qwaylandinputdeviceintegrationfactory.cpp

Source group: `group-014611-daacbb2bc721`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/wayland/inputdeviceintegration/qwaylandinputdeviceintegration_p.h`

- **Purpose**: Defines the private abstract interface for Wayland input-device backends in Qt Wayland client.
- **Important symbols/config**:
  - `QtWaylandClient::QWaylandInputDeviceIntegration` (abstract base).
  - Pure virtual `createInputDevice(QWaylandDisplay *d, int version, uint32_t id)`.
  - Export macro `Q_WAYLANDCLIENT_EXPORT` for cross-module symbol visibility.
- **Dependencies**:
  - Forward-declared `QWaylandDisplay`, `QWaylandInputDevice`.
  - Uses `uint32_t` from `<stdint.h>`.
  - Private Qt header usage (`qglobal_p.h`) indicates non-public API surface.
- **Integration role**: Contract used by plugin implementations/factory to instantiate protocol-specific input devices when a Wayland seat/device global is discovered.
- **Risks**:
  - Internal/private API explicitly unstable across Qt versions.
  - Caller/implementation must correctly handle `version` and Wayland object `id`; mismatch can cause runtime protocol issues.
- **Study notes**:
  - Track where `createInputDevice` is invoked to understand lifecycle ownership and error handling.
  - Version negotiation behavior is likely implemented in concrete plugin classes, not here.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/inputdeviceintegration/qwaylandinputdeviceintegrationfactory.cpp`

- **Purpose**: Implements runtime plugin discovery/instantiation for input device integrations.
- **Important symbols/config**:
  - `Q_GLOBAL_STATIC_WITH_ARGS(QFactoryLoader, qwidfiLoader, (...))`.
  - Plugin subdirectory key: `"/wayland-inputdevice-integration"`.
  - IID constant consumed: `QWaylandInputDeviceIntegrationFactoryInterface_iid`.
  - `keys()` returns available plugin keys via `keyMap().values()`.
  - `create()` uses `qLoadPlugin<Integration, Plugin>(...)`.
- **Dependencies**:
  - `qfactoryloader_p.h` (Qt private plugin loader internals).
  - `QCoreApplication`/`QDir` includes support plugin path resolution conventions.
  - Depends on plugin base class and integration interface headers.
- **Integration role**: Central dispatch point from platform plugin code to load the matching input-device integration plugin by name.
- **Risks**:
  - Name/key mismatch or missing plugin path leads to null creation at runtime.
  - Case-insensitive loading can hide accidental key collisions.
- **Study notes**:
  - Follow callers of `QWaylandInputDeviceIntegrationFactory::create` to see fallback strategy when plugin loading fails.
  - Check deployment/plugin packaging rules for the specific subdir.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/inputdeviceintegration/qwaylandinputdeviceintegrationfactory_p.h`

- **Purpose**: Declares static factory API for listing and creating input device integration plugins.
- **Important symbols/config**:
  - `QWaylandInputDeviceIntegrationFactory::keys()`.
  - `QWaylandInputDeviceIntegrationFactory::create(const QString&, const QStringList&)`.
- **Dependencies**:
  - `QStringList`, private `qglobal_p.h`, and Wayland client global export header.
- **Integration role**: Public entry point *within private Qt internals* used by Wayland client code to abstract plugin loading logic.
- **Risks**:
  - Header is private/internal; binary/source compatibility not guaranteed.
  - Include guard comment has a typo (`QWAYLANDINPUTDEVICENTEGRATION...`), low functional risk but indicates minor maintenance roughness.
- **Study notes**:
  - Correlate factory arguments (`name`, `args`) with actual plugin metadata/keys in concrete plugin implementations.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/inputdeviceintegration/qwaylandinputdeviceintegrationplugin.cpp`

- **Purpose**: Minimal implementation of plugin base constructor/destructor.
- **Important symbols/config**:
  - `QWaylandInputDeviceIntegrationPlugin(QObject *parent)`.
  - Virtual destructor override.
  - Includes generated MOC source at end.
- **Dependencies**:
  - Qt object model (`QObject`, MOC-generated metaobject code).
- **Integration role**: Provides concrete base-class object lifecycle hooks for all derived plugins.
- **Risks**:
  - Very low logic risk; primary risk is build-system/MOC integration failure if generation/include setup breaks.
- **Study notes**:
  - Real behavior is in derived plugin classes’ `create(...)`; this file is structural glue.

---

### `sources/desktop/qtbase/src/plugins/platforms/wayland/inputdeviceintegration/qwaylandinputdeviceintegrationplugin_p.h`

- **Purpose**: Declares abstract plugin interface class and interface IID for Qt plugin loading.
- **Important symbols/config**:
  - IID macro:  
    `QWaylandInputDeviceIntegrationFactoryInterface_iid = "org.qt-project.Qt.WaylandClient.QWaylandInputDeviceIntegrationFactoryInterface.5.3"`.
  - `QWaylandInputDeviceIntegrationPlugin : public QObject`.
  - Pure virtual `create(const QString &key, const QStringList &paramList)`.
- **Dependencies**:
  - Qt plugin infrastructure headers (`qplugin.h`, `qfactoryinterface.h`) and `QObject`.
  - Forward declaration of `QWaylandInputDeviceIntegration`.
- **Integration role**: Defines the ABI/API contract plugin shared libraries must implement so `QFactoryLoader` can locate and instantiate them.
- **Risks**:
  - IID/version coupling is strict; wrong IID prevents discovery.
  - `create` must validate `key`/`paramList` defensively to avoid invalid backend construction.
- **Study notes**:
  - Check plugin JSON metadata and `Q_PLUGIN_METADATA` usage in derived classes for full discovery path.
  - IID suffix (`5.3`) implies compatibility assumptions tied to historical Qt interface versioning.

