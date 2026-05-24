# Research: sources/desktop/kwin/src/plugins/stickykeys/CMakeLists.txt

Source group: `group-011400-d70dc06d03ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/stickykeys/CMakeLists.txt`
- **Purpose**: Builds and registers the KWin Sticky Keys plugin (`StickyKeysPlugin`) under `kwin/plugins`.
- **Important build symbols/config**:
  - `kcoreaddons_add_plugin(...)` creates plugin target.
  - `ecm_qt_declare_logging_category(...)` defines logging category `kwin_stickykeys` with identifier `KWIN_STICKYKEYS` and default severity `Warning`.
  - Conditional `if (KWIN_BUILD_NOTIFICATIONS)` adds notification support at build time.
- **Dependencies**:
  - Core: `kwin`, `KF6::WindowSystem`, `KF6::I18n`, `XKB::XKB`.
  - Optional: `KF6::Notifications`.
- **Integration role**: Connects source files (`main.cpp`, `stickykeys.cpp`) to KWin plugin infrastructure and controls feature availability via compile flags.
- **Risks**:
  - Behavior divergence across builds with/without `KWIN_BUILD_NOTIFICATIONS`.
  - Logging category declared but actual runtime logging usefulness depends on usage in source.
- **Study notes**:
  - Check top-level KWin options to see where `KWIN_BUILD_NOTIFICATIONS` is set.
  - Verify plugin install namespace aligns with plugin discovery path in runtime.

## `sources/desktop/kwin/src/plugins/stickykeys/main.cpp`
- **Purpose**: Declares plugin factory that instantiates `StickyKeysFilter`.
- **Important symbols/config**:
  - `StickyKeysFactory : KWin::PluginFactory`.
  - `Q_PLUGIN_METADATA(IID PluginFactory_iid FILE "metadata.json")` binds plugin metadata.
  - `create()` returns `std::make_unique<StickyKeysFilter>()`.
- **Dependencies**:
  - KWin plugin API (`plugin.h`).
  - Local implementation (`stickykeys.h`).
- **Integration role**: Entry point bridging KWin plugin loader to sticky-keys runtime object.
- **Risks**:
  - Factory is minimal; any lifecycle assumptions are deferred to `StickyKeysFilter`.
- **Study notes**:
  - Confirm `metadata.json` keys are sufficient for KWin plugin manager expectations.

## `sources/desktop/kwin/src/plugins/stickykeys/metadata.json`
- **Purpose**: Plugin metadata with default enablement policy.
- **Important symbols/config**:
  - `"KPlugin": { "EnabledByDefault": true }`.
- **Dependencies**: Consumed by Qt/KPlugin metadata loader via `Q_PLUGIN_METADATA`.
- **Integration role**: Causes sticky keys plugin to be enabled by default unless user/system config disables behavior.
- **Risks**:
  - “Enabled by default” may still result in no active filtering until `StickyKeys` config is true in `kaccessrc`; potential confusion between plugin-loaded vs feature-active states.
- **Study notes**:
  - Cross-check with accessibility settings UI and `kaccessrc` defaults for actual user-visible behavior.

## `sources/desktop/kwin/src/plugins/stickykeys/stickykeys.cpp`
- **Purpose**: Implements sticky-keys state machine for keyboard/pointer input and dynamic config reload.
- **Important symbols/config**:
  - `StickyKeysFilter::StickyKeysFilter()`:
    - Registers as `InputEventFilter` with order `StickyKeys`.
    - Watches `kaccessrc` group `"Keyboard"` via `KConfigWatcher`.
    - Initializes tracked modifier states (`None`).
  - `keyToModifier(Qt::Key)` maps Qt modifier keys to `KWin::Xkb::Modifier`.
  - `loadConfig(const KConfigGroup&)` reads:
    - `StickyKeysLatch` -> `m_lockKeys`
    - `kNotifyModifiers` -> `m_showNotificationForLockedKeys`
    - `StickyKeysAutoOff` -> `m_disableOnTwoKeys`
    - `StickyKeysBeep` -> `m_ringBell`
    - `StickyKeys` -> install/uninstall event filter
  - `keyboardKey(...)` implements transitions:
    - `None -> Latched` on modifier press.
    - `Latched -> Locked` on second press if locking enabled.
    - `Locked -> None` on press if locking enabled.
    - Non-modifier press unlatches non-locked modifiers.
    - Optional auto-disable on simultaneous two-key usage.
  - `disableStickyKeys()` clears all latch/lock state and uninstalls filter.
  - `pointerButton(...)` on release unlatches non-locked modifiers and defers `forwardModifiers()` with `QTimer::singleShot(0, ...)` for event ordering correctness.
  - Optional notification path under `#if KWIN_BUILD_NOTIFICATIONS` sends `"modifierkey-locked"` notification through component `"kaccess"`.
- **Dependencies**:
  - KWin input stack (`input`, `keyboard_input`, `xkb`, event filter API).
  - Effects system for bell (`Effect::SystemBell`).
  - KF config and i18n (`KConfigWatcher`, `KSharedConfig`, `KLazyLocalizedString`).
  - Optional `KNotification`.
  - Qt containers/timer/signals.
- **Integration role**: Accessibility plugin that mutates XKB latched/locked modifier state in compositor input path, synchronized with accessibility config.
- **Risks**:
  - State consistency depends on correct install/uninstall timing; partial state could persist if external code changes XKB modifier state independently.
  - `keyboardKey()` emits `modifierStateChanged()` when `changed`, but does not always call `forwardModifiers()` (except in specific paths); relies on underlying xkb setters and other flows.
  - Pointer-release deferred forwarding is timing-sensitive; zero-timeout ordering assumptions could be brittle under unusual event-loop pressure.
  - Auto-disable (`StickyKeysAutoOff`) may surprise users if they press combinations while adapting to feature.
- **Study notes**:
  - Review `KWin::Xkb::setModifierLatched/Locked` semantics to confirm forwarding/emission expectations.
  - Validate whether locked-state notifications are rate-limited or can spam on rapid toggles.
  - Check interaction with Wayland/X11 clients for modifier propagation edge cases (especially click+modifier combos).

## `sources/desktop/kwin/src/plugins/stickykeys/stickykeys.h`
- **Purpose**: Declares plugin/event-filter class and state/config fields.
- **Important symbols/config**:
  - `class StickyKeysFilter : public KWin::Plugin, public KWin::InputEventFilter`.
  - Overridden handlers: `keyboardKey(...)`, `pointerButton(...)`.
  - `enum KeyState { None, Latched, Locked }`.
  - Internal state:
    - `m_keyStates` per modifier key.
    - `m_modifiers` tracked set: Shift/Ctrl/Alt/AltGr/Meta.
    - Config toggles for lock, notifications, auto-off, bell.
    - `m_pressedModifiers` for concurrent-press detection.
- **Dependencies**:
  - KWin plugin/input/event APIs.
  - KF config watcher types (via included headers/transitive includes).
- **Integration role**: Defines public contract and core mutable state used by runtime state machine in `stickykeys.cpp`.
- **Risks**:
  - Uses `int` for key identifiers and maps/sets; depends on consistent Qt key enum handling.
  - Multiple inheritance (`Plugin` + `InputEventFilter`) requires careful lifecycle assumptions from KWin framework.
- **Study notes**:
  - Track where destructor/lifecycle is handled (not explicit here) to ensure config watcher and filter unregistration are safe on teardown.

