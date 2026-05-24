# Research: sources/desktop/powerdevil/po/ar/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013230-646336f03a5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/ar/kcm_mobile_power.po`
- **Purpose:** Arabic localization for the Plasma Mobile power KCM (battery info, screen timeout, suspend timing, power profile labels).
- **Important symbols/config:** `msgctxt` is used for disambiguation (notably power profiles and formatted `%1%` strings); Arabic plural rule is declared (`nplurals=6`); references point to `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML UI files.
- **Dependencies:** KDE i18n/Gettext pipeline, KI18n formatting (`kde-format`), and runtime strings emitted by QML/C++ in PowerDevil mobile UI.
- **Integration role:** Supplies end-user Arabic text for mobile battery page, graph labels, device battery type labels, and per-action timeout choices.
- **Risks:** Placeholder formatting consistency (`%1 %` vs `%1%`) must match source expectations; stale commented-out entries (`#~`) indicate historical string churn.
- **Study notes:** Verify consistency of “Power Profile/تشكيلة الطاقة” terminology across all PowerDevil Arabic catalogs.

### `sources/desktop/powerdevil/po/ar/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Arabic localization for advanced PowerDevil profile configuration KCM (AC/Battery/Low Battery profiles, sleep actions, brightness, charge limits, script hooks).
- **Important symbols/config:** Heavy use of `msgctxt` for accessibility and UI semantics; extensive pluralized time-unit strings; includes profile action models (`PowerButtonActionModel`, `SleepModeModel`, `PowerProfileModel`) and many QML forms (`GlobalConfig.qml`, `ProfileConfig.qml`).
- **Dependencies:** KDE System Settings KCMs, QML form controls, and PowerDevil backend capabilities (supported sleep modes, lid actions, profile switching).
- **Integration role:** Core localization layer for desktop power policy editing and warning/status messages.
- **Risks:** Several strings look linguistically inconsistent/possibly typo-prone (example: `شغّلب عد %1 ثانية`); plural forms for some zero cases may be awkward; wrong phrasing can mislead in high-impact settings (critical battery actions).
- **Study notes:** Prioritize QA on plural/time templates and accessibility labels because they are reused in many controls.

### `sources/desktop/powerdevil/po/ar/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Arabic localization for the Plasma battery applet (status text, inhibition controls, power profile quick switching, battery health and estimates).
- **Important symbols/config:** Rich `msgctxt` usage for accessibility-only strings and app-inhibition messaging; pluralized app-count notifications; references include `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`.
- **Dependencies:** Plasma applet runtime, PowerDevil inhibition API, power profile daemon integration, and battery telemetry.
- **Integration role:** User-facing text for tray popup/tooltip behavior and policy controls (block/unblock sleep + screen lock, profile mode feedback).
- **Risks:** Inhibition text is policy-sensitive; mistranslation can invert meaning (“block” vs “allow”); performance/profile warnings must stay precise.
- **Study notes:** Check semantic consistency for “sleep”, “suspend”, and “screen locking” across button labels and status lines.

### `sources/desktop/powerdevil/po/ar/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Arabic localization for the Plasma Brightness & Color applet (screen/keyboard brightness, Night Light, Dark Mode).
- **Important symbols/config:** Status-phase strings for Night Light transitions, temperature placeholders (`%1K`), and action labels (`Suspend`, `Configure…`, `Enable and Configure…`).
- **Dependencies:** Plasma workspace applet UI, Night Light subsystem, theme/dark-mode toggles, keyboard backlight controls.
- **Integration role:** Provides localized operational states and controls for quick brightness/color adjustments.
- **Risks:** Time/transition status strings are user guidance; ambiguous wording can cause wrong expectation about schedule vs completion.
- **Study notes:** Validate consistency of “suspended/unavailable/not enabled/not running” distinctions for troubleshooting clarity.

### `sources/desktop/powerdevil/po/ar/plasma_runner_powerdevil.po`
- **Purpose:** Arabic localization for PowerDevil KRunner plugin keywords and action descriptions (sleep/hibernate/brightness commands).
- **Important symbols/config:** Keyword entries require exact usability in search (`power`, `suspend`, `dim screen`, `screen brightness <percent value>`); includes trailing-space-sensitive keywords.
- **Dependencies:** KRunner matcher behavior and PowerDevil runner command parsing.
- **Integration role:** Enables Arabic users to discover and invoke power actions via launcher query terms.
- **Risks:** Keyword translation choices directly affect discoverability; placeholders and trailing-space constraints are easy to break; mixed-language placeholder `<percent value>` should remain parse-safe.
- **Study notes:** Test interactive matching for translated keywords and numeric brightness commands in Arabic locale.

### `sources/desktop/powerdevil/po/ar/powerdevil.po`
- **Purpose:** Main Arabic catalog for PowerDevil daemon/core messages: notifications, global shortcuts, battery alerts, charging state, and app metadata.
- **Important symbols/config:** Includes translator metadata, global shortcut labels, battery warning/critical countdown actions, and device-specific low-battery notifications; references core C++ files (`powerdevilcore.cpp`, action controllers, brightness agents).
- **Dependencies:** PowerDevil daemon, KDE notifications, global shortcut framework, hardware/UPower-like battery events, profile/action controllers.
- **Integration role:** Central localization for runtime daemon behavior visible across desktop notifications, action prompts, and shortcut naming.
- **Risks:** High-impact strings drive shutdown/hibernate/sleep decisions; mistranslation or tone ambiguity can affect user response during critical battery events.
- **Study notes:** Focus review on critical battery countdown prompts/buttons and hardware-state notifications (plugged/unplugged/insufficient power).

