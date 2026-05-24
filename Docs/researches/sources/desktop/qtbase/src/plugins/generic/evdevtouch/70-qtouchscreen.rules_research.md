# Research: sources/desktop/qtbase/src/plugins/generic/evdevtouch/70-qtouchscreen.rules

Source group: `group-014524-cbec79e61360`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/generic/evdevtouch/70-qtouchscreen.rules`
- **Purpose**: Sample `udev` rule to make matching input event devices world-readable so the Qt evdev touch plugin can open them without elevated privileges.
- **Important symbols/config**:  
  - `KERNEL=="event*"`: targets `/dev/input/event*` nodes.  
  - `ENV{ID_INPUT_TOUCHPAD}=="1"`: only matches devices tagged as touchpads by udev metadata.  
  - `MODE="0644"`: owner write, everyone read.
- **Dependencies**: Linux `udev` tagging (`ID_INPUT_TOUCHPAD`) and kernel input event interface.
- **Integration role**: Operational setup file used outside build; referenced by README for deployment to `/etc/udev/rules.d`.
- **Risks**: Rule text says touchpad-only (not explicit touchscreen tag), while README claims it matches touchpad/touchscreen; broad `0644` may expose input event data to all users.
- **Study notes**: Compare with alternative tags like `ID_INPUT_TOUCHSCREEN` in target distro udev rules to confirm real device coverage.

### FILE: `sources/desktop/qtbase/src/plugins/generic/evdevtouch/CMakeLists.txt`
- **Purpose**: Declares and builds the `QEvdevTouchScreenPlugin` generic Qt plugin.
- **Important symbols/config**:  
  - `qt_internal_add_plugin(QEvdevTouchScreenPlugin ...)`  
  - `OUTPUT_NAME qevdevtouchplugin`  
  - `PLUGIN_TYPE generic`  
  - `DEFAULT_IF FALSE` (not default-enabled by this condition)  
  - `SOURCES main.cpp`
- **Dependencies**: Links against `Qt::Core`, `Qt::Gui`, plus private APIs `Qt::CorePrivate`, `Qt::GuiPrivate`, `Qt::InputSupportPrivate`.
- **Integration role**: Build-system registration point that turns `main.cpp` into a loadable Qt generic plugin.
- **Risks**: Reliance on private Qt modules implies tighter coupling to qtbase internals and possible ABI/API churn across versions.
- **Study notes**: Check higher-level qtbase configure options for when this plugin is built/packaged despite `DEFAULT_IF FALSE`.

### FILE: `sources/desktop/qtbase/src/plugins/generic/evdevtouch/README`
- **Purpose**: Runtime and deployment guide for the EvdevTouch plugin.
- **Important symbols/config**:  
  - Plugin key usage: `-plugin EvdevTouch` or explicit device `EvdevTouch:/dev/input/eventN`.  
  - Option `force_window` remaps touch surface to active window.  
  - Mentions synthesized mouse fallback via `AA_SynthesizeMouseForUnhandledTouchEvents`.  
  - Notes protocol support: ABS_MT type A/B; optional `libmtdev`; `-no-mtdev` at configure time.
- **Dependencies**: Linux evdev devices, optional `libmtdev`, possible interaction with `libudev` discovery, optional coexistence with `EvdevMouse`.
- **Integration role**: Bridges build/runtime behavior with end-user launch flags and system configuration (udev, xinput, X/synaptics interactions).
- **Risks**:  
  - Auto-detection may fail for single-touch ABS_X/Y devices.  
  - X driver grabs can block events.  
  - Misconfigured udev permissions prevent device access.  
  - Touch-only output may surprise apps expecting mouse events.
- **Study notes**: README is key for troubleshooting path; verify behavior differences under windowed X/Wayland vs eglfs/kms stacks.

### FILE: `sources/desktop/qtbase/src/plugins/generic/evdevtouch/evdevtouch.json`
- **Purpose**: Plugin metadata exposing discovery key(s).
- **Important symbols/config**: `"Keys": [ "EvdevTouch" ]`.
- **Dependencies**: Consumed by Qt plugin loader through `Q_PLUGIN_METADATA(... FILE "evdevtouch.json")`.
- **Integration role**: Canonical key that must match runtime `-plugin EvdevTouch` and `create()` key check.
- **Risks**: Key mismatch between metadata, docs, and code would make plugin load fail silently/fallback.
- **Study notes**: Keep key casing/wording aligned with `main.cpp` case-insensitive compare and README examples.

### FILE: `sources/desktop/qtbase/src/plugins/generic/evdevtouch/main.cpp`
- **Purpose**: Minimal plugin entrypoint that instantiates the touch manager when requested.
- **Important symbols/config**:  
  - `class QEvdevTouchScreenPlugin : public QGenericPlugin`  
  - `Q_PLUGIN_METADATA(IID QGenericPluginFactoryInterface_iid FILE "evdevtouch.json")`  
  - `QObject* create(const QString &key, const QString &specification) override`  
  - Key gate: compares to `"EvdevTouch"` (case-insensitive).  
  - Constructs `new QEvdevTouchManager(key, spec)`.
- **Dependencies**: `QtGui/qgenericplugin.h`; private `QtInputSupport/private/qevdevtouchmanager_p.h`; Qt meta-object compilation (`#include "main.moc"`).
- **Integration role**: Connects Qt generic plugin infrastructure to `QEvdevTouchManager`, passing through runtime spec string for device/options parsing.
- **Risks**:  
  - Uses private header (`_p`) indicating internal API dependency.  
  - Any behavior/validation of `spec` is delegated; this file does no sanitization.  
  - Wrong key leads to `nullptr`, so caller relies on plugin resolution elsewhere.
- **Study notes**: Real event handling logic is not here; follow into `QEvdevTouchManager` for protocol parsing, device discovery, and runtime options.

