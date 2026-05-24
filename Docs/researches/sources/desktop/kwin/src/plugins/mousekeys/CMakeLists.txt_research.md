# Research: sources/desktop/kwin/src/plugins/mousekeys/CMakeLists.txt

Source group: `group-011361-19519dd0022d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/kwin/src/plugins/mousekeys/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/plugins/mousekeys/CMakeLists.txt)
- **Purpose**: Builds and registers the `MouseKeysPlugin` KWin plugin.
- **Important symbols/configuration**:
  - `kcoreaddons_add_plugin(MouseKeysPlugin INSTALL_NAMESPACE "kwin/plugins")`: plugin target + install namespace.
  - `ecm_qt_declare_logging_category(...)`: declares `KWIN_MOUSEKEYS` logging category (`kwin_mousekeys`, default `Warning`).
  - `target_sources`: `main.cpp`, `mousekeys.cpp`.
  - `target_link_libraries(... kwin)`: links against KWin core/plugin APIs.
- **Dependencies**: KDE ECM macros, KCoreAddons plugin infrastructure, KWin library target.
- **Integration role**: Connects source files to KWin’s runtime plugin discovery path.
- **Risks**:
  - Wrong install namespace or missing metadata can silently prevent plugin loading.
  - Logging category header generation must match includes in source (`mousekeys_debug.h`).

### [sources/desktop/kwin/src/plugins/mousekeys/main.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/plugins/mousekeys/main.cpp)
- **Purpose**: Plugin entry/factory glue that instantiates runtime filter object.
- **Important symbols/configuration**:
  - `MouseKeysFactory : KWin::PluginFactory`.
  - `Q_PLUGIN_METADATA(IID PluginFactory_iid FILE "metadata.json")`: binds JSON metadata into plugin.
  - `create()`: returns `std::make_unique<MouseKeysFilter>()`.
- **Dependencies**: Qt plugin metaobject system, KWin `PluginFactory` ABI, `mousekeys.h`.
- **Integration role**: Required bridge from plugin loader to concrete `MouseKeysFilter`.
- **Risks**:
  - Factory IID/metadata mismatch would break discovery.
  - ABI-sensitive: depends on KWin plugin interfaces staying compatible.

### [sources/desktop/kwin/src/plugins/mousekeys/metadata.json](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/plugins/mousekeys/metadata.json)
- **Purpose**: Minimal plugin metadata.
- **Important symbols/configuration**:
  - `"KPlugin": { "EnabledByDefault": true }`.
- **Dependencies**: Consumed by KDE plugin system via `Q_PLUGIN_METADATA`.
- **Integration role**: Controls default activation behavior without code changes.
- **Risks**:
  - Default-enabled plugin can affect all sessions unless gated by runtime config (`kaccessrc` still controls behavior in code).

### [sources/desktop/kwin/src/plugins/mousekeys/mousekeys.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/plugins/mousekeys/mousekeys.cpp)
- **Purpose**: Implements keyboard-driven pointer movement/click emulation (“mouse keys” accessibility feature).
- **Important symbols/configuration**:
  - `MouseKeysInputDevice`: virtual input device descriptor (`isPointer() == true`, others false).
  - `MouseKeysFilter` constructor:
    - Watches `kaccessrc` via `KConfigWatcher`.
    - Loads `Mouse` group config dynamically on change.
    - Configures delay/repeat timers.
  - `loadConfig(...)` keys:
    - `MouseKeys` (enable flag), `MKTimeToMax`, `MKCurve`, `MKMaxSpeed`, `MKDelay`, `MKInterval`.
  - Key mapping:
    - Movement: keypad `1,2,3,4,6,7,8,9` (`deltaForKey`).
    - Click: keypad `5` using selected button.
    - Button select: `/` left, `*` middle, `-` right.
  - Acceleration: `deltaFactorForStep()` per XKB-style curve using `std::pow`.
  - Event emission: `pointerMotion`, `pointerButtonChanged`, `pointerFrame` through `m_inputDevice`.
- **Dependencies**: KWin input stack (`InputEventFilter`, `input()` manager), Qt timers/signals, KConfig, Linux input key/button codes.
- **Integration role**: Injects synthetic pointer events into KWin as an input filter + virtual input device.
- **Risks**:
  - `MouseKeysInputDevice::setEnabled()` is empty and `isEnabled()` always true; may ignore framework-level enable/disable expectations.
  - Feature captures specific keypad scancodes; behavior depends on hardware layout/num keypad availability.
  - Potential edge behavior if config toggles during active press (timers/state reset paths are present but worth stress testing).
  - Uses steady-clock microseconds for timestamps; consumers must accept this timing basis.
- **Study notes**:
  - State machine is centered on `m_currentKey`, `m_keyStates`, and delay/repeat timers.
  - Movement starts immediately on press, then delay, then repeated accelerated movement.

### [sources/desktop/kwin/src/plugins/mousekeys/mousekeys.h](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/plugins/mousekeys/mousekeys.h)
- **Purpose**: Declares virtual input device and input filter plugin classes.
- **Important symbols/configuration**:
  - `class MouseKeysInputDevice : KWin::InputDevice` override surface.
  - `class MouseKeysFilter : KWin::Plugin, KWin::InputEventFilter`.
  - Core methods: `keyboardKey(...)`, `loadConfig(...)`, timer callbacks, movement/acceleration helpers.
  - Persistent state:
    - Device/config watcher, key-state map, timers.
    - Runtime tuning params (`m_stepsToMax`, `m_curve`, `m_maxSpeed`, `m_delay`, `m_interval`).
- **Dependencies**: KWin plugin/input headers, Linux input codes, Qt (`QTimer`, `QMap`, QObject macros), KConfig types (via included KWin/plugin headers).
- **Integration role**: Defines contract used by factory (`main.cpp`) and implementation (`mousekeys.cpp`).
- **Risks**:
  - Multiple inheritance (`Plugin` + `InputEventFilter`) requires careful lifecycle handling; destructor cleanup is critical.
  - Header includes `QKeySequence` but implementation shown does not use it (possible leftover/include hygiene issue).

