# Research: sources/desktop/qtbase/src/plugins/generic/evdevkeyboard/evdevkeyboard.json

Source group: `group-014521-47e26fdfd0ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/generic/evdevkeyboard/CMakeLists.txt`

**Purpose**
- Declares and builds the `QEvdevKeyboardPlugin` Qt generic plugin (`qevdevkeyboardplugin`).

**Important symbols/configuration**
- `qt_internal_add_plugin(QEvdevKeyboardPlugin ...)`
- `PLUGIN_TYPE generic`: plugin is loaded through Qt’s generic plugin mechanism.
- `DEFAULT_IF FALSE`: not enabled by default in conditional build selection logic.
- `SOURCES main.cpp`: single entry/source unit.

**Dependencies**
- Public/private Qt modules:
  - `Qt::Core`, `Qt::CorePrivate`
  - `Qt::Gui`, `Qt::GuiPrivate`
  - `Qt::InputSupportPrivate` (critical: provides evdev keyboard manager internals)

**Integration role**
- Build-system registration that makes the plugin discoverable/loadable at runtime as a generic input backend.

**Risks**
- Reliance on private Qt APIs (`*Private`) increases internal coupling and upgrade sensitivity.
- `DEFAULT_IF FALSE` can lead to missing plugin in builds unless explicitly enabled.

**Study notes**
- Trace where this plugin is conditionally enabled in higher-level Qt build configs.
- Verify deployment path/plugin lookup rules for `generic` plugins in target runtime.


### FILE: `sources/desktop/qtbase/src/plugins/generic/evdevkeyboard/README`

**Purpose**
- Documents development-time Linux permission setup for `/dev/input/event*` device access.

**Important symbols/configuration**
- Suggested udev rule:
  - `KERNEL=="event*", SUBSYSTEM=="input", MODE="0640", GROUP="users"`
- Example rule file:
  - `/etc/udev/rules.d/10-local.rules`

**Dependencies**
- Linux `udev` device management.
- Group membership of the development user.

**Integration role**
- Operational prerequisite: without device read permissions, evdev keyboard backend may fail despite plugin being present.

**Risks**
- Security/least-privilege concern if broad group access is granted.
- `GROUP="users"` may not exist or may be inappropriate on some distros.

**Study notes**
- Prefer distro-specific input groups (e.g., `input`) where applicable.
- Confirm reloading udev rules and session/group refresh steps during testing.


### FILE: `sources/desktop/qtbase/src/plugins/generic/evdevkeyboard/evdevkeyboard.json`

**Purpose**
- Plugin metadata key declaration for factory matching.

**Important symbols/configuration**
- `"Keys": [ "EvdevKeyboard" ]`

**Dependencies**
- Consumed by `Q_PLUGIN_METADATA(... FILE "evdevkeyboard.json")` in plugin code.

**Integration role**
- Controls runtime key-based plugin selection/instantiation path.

**Risks**
- Key mismatch between JSON and `create()` logic would break loading.
- Renaming key impacts downstream configuration expecting `EvdevKeyboard`.

**Study notes**
- Keep key string synchronized with plugin factory checks and user-facing plugin spec docs.


### FILE: `sources/desktop/qtbase/src/plugins/generic/evdevkeyboard/main.cpp`

**Purpose**
- Implements Qt generic plugin entrypoint that creates an evdev keyboard manager instance.

**Important symbols/configuration**
- `class QEvdevKeyboardPlugin : public QGenericPlugin`
- `Q_PLUGIN_METADATA(IID QGenericPluginFactoryInterface_iid FILE "evdevkeyboard.json")`
- `QObject* create(const QString &key, const QString &specification) override`
- Key match:
  - case-insensitive compare against `"EvdevKeyboard"`
- Construction:
  - `new QEvdevKeyboardManager(key, specification)`

**Dependencies**
- `QtGui/qgenericplugin.h` for plugin factory interface.
- `QtInputSupport/private/qevdevkeyboardmanager_p.h` for actual evdev keyboard backend manager.
- MOC integration via `#include "main.moc"`.

**Integration role**
- Runtime bridge from Qt plugin loader to `QEvdevKeyboardManager`; returns `nullptr` for unsupported keys.

**Risks**
- Uses private header (`qevdevkeyboardmanager_p.h`): internal API churn risk.
- Raw `new` ownership relies on Qt plugin/object lifecycle conventions.
- Behavior entirely keyed by string; config/key typos silently return `nullptr`.

**Study notes**
- Follow `QEvdevKeyboardManager` implementation for actual device open/read/error handling.
- Verify how `specification` string is formatted and parsed by the manager for device selection/options.

