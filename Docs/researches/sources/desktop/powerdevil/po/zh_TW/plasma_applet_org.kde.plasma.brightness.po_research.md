# Research: sources/desktop/powerdevil/po/zh_TW/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013332-490745d9052f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/zh_TW/kcm_mobile_power.po`
- **Purpose:** Traditional Chinese localization for the mobile-oriented PowerDevil KCM (`plasma-settings`), covering battery info views and quick power controls.
- **Important symbols/config:** Header defines `Language: zh_TW`, `Plural-Forms: nplurals=1; plural=0;`, and maps UI strings from `mobilepower.cpp`, `PowerProfileModel.cpp`, `ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`.
- **Dependencies:** KDE i18n/gettext pipeline (`msgid/msgstr`, `kde-format`, `msgctxt`), and runtime QML/C++ keys must match source exactly.
- **Integration role:** Supplies localized labels for timeout presets, battery states/technologies, device categories, and power profile names in mobile battery settings UI.
- **Risks:** Context-sensitive strings (`msgctxt`) and `%1` placeholders can break meaning if mistranslated; stale `#~` obsolete entries can mislead maintainers during updates.
- **Study notes:** Compare terminology consistency with other PowerDevil catalogs (`Power Save/Balanced/Performance`, charge/suspend wording) to avoid cross-module UX drift.

### `sources/desktop/powerdevil/po/zh_TW/kcm_powerdevilprofilesconfig.po`
- **Purpose:** zh_TW translations for the main Power Management profile/config KCM, especially advanced policy configuration.
- **Important symbols/config:** Extensive coverage of `PowerButtonActionModel`, `SleepModeModel`, `PowerProfileModel`, and QML pages (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, `RunScriptEdit.qml`).
- **Dependencies:** KDE System Settings KCM UI strings, gettext plural handling (`msgid_plural` with single zh_TW form), accessibility labels (`@accessible:name`), and status/help text (`@info:*`).
- **Integration role:** Localizes critical battery thresholds/actions, suspend and lid/power-button behavior, display dim/off timers, charge limits, and script-trigger automation.
- **Risks:** High placeholder density (`%1`, quoted state names) and long explanatory strings increase truncation/layout risk; mistranslating action labels could cause user misconfiguration of power behavior.
- **Study notes:** Review consistency between similar labels (“Sleep/Standby/暫停”, “Power profile/設定檔”) and verify old `#~` migration history when reconciling upstream string renames.

### `sources/desktop/powerdevil/po/zh_TW/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** zh_TW localization for Plasma’s battery/power applet UI and status messaging.
- **Important symbols/config:** Strings tied to `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, `main.qml`; includes pluralized app-request notices and accessibility-only texts.
- **Dependencies:** Plasma applet QML, PowerDevil inhibition/power-profile backends, gettext context tags for nuanced states.
- **Integration role:** Presents live battery state, time estimates, inhibition controls (sleep/screen-lock blocking), and power-profile switching/error messaging in the panel applet.
- **Risks:** Safety/energy-regulation phrasing must stay precise; subtle differences between “blocked/disabled/suspended” are behavior-critical; app-provided reason strings (`%2`) require robust formatting.
- **Study notes:** Check consistency with KCM wording and daemon notifications so users see the same terminology for identical states across applet and settings.

### `sources/desktop/powerdevil/po/zh_TW/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** zh_TW translations for Plasma Brightness & Color applet (display brightness, keyboard backlight/color, dark mode, night light).
- **Important symbols/config:** Covers `BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`; includes phase/state labels and time-based status messages.
- **Dependencies:** Plasma workspace brightness/night-light modules plus gettext context for concise UI statuses.
- **Integration role:** Localizes interaction/status strings used in panel popup, tooltips, and quick actions (`Configure…`, suspend/resume night light, scroll/middle-click hints).
- **Risks:** Time placeholder messages (`%1`) and phase naming must be clear to avoid user confusion; short labels (“On/Off/Low/High”) are sensitive to ambiguity in constrained UI.
- **Study notes:** Validate parity with battery applet terminology for shared concepts (power management entrypoints, configure actions).

### `sources/desktop/powerdevil/po/zh_TW/plasma_runner_powerdevil.po`
- **Purpose:** zh_TW localization for the KRunner PowerDevil runner commands and descriptions.
- **Important symbols/config:** Keyword-focused entries from `PowerDevilRunner.cpp` (`power`, `suspend`, `hibernate`, `screen brightness <percent value>`, trailing-space command prefixes).
- **Dependencies:** KRunner matching logic depends on exact localized trigger tokens and formatting notes in `msgctxt`.
- **Integration role:** Enables users to discover and execute power/sleep/brightness actions via launcher search in Traditional Chinese.
- **Risks:** Command-keyword translations can affect discoverability and parser behavior; strings requiring trailing spaces are fragile and easy to “clean up” incorrectly.
- **Study notes:** Preserve intent comments in `msgctxt` during updates; test localized commands interactively after translation changes.

### `sources/desktop/powerdevil/po/zh_TW/powerdevil.po`
- **Purpose:** Core zh_TW translation catalog for the PowerDevil daemon and bundled actions/notifications.
- **Important symbols/config:** Covers daemon/app metadata (`powerdevilapp.cpp`), core runtime notifications (`powerdevilcore.cpp`), brightness controllers, and global shortcut labels.
- **Dependencies:** PowerDevil daemon, KDE notification system, global shortcuts, activity manager integration, and device/battery event sources.
- **Integration role:** Provides user-facing strings for low/critical battery warnings, AC/battery transitions, shutdown/hibernate/sleep countdown prompts, and hardware brightness shortcut actions.
- **Risks:** These strings surface critical power events; mistranslation can cause wrong user response timing (for example countdown actions). Placeholder/device-name formatting must remain intact.
- **Study notes:** Prioritize semantic accuracy over literal translation for warning/action prompts; align wording with KCM/applet catalogs to reduce cognitive mismatch across the stack.

