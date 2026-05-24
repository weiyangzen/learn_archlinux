# Research: sources/desktop/kwin/src/plugins/keynotification/keynotification.cpp

Source group: `group-011334-586d69fd21f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/keynotification/CMakeLists.txt`
- **Purpose:** Builds and installs the `KeyNotificationPlugin` as a KWin plugin.
- **Important symbols/config:**
  - `kcoreaddons_add_plugin(KeyNotificationPlugin INSTALL_NAMESPACE "kwin/plugins")`
  - `-DTRANSLATION_DOMAIN=\"kwin\"` for i18n catalog selection.
  - Sources: `main.cpp`, `keynotification.cpp`.
- **Dependencies:** Links `kwin`, `KF6::Notifications`, `KF6::I18n`, `XKB::XKB`.
- **Integration role:** Declares this module as a runtime-loadable compositor plugin under KWin’s plugin namespace.
- **Risks/study notes:** Translation domain is `kwin`, while runtime notifications use component `"kaccess"` (see cpp); worth checking cross-component i18n/notification expectations.

### `sources/desktop/kwin/src/plugins/keynotification/keynotification.cpp`
- **Purpose:** Runtime logic for emitting accessibility notifications (and optional bell) on lock LED and modifier state changes.
- **Important symbols/config:**
  - `KeyNotificationPlugin::KeyNotificationPlugin()`:
    - Watches `kaccessrc`, group `"Keyboard"` via `KConfigWatcher`.
    - Connects to `KeyboardInputRedirection::ledsChanged`.
    - Connects to `Xkb::modifierStateChanged`.
  - `loadConfig()` reads:
    - `kNotifyModifiers` → `m_enabled`
    - `ToggleKeysBeep` → `m_useBellWhenLocksChange`
  - `ledsChanged(LEDs leds)`:
    - Optional `Effect::SystemBell`.
    - Sends notifications for Caps/Num/Scroll lock transitions.
  - `modifiersChanged()`:
    - Sends notifications for Shift/Ctrl/Alt/Meta latch/unlatch transitions.
  - `sendNotification(eventId, text)` uses `KNotification`, component `"kaccess"`.
- **Dependencies:** KWin input stack (`input()`, `keyboard()`, `xkb()`), KWin effects API (`effects->provides`), KF6 i18n + notifications.
- **Integration role:** Bridges low-level input state transitions to user-facing accessibility feedback.
- **Risks/study notes:**
  - `m_enabled` (from `kNotifyModifiers`) gates both modifier and lock notifications; naming suggests possible semantic mismatch.
  - Notification event IDs are generic (`lockkey-locked/unlocked`, `modifierkey-latched/unlatched`) and reused across keys; downstream rules cannot distinguish key type by event ID alone.
  - `sendNotification` allocates with `new`; behavior relies on `KNotification` lifecycle semantics.

### `sources/desktop/kwin/src/plugins/keynotification/keynotification.h`
- **Purpose:** Declares plugin class and state.
- **Important symbols/config:**
  - `class KeyNotificationPlugin : public KWin::Plugin`
  - Private handlers: `loadConfig`, `ledsChanged`, `modifiersChanged`, `sendNotification`.
  - State fields: config watcher, enable flags, previous LED/modifier snapshots.
- **Dependencies:** `plugin.h`, `effect/globals.h`, `KConfigGroup`, `KConfigWatcher`, Qt meta-object (`Q_OBJECT`).
- **Integration role:** Defines plugin-facing interface used by factory in `main.cpp`.
- **Risks/study notes:** Initial `m_currentLEDs`/`m_currentModifiers` are default-initialized; first input callback behavior depends on zero/default state assumptions.

### `sources/desktop/kwin/src/plugins/keynotification/main.cpp`
- **Purpose:** Plugin factory and metadata binding for KWin plugin loading.
- **Important symbols/config:**
  - `KeyNotificationFactory : public KWin::PluginFactory`
  - `Q_PLUGIN_METADATA(... FILE "metadata.json")`
  - `create()` returns `std::make_unique<KWin::KeyNotificationPlugin>()`.
- **Dependencies:** KWin plugin ABI/interfaces (`plugin.h`), Qt plugin macros.
- **Integration role:** Entry point KWin uses to instantiate the plugin.
- **Risks/study notes:** Minimal logic; main correctness risk is metadata/ABI mismatch, not business logic.

### `sources/desktop/kwin/src/plugins/keynotification/metadata.json`
- **Purpose:** Declares plugin default enablement.
- **Important symbols/config:** `"KPlugin": { "EnabledByDefault": true }`.
- **Dependencies:** Consumed by Qt/KPlugin metadata loader via `Q_PLUGIN_METADATA`.
- **Integration role:** Ensures plugin is active by default in KWin plugin system.
- **Risks/study notes:** “Enabled by default” does not guarantee user-visible output; runtime behavior still depends on `kaccessrc` options (`kNotifyModifiers`, `ToggleKeysBeep`).

