# Research: sources/desktop/kwin/src/plugins/bouncekeys/CMakeLists.txt

Source group: `group-011289-45164cf93d5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/bouncekeys/CMakeLists.txt`

- **Purpose:** Builds and registers the `BounceKeysPlugin` KWin plugin.
- **Important symbols/configuration:**  
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kwin/plugins")` installs into KWin plugin namespace.  
  - `ecm_qt_declare_logging_category` defines `KWIN_BOUNCEKEYS` (`kwin_bouncekeys`, default severity `Warning`).  
  - Sources: `main.cpp`, `bouncekeys.cpp`.
- **Dependencies:** Links against `kwin` and `KF6::WindowSystem`.
- **Integration role:** Declares plugin target + logging category so runtime logs can be categorized and plugin can be discovered/loaded by KWin.
- **Risks:** If `metadata.json`/factory wiring mismatches expected plugin conventions, build succeeds but runtime loading may fail silently except logs.
- **Study notes:** Logging category header is generated (`bouncekeys_debug.h`), useful entry point when tracing runtime behavior.

## FILE: `sources/desktop/kwin/src/plugins/bouncekeys/bouncekeys.cpp`

- **Purpose:** Implements bounce-keys filtering logic for keyboard events and dynamic config reload.
- **Important symbols/configuration:**  
  - `BounceKeysFilter` ctor sets filter order to `KWin::InputFilterOrder::BounceKeys`.  
  - Watches `kaccessrc`, group `"Keyboard"`, keys: `BounceKeys` (bool), `BounceKeysDelay` (int ms, default `500`).  
  - `loadConfig(...)` installs/uninstalls input filter and updates `m_delay`; clears cached state when disabled.
  - `keyboardKey(...)` behavior:  
    - `Pressed`: first press passes; subsequent press rejected if within `m_delay`.  
    - `Repeated`: follows prior `rejected` decision for that key.  
    - `Released`: always passes.
- **Dependencies:** `keyboard_input.h`, KWin input singleton (`KWin::input()`), `KConfigWatcher`, `KConfigGroup`, Qt hash container.
- **Integration role:** Runtime event gate in KWin input pipeline for accessibility-style bounce suppression.
- **Risks:**  
  - Time handling assumes `event->timestamp` and `m_delay` units are compatible (`microseconds` vs `milliseconds` conversion path should stay correct).  
  - State map (`m_lastEvent`) can grow per key code seen; likely bounded in practice, but no explicit pruning except disable path.  
  - Config reload always uninstalls then conditionally reinstalls; transient behavior depends on KWin filter management correctness.
- **Study notes:** Core algorithm is intentionally simple; best place to test edge cases is rapid tap + auto-repeat around the delay threshold.

## FILE: `sources/desktop/kwin/src/plugins/bouncekeys/bouncekeys.h`

- **Purpose:** Declares plugin/filter class and per-key state model.
- **Important symbols/configuration:**  
  - `class BounceKeysFilter : public KWin::Plugin, public KWin::InputEventFilter`.  
  - `BounceKeyInfo { std::chrono::microseconds lastReceived; bool rejected; }`.  
  - Members: `m_configWatcher`, `m_delay`, `m_lastEvent` (`QHash<int, BounceKeyInfo>`).
- **Dependencies:** KWin plugin/input headers (`plugin.h`, `input.h`, `input_event.h`) plus KDE config watcher types (included transitively or via other headers).
- **Integration role:** Bridges KWin plugin lifecycle with input-filter callbacks.
- **Risks:** Multiple inheritance requires correct factory/type metadata; incorrect plugin instantiation would bypass filter registration entirely.
- **Study notes:** `keyboardKey(...)` is the only overridden event hook here, so non-keyboard events are unaffected by this plugin.

## FILE: `sources/desktop/kwin/src/plugins/bouncekeys/main.cpp`

- **Purpose:** Provides plugin factory entry point and metadata binding for KWin’s plugin loader.
- **Important symbols/configuration:**  
  - `Q_PLUGIN_METADATA(IID PluginFactory_iid FILE "metadata.json")`.  
  - `create()` returns `std::make_unique<BounceKeysFilter>()`.
- **Dependencies:** KWin plugin framework (`PluginFactory`, export macros), Qt plugin macros.
- **Integration role:** Required runtime constructor path from plugin loader to concrete `BounceKeysFilter`.
- **Risks:** Factory class is named `StickyKeysFactory` while creating `BounceKeysFilter`; likely copy/paste naming artifact. Functional impact is probably low, but can confuse maintainers/log readers.
- **Study notes:** If plugin discovery issues appear, verify IID + `metadata.json` path + target install namespace together.

## FILE: `sources/desktop/kwin/src/plugins/bouncekeys/metadata.json`

- **Purpose:** Minimal plugin metadata.
- **Important symbols/configuration:** `"EnabledByDefault": true`.
- **Dependencies:** Consumed by Qt/KPlugin metadata system via `Q_PLUGIN_METADATA`.
- **Integration role:** Ensures feature is on by default when plugin is available.
- **Risks:** Very sparse metadata; missing descriptive fields can reduce diagnosability/usability in plugin introspection tools.
- **Study notes:** Behavior still gated by `kaccessrc` `BounceKeys` setting, so “enabled by default” here does not necessarily mean active filtering without config enablement.

