# Research: sources/desktop/kwin/src/plugins/slowkeys/CMakeLists.txt

Source group: `group-011395-ddab67b69e2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/slowkeys/CMakeLists.txt`
- **Purpose**: Declares and builds the `SlowKeysPlugin` KWin plugin module.
- **Important symbols/config**:
  - `kcoreaddons_add_plugin(SlowKeysPlugin INSTALL_NAMESPACE "kwin/plugins")`: registers plugin target and install namespace.
  - `ecm_qt_declare_logging_category(...)`: creates logging category `KWIN_SLOWKEYS` / `kwin_slowkeys`, default severity `Warning`.
  - `target_sources`: `main.cpp`, `slowkeys.cpp`.
  - `target_link_libraries`: links against `kwin` and `KF6::WindowSystem`.
- **Dependencies**: KDE ECM/CMake macros, KWin core target, KF6 WindowSystem.
- **Integration role**: Build-system entrypoint that makes the slowkeys feature discoverable as a KWin plugin.
- **Risks**: Missing link deps or wrong install namespace would break runtime plugin loading; logging category mismatch would reduce diagnostics.
- **Study notes**: Confirms this is a first-class KWin plugin, not just internal code.

### `sources/desktop/kwin/src/plugins/slowkeys/main.cpp`
- **Purpose**: Plugin factory/entrypoint for runtime plugin instantiation.
- **Important symbols/config**:
  - `SlowKeysFactory : KWin::PluginFactory`.
  - `Q_PLUGIN_METADATA(... FILE "metadata.json")`.
  - `create()` returns `std::make_unique<KWin::SlowKeysFilter>()`.
- **Dependencies**: KWin plugin API (`plugin.h`), Qt plugin macros, `slowkeys.h`.
- **Integration role**: Bridges KWin plugin loader to `SlowKeysFilter` implementation.
- **Risks**: Incorrect IID/metadata linkage would prevent plugin loading.
- **Study notes**: Very thin factory; behavior is entirely in `SlowKeysFilter`.

### `sources/desktop/kwin/src/plugins/slowkeys/metadata.json`
- **Purpose**: Minimal plugin metadata configuration.
- **Important symbols/config**:
  - `"KPlugin": { "EnabledByDefault": true }`.
- **Dependencies**: Consumed by KPlugin/KWin plugin infrastructure.
- **Integration role**: Ensures slowkeys plugin is enabled by default when available.
- **Risks**: Default-enabled accessibility behavior could surprise users if config interactions are unclear.
- **Study notes**: No name/description fields shown here; likely inherited/handled elsewhere in plugin ecosystem.

### `sources/desktop/kwin/src/plugins/slowkeys/slowkeys.cpp`
- **Purpose**: Implements slow-keys filtering logic for keyboard events with optional bell feedback.
- **Important symbols/config**:
  - `SlowKeysFilter::SlowKeysFilter()`:
    - Registers filter order `InputFilterOrder::SlowKeys`.
    - Watches `kaccessrc`, group `"Keyboard"`, reloads on config change.
  - `loadConfig(const KConfigGroup&)`:
    - Uninstalls filter first, then conditionally installs when `SlowKeys=true`.
    - Reads:
      - `SlowKeysDelay` (default `500` ms),
      - `SlowKeysPressBeep`,
      - `SlowKeysAcceptBeep`,
      - `SlowKeysRejectBeep`.
    - Clears pending key state when disabled.
  - `keyboardKey(KeyboardKeyEvent*)`:
    - Tracks first press time per key in `m_firstEvent`.
    - For `Pressed`/`Repeated`:
      - first sighting: store timestamp, optionally beep, **consume event**.
      - before delay elapsed: optionally reject-beep, **consume event**.
      - after delay elapsed: optionally accept-beep, remove tracking, rewrite state to `Pressed`, **allow event**.
    - For `Released`: removes key from tracking and returns removal result to avoid release for filtered-out presses.
- **Dependencies**:
  - KWin input stack (`input.h`, `input_event.h`, `keyboard_input.h`, `InputEventFilter`).
  - KConfig (`KConfigWatcher`, `KSharedConfig`, `KConfigGroup`).
  - Effects API (`effects->provides(Effect::SystemBell)`).
  - Qt containers (`QHash`), chrono/system clock.
- **Integration role**: Runtime accessibility filter in the keyboard input pipeline, dynamically controlled by accessibility config.
- **Risks**:
  - Uses `std::system_clock` for delay comparisons; wall-clock adjustments could affect timing behavior.
  - Repeated-event handling is central to acceptance path; correctness depends on event stream semantics from input backend.
  - Frequent filter uninstall/install on config flips could have transient behavior if config churns.
- **Study notes**:
  - Core behavior is “press-and-hold until delay then emit a synthetic pressed state”.
  - Beep feedback is decoupled via effect capability checks, so it degrades safely if system bell effect is absent.

### `sources/desktop/kwin/src/plugins/slowkeys/slowkeys.h`
- **Purpose**: Declares `SlowKeysFilter` plugin/filter class and its state.
- **Important symbols/config**:
  - `class SlowKeysFilter : public Plugin, public InputEventFilter`.
  - Public API: constructor and `bool keyboardKey(KeyboardKeyEvent *event) override`.
  - Private state:
    - `KConfigWatcher::Ptr m_configWatcher`,
    - `std::chrono::milliseconds m_delay`,
    - beep toggles (`m_keysPressBeep`, `m_keysAcceptBeep`, `m_keysRejectBeep`),
    - `QHash<int, std::chrono::milliseconds> m_firstEvent` for per-key first-press timestamps.
- **Dependencies**: KWin plugin/input headers, chrono, Qt object model (`Q_OBJECT`).
- **Integration role**: Defines the plugin’s runtime contract with KWin input event filtering.
- **Risks**: Key tracking keyed by `int` assumes stable key identity semantics across event lifecycle.
- **Study notes**: Header cleanly reflects behavior in cpp; most policy is runtime-config-driven via `loadConfig`.

