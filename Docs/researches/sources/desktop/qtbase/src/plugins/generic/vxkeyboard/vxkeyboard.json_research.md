# Research: sources/desktop/qtbase/src/plugins/generic/vxkeyboard/vxkeyboard.json

Source group: `group-014528-c944acdf1603`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/generic/vxkeyboard/CMakeLists.txt`
- **Purpose**: Declares and builds the `QVxKeyboardPlugin` Qt generic plugin as `qvxkeyboardplugin`.
- **Important symbols/config**:
  - `qt_internal_add_plugin(QVxKeyboardPlugin ...)`
  - `OUTPUT_NAME qvxkeyboardplugin`
  - `PLUGIN_TYPE generic`
  - `DEFAULT_IF FALSE` (not enabled by default; likely platform/feature-gated elsewhere).
  - `SOURCES main.cpp`
- **Dependencies**:
  - Public/private Qt libs: `Qt::Core`, `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::InputSupportPrivate`.
  - Private deps indicate tight coupling to Qt internals, not just stable public API.
- **Integration role**: Build-system registration point so Qt’s plugin infrastructure can load this generic input plugin when present.
- **Risks**:
  - Uses multiple `*Private` modules, so internal Qt refactors may break build/runtime behavior.
  - Comment header says `QEvdevKeyboardPlugin` while target is `QVxKeyboardPlugin` (likely copy/paste artifact; minor maintenance confusion risk).
- **Study notes**:
  - Trace where `DEFAULT_IF FALSE` is overridden/selected in higher-level Qt config.
  - Check packaging/deployment rules to confirm when `qvxkeyboardplugin` is shipped.

### `sources/desktop/qtbase/src/plugins/generic/vxkeyboard/main.cpp`
- **Purpose**: Implements the plugin entry class and factory logic for creating a VxWorks keyboard manager object.
- **Important symbols/config**:
  - `class QVxKeyboardPlugin : public QGenericPlugin`
  - `Q_PLUGIN_METADATA(IID QGenericPluginFactoryInterface_iid FILE "vxkeyboard.json")`
  - `QObject* create(const QString &key, const QString &specification) override`
  - Factory check: accepts key `"VxKeyboard"` case-insensitively, returns `new QVxKeyboardManager(key, specification)`, else `nullptr`.
- **Dependencies**:
  - `QtGui/qgenericplugin.h` for plugin base/factory interface.
  - `QtInputSupport/private/qvxkeyboardmanager_p.h` for concrete manager type.
  - MOC via `#include "main.moc"` for Qt meta-object/plugin metadata.
- **Integration role**: Runtime bridge between Qt plugin loader and `QVxKeyboardManager`; key-based activation controlled by plugin metadata + `create()` check.
- **Risks**:
  - Hardcoded key string must stay consistent with JSON metadata and caller expectations.
  - Ownership/lifetime relies on Qt plugin consumer conventions; raw `new` is expected but still an audit point for teardown paths.
  - Private header dependency (`_p.h`) increases upgrade fragility.
- **Study notes**:
  - Review `QVxKeyboardManager` behavior to understand actual input event handling and `specification` parsing.
  - Verify who requests `"VxKeyboard"` and under what platform conditions.

### `sources/desktop/qtbase/src/plugins/generic/vxkeyboard/vxkeyboard.json`
- **Purpose**: Declares plugin key metadata for discovery/loading.
- **Important symbols/config**:
  - `"Keys": [ "VxKeyboard" ]`
- **Dependencies**:
  - Consumed by Qt plugin metadata system via `Q_PLUGIN_METADATA(... FILE "vxkeyboard.json")`.
- **Integration role**: Advertises the factory key that maps to `create()` handling in `main.cpp`.
- **Risks**:
  - Any drift between this key and code-side comparison string breaks plugin instantiation.
- **Study notes**:
  - Confirm whether additional aliases/keys are needed for backward compatibility; currently only one key is exposed.

