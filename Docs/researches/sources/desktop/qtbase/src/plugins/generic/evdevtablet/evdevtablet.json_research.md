# Research: sources/desktop/qtbase/src/plugins/generic/evdevtablet/evdevtablet.json

Source group: `group-014523-8a1fe207ca68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/generic/evdevtablet/CMakeLists.txt`

- **Purpose**: Declares and builds the `QEvdevTabletPlugin` Qt generic plugin (`qevdevtabletplugin`), wiring source and link dependencies.
- **Important symbols/config**:
  - `qt_internal_add_plugin(QEvdevTabletPlugin ...)`
  - `OUTPUT_NAME qevdevtabletplugin`
  - `PLUGIN_TYPE generic`
  - `DEFAULT_IF FALSE` (not a default-enabled backend selection path)
  - Source: `main.cpp`
- **Dependencies**:
  - Public/private Qt modules: `Qt::Core`, `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::InputSupportPrivate`.
  - Reliance on private APIs indicates tighter coupling to Qt internals.
- **Integration role**:
  - Produces a loadable platform-generic input plugin that can be selected by key (`EvdevTablet`) at runtime.
- **Risks**:
  - Use of `*Private` libs increases upgrade fragility across Qt versions.
  - `DEFAULT_IF FALSE` means it will not auto-activate; deployment/docs must ensure explicit enablement.
- **Study notes**:
  - Track where plugin discovery/loading happens in Qt generic plugin infrastructure.
  - Verify packaging/install paths for `generic` plugins in target distro/runtime.

---

## FILE: `sources/desktop/qtbase/src/plugins/generic/evdevtablet/README`

- **Purpose**: Behavioral contract and operational notes for evdev-based pen tablet handling.
- **Important behavior/config points**:
  - Test path: `examples/widgets/tablet -plugin EvdevTablet`.
  - Supports: `x`, `y`, `pressure`, pen/eraser type, proximity enter/leave.
  - Only generates `QTabletEvent`; advanced `QTabletEvent` fields are not used.
  - Sends press/move/release only while stylus touches surface (Qt4 compatibility behavior).
  - Proximity events go to `QGuiApplication` and may omit positional/detail data.
  - Under X11, device grab may block events; workaround via `xinput set-prop ... 0`.
- **Dependencies/external assumptions**:
  - Linux `evdev` input stack and kernel tablet drivers (explicit Wacom note).
  - Interaction boundary with `evdevtouch` for finger/touch/button device side.
- **Integration role**:
  - Documents expected event semantics for app developers and clarifies split responsibilities among input plugins.
- **Risks**:
  - Feature gaps called out explicitly (distance reporting, stylus button key events, tablet button key events).
  - X11 grabbing behavior can cause “plugin appears broken” symptom.
- **Study notes**:
  - TODOs imply missing API surface in Qt event model (e.g., `ABS_DISTANCE`, key mappings).
  - Useful baseline for regression checks when changing event dispatch semantics.

---

## FILE: `sources/desktop/qtbase/src/plugins/generic/evdevtablet/evdevtablet.json`

- **Purpose**: Plugin metadata key registration for factory lookup.
- **Important symbols/config**:
  - `"Keys": ["EvdevTablet"]`
- **Dependencies**:
  - Consumed by `Q_PLUGIN_METADATA(... FILE "evdevtablet.json")` in plugin class.
- **Integration role**:
  - Connects runtime plugin request key to this plugin implementation.
- **Risks**:
  - Key mismatch with code/docs would make plugin creation fail silently (`nullptr` path).
- **Study notes**:
  - Confirm key casing/normalization expectations across Qt plugin loader and manual `-plugin` usage.

---

## FILE: `sources/desktop/qtbase/src/plugins/generic/evdevtablet/main.cpp`

- **Purpose**: Minimal plugin entrypoint/factory that instantiates `QEvdevTabletManager` when requested.
- **Important symbols/config**:
  - Class: `QEvdevTabletPlugin : QGenericPlugin`
  - Metadata: `Q_PLUGIN_METADATA(IID QGenericPluginFactoryInterface_iid FILE "evdevtablet.json")`
  - Factory method: `QObject *create(const QString &key, const QString &spec)`
  - Match logic: case-insensitive compare against `"EvdevTablet"`.
  - Construction target: `new QEvdevTabletManager(key, spec)`.
- **Dependencies**:
  - Qt plugin framework: `<QtGui/qgenericplugin.h>`
  - Evdev tablet manager private API: `<QtInputSupport/private/qevdevtabletmanager_p.h>`
  - MOC integration via `#include "main.moc"`.
- **Integration role**:
  - Bridges Qt generic plugin loader to the evdev tablet manager implementation via standardized factory interface.
- **Risks**:
  - Hard-coded key string duplicated with JSON key; drift risk.
  - Private header dependency (`_p.h`) ties behavior to internal Qt ABI/API changes.
  - Only one key accepted; any alias/typo falls through to `nullptr`.
- **Study notes**:
  - Deeper behavior lives in `QEvdevTabletManager`; this file is bootstrap/factory-only.
  - Case-insensitive key handling helps CLI/user config robustness (`EvdevTablet` vs `evdevtablet`).

