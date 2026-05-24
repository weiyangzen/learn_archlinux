# Research: sources/desktop/plasma-workspace/applets/keyboardindicator/plugin/CMakeLists.txt

Source group: `group-012444-0b296bb0d786`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/applets/keyboardindicator/plugin/CMakeLists.txt`

- **Purpose**
  - Builds the `keyboardindicatorplugin` QML module (`URI org.kde.plasma.private.keyboardindicator`) for Plasma workspace.
- **Important symbols/config**
  - `ecm_add_qml_module(... GENERATE_PLUGIN_SOURCE)` creates QML plugin scaffolding.
  - `target_sources`: registers `keystate.cpp/.h`.
  - `target_link_libraries`: depends on `Qt::Qml` and `KF6::GuiAddons`.
  - `ecm_qt_declare_logging_category`: defines `KEYBOARDINDICATOR_DEBUG` in `keyboardindicator_debug.h` under category `org.kde.plasma.keyboardindicator`.
  - `ecm_finalize_qml_module`: finalizes QML module metadata/build wiring.
  - `if (BUILD_TESTING) add_subdirectory(autotests)`: test build is opt-in.
- **Dependencies**
  - KDE ECM macros, Qt QML, KDE Frameworks GuiAddons.
- **Integration role**
  - This is the build integration point that exposes runtime QML types implemented in `keystate.*`.
- **Risks**
  - Private URI indicates non-public API surface; consumers should avoid relying on stability.
  - Missing/disabled `BUILD_TESTING` reduces regression coverage.
- **Study notes**
  - Verify where this URI is imported in Plasma QML to map runtime usage paths.

---

### FILE: `sources/desktop/plasma-workspace/applets/keyboardindicator/plugin/keystate.cpp`

- **Purpose**
  - Implements two QML-facing state trackers:
    - `KeyState` for modifier-key pressed/latched/locked state.
    - `MouseButtonState` for mouse-button pressed state.
- **Important symbols/config**
  - `keyInfo()` static helper shares a single `KModifierKeyInfo` backend via `weak_ptr`/`shared_ptr`.
  - `KeyState::setKey`:
    - validates key support via `knowsKey`.
    - initializes cached state (`isKeyPressed/Latched/Locked`).
    - wires backend signals: `keyPressed`, `keyLatched`, `keyLocked`, `keyAdded`, `keyRemoved`.
  - `lock()` / `latch()` call backend mutators (`setKeyLocked`, `setKeyLatched`) when backend exists.
  - `MouseButtonState::setButton`:
    - validates range (`Qt::NoButton < button <= Qt::MaxMouseButton`).
    - initializes with `isButtonPressed`.
    - connects `buttonPressed`.
  - Uses `qCDebug`/`qCWarning` with `KEYBOARDINDICATOR_DEBUG`.
- **Dependencies**
  - `KModifierKeyInfo` (KF6 GuiAddons), Qt object/signal system, generated MOC (`moc_keystate.cpp`).
- **Integration role**
  - Runtime bridge between low-level input state (`KModifierKeyInfo`) and bindable QML properties.
- **Risks**
  - Repeated `setKey`/`setButton` with different values reconnects signals without explicit `Qt::UniqueConnection`; can accumulate duplicate connections (functional impact likely low, but noisy/inefficient).
  - On unknown key/button transitions, state is reset and backend detached; callers must tolerate abrupt state drop.
  - `lock`/`latch` are backend-dependent and platform-limited (header notes Wayland unsupported).
- **Study notes**
  - Check whether duplicate connection behavior is intentional or should use unique/disconnect-per-signal.
  - Confirm whether backend signal emissions happen on expected thread for QObject affinity safety.

---

### FILE: `sources/desktop/plasma-workspace/applets/keyboardindicator/plugin/keystate.h`

- **Purpose**
  - Declares QML elements `KeyState` and `MouseButtonState` for accessibility-oriented indicator logic.
- **Important symbols/config**
  - `QML_ELEMENT`: exports both classes directly to module QML type system.
  - `Q_PROPERTY` surface:
    - `KeyState`: `key`, `pressed`, `latched`, `locked`.
    - `MouseButtonState`: `button`, `pressed`.
  - `Q_INVOKABLE` mutators on `KeyState`: `lock(bool)`, `latch(bool)` with explicit Wayland caveat.
  - `Q_OBJECT_BINDABLE_PROPERTY_WITH_ARGS` used for bindable storage and change notifications.
  - Private slot handlers mirror backend signal set.
- **Dependencies**
  - Qt QObject/QML registration/bindable property machinery.
  - Forward-declared `KModifierKeyInfo` backend type.
- **Integration role**
  - Public contract for QML consumers; defines what the plugin exports and how UI bindings react to input state changes.
- **Risks**
  - API exposes platform-sensitive behavior (`lock/latch`) that may appear available but no-op/unsupported in some sessions.
  - No explicit API docs for valid `Qt::Key` subset beyond “modifier key”; misuse can trigger unknown-key path.
- **Study notes**
  - Map this header’s QML API to actual QML usage sites to identify which properties are critical and test-worthy.


