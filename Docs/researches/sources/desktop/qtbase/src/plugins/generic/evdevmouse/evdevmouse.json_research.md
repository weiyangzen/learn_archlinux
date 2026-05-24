# Research: sources/desktop/qtbase/src/plugins/generic/evdevmouse/evdevmouse.json

Source group: `group-014522-8c9c08ba41f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/generic/evdevmouse/CMakeLists.txt`

- **Purpose**: Declares and builds the `QEvdevMousePlugin` as a Qt generic plugin (`qevdevmouseplugin` output).
- **Important symbols/config**:
  - `qt_internal_add_plugin(QEvdevMousePlugin ...)`
  - `PLUGIN_TYPE generic` places it in Qt’s generic plugin system.
  - `DEFAULT_IF FALSE` indicates it is not enabled by default in conditional feature selection.
  - `SOURCES main.cpp` means all runtime behavior is concentrated in plugin entry code plus linked private manager class.
- **Dependencies**:
  - Public/private Qt modules: `Qt::Core`, `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::InputSupportPrivate`.
  - Heavy reliance on private APIs implies tighter coupling to Qt internals.
- **Integration role**: Build-system registration so Qt can discover/load this plugin by key at runtime.
- **Risks**:
  - Private module linkage (`*Private`) can break across Qt internal refactors.
  - Disabled-by-default behavior may surprise downstream packagers expecting auto-availability.
- **Study notes**:
  - Check where this plugin is conditionally included in qtbase feature logic.
  - Verify install/plugin deployment path for `generic` plugins in target platform packaging.

## `sources/desktop/qtbase/src/plugins/generic/evdevmouse/README`

- **Purpose**: Operational documentation for using evdev-based relative mouse input plugin.
- **Important symbols/config**:
  - Runtime activation: `-plugin EvdevMouse`
  - Explicit device selection: `-plugin EvdevMouse:/dev/input/eventN`
  - udev rule example for permissions:
    - `KERNEL=="event*", SUBSYSTEM=="input", MODE="0640", GROUP="users"`
- **Dependencies**:
  - Linux input stack (`/dev/input/event*`) and udev for autodetection and permissions.
- **Integration role**: Explains how application launch options map to plugin key/specification consumed by plugin factory.
- **Risks**:
  - Permission failures on `/dev/input/event*` can silently block input.
  - Initial cursor origin fixed at `(0,0)` can cause unexpected pointer placement semantics.
  - Touchscreens explicitly unsupported; touchpad absolute events are transformed but may have edge-case behavior.
- **Study notes**:
  - Compare behavior with other input plugins (e.g., touchscreen handlers) to understand device-class boundaries.
  - Validate how udev autodetection chooses among multiple mice/touchpads.

## `sources/desktop/qtbase/src/plugins/generic/evdevmouse/evdevmouse.json`

- **Purpose**: Declares plugin metadata key used for runtime lookup.
- **Important symbols/config**:
  - `"Keys": [ "EvdevMouse" ]`
- **Dependencies**:
  - Consumed by Qt plugin metadata system via `Q_PLUGIN_METADATA(... FILE "evdevmouse.json")`.
- **Integration role**: Provides the string key that users pass through `-plugin` and that factory code checks.
- **Risks**:
  - Key mismatch between JSON, README usage, and `create()` comparison would break plugin instantiation.
- **Study notes**:
  - Keep key spelling/casing aligned across docs, metadata, and factory logic (case-insensitive check currently helps).

## `sources/desktop/qtbase/src/plugins/generic/evdevmouse/main.cpp`

- **Purpose**: Implements Qt generic plugin entry point and factory creation logic for evdev mouse manager.
- **Important symbols/config**:
  - `class QEvdevMousePlugin : public QGenericPlugin`
  - `Q_PLUGIN_METADATA(IID QGenericPluginFactoryInterface_iid FILE "evdevmouse.json")`
  - `QObject* create(const QString &key, const QString &specification) override`
  - Key gate: compares against `"EvdevMouse"` case-insensitively.
  - Instantiates `QEvdevMouseManager(key, specification)` when matched.
- **Dependencies**:
  - `QtGui/qgenericplugin.h` for plugin interface.
  - `QtInputSupport/private/qevdevmousemanager_p.h` for actual device/event handling manager.
  - MOC via `#include "main.moc"` for Qt meta-object/plugin machinery.
- **Integration role**: Runtime bridge between Qt plugin loader and `QEvdevMouseManager` backend, passing through plugin specification string.
- **Risks**:
  - Uses private header (`qevdevmousemanager_p.h`), so ABI/source stability is not guaranteed.
  - Factory only handles one key; metadata/config drift would cause `nullptr` returns and no input backend.
- **Study notes**:
  - Follow `QEvdevMouseManager` implementation to analyze device discovery, event translation, and error handling.
  - Confirm how `specification` is parsed (e.g., `/dev/input/eventN`, options) in manager code.

