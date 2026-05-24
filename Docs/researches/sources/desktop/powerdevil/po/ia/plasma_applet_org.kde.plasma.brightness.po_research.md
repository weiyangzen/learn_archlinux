# Research: sources/desktop/powerdevil/po/ia/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013270-ac681edd51fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/ia/kcm_mobile_power.po`
- **Purpose:** Interlingua localization for the mobile power KCM (`plasma-settings`), covering battery info, usage graph, device battery types, screen timeout labels, and power profile labels.
- **Important symbols/config:** `Plural-Forms: nplurals=2; plural=n != 1;`, many `%1` placeholders, and context-tagged strings (`msgctxt`) for profile/device labels.
- **Dependencies:** Generated from strings in `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML (`ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`); consumed via KDE i18n/Gettext pipeline (`kde-format`).
- **Integration role:** Feeds translated text into the mobile-facing power settings UI and profile picker, keeping terminology aligned with shared PowerDevil concepts.
- **Risks:** Clear translation defect: `msgid "15 min"` is translated as `"10 min"` (behavior/UI mismatch risk). Also mixed untranslated English (`"Power Save"`) and localized forms may reduce UX consistency.
- **Study notes:** Prioritize placeholder/context validation and semantic QA for time/action strings; this file has user-visible policy labels where mistranslation changes meaning.

## `sources/desktop/powerdevil/po/ia/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Interlingua localization for the desktop PowerDevil profile/config KCM, including AC/Battery/Low Battery behavior, suspend modes, brightness rules, battery thresholds, and run-script triggers.
- **Important symbols/config:** Heavy use of `msgctxt` for accessibility/UI role clarity, singular/plural units (ms→years), and state-specific action labels (“when entering/exiting state”).
- **Dependencies:** Binds to C++ models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`) plus large QML surface (`GlobalConfig.qml`, `ProfileConfig.qml`, dialogs/editors).
- **Integration role:** Central text layer for advanced power policy authoring in System Settings; links to other KCMs (“Notifications”, “Shortcuts”, “Screen Locking”, etc.).
- **Risks:** Terminology drift and typos in many long strings can cause trust/usability issues; accessibility names must stay semantically exact. String-length-sensitive entries (“caution: watch for string length”) can cause clipping.
- **Study notes:** High-value review targets are critical battery actions, inactivity actions, and script-trigger labels because mistranslations can lead to wrong power behavior choices.

## `sources/desktop/powerdevil/po/ia/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Interlingua localization for Plasma battery applet UI: battery status, remaining/full time, inhibition controls (sleep/screen lock blocking), and power profile interaction.
- **Important symbols/config:** Frequent `%1%` placeholders, pluralized app-request messages, many accessibility-only status lines, and actionable buttons (`Unblock`, `Allow`, manual block toggle).
- **Dependencies:** QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`) plus backend state from PowerDevil/power-profiles daemon.
- **Integration role:** User-facing runtime control surface in Plasma panel; bridges passive status and active policy overrides (inhibitions + profile switching).
- **Risks:** Complex inhibition phrasing is easy to mistranslate and invert meaning (“blocked” vs “automatic”). Some grammar/spacing issues suggest QA gaps; could confuse safety/energy warnings.
- **Study notes:** Validate all inhibition permutations and profile-request plural forms first; these are cognitively dense and operationally important.

## `sources/desktop/powerdevil/po/ia/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Interlingua localization for Plasma brightness/color applet: display brightness, keyboard backlight/color, dark mode toggle, and Night Light status/scheduling.
- **Important symbols/config:** Phase/status taxonomy for Night Light (“Morning Transition”, “Day”, etc.), `%1K` color temperature placeholder, and `%1/%2%` brightness placeholders.
- **Dependencies:** QML modules (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`) and Night Light/theme subsystems.
- **Integration role:** Panel quick-controls for visual comfort and display power-related adjustments; complements battery/power applets.
- **Risks:** Temporal strings (“scheduled for”, “complete by”) must stay precise; mistranslations can mislead users about active color temperature state. Minor wording/typo noise present.
- **Study notes:** Focus QA on status-to-state correctness and placeholder rendering, especially in concise panel tooltips.

## `sources/desktop/powerdevil/po/ia/plasma_runner_powerdevil.po`
- **Purpose:** Interlingua localization for KRunner power commands (sleep/hibernate/hybrid and brightness commands).
- **Important symbols/config:** Keyword strings are functional triggers (not just labels), including trailing-space-sensitive forms (`"screen brightness "` / `"dim screen "`); includes command-description text and result labels.
- **Dependencies:** `PowerDevilRunner.cpp` command parser/matcher and KRunner plugin infrastructure.
- **Integration role:** Enables command-line-like power actions from launcher search, including direct brightness percentage setting.
- **Risks:** **Staleness risk is high** (`PO-Revision-Date: 2023-09-07` vs `POT-Creation-Date: 2025-11-17`): likely missing updates/new semantics. Translating trigger keywords too literally can break discoverability/matching expectations.
- **Study notes:** Treat keyword entries as API surface; verify whether localized keywords are aliases or replacements, and retest command matching behavior in IA locale.

## `sources/desktop/powerdevil/po/ia/powerdevil.po`
- **Purpose:** Core Interlingua localization for PowerDevil daemon/service, notifications, shortcuts, battery critical flow, and device-specific battery alerts.
- **Important symbols/config:** Global shortcut labels, critical countdown actions (`Shut Down Now`, `Hibernate Now`, `Sleep Now`), device-class low-battery notifications, and `%1/%2` placeholders with contextual labels.
- **Dependencies:** Core C++ units (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled actions, brightness agents/controllers) and KDE notification/shortcut systems.
- **Integration role:** Backbone translation layer for daemon-level runtime messaging across Plasma shell, notifications, and global actions.
- **Risks:** Safety-critical messaging (critical battery countdown/action) demands exactness; mistranslation may cause user inaction/data loss. Some text quality issues/typos persist in visible warnings.
- **Study notes:** Prioritize regression checks for critical battery path, AC plug/unplug transitions, and shortcut/action naming consistency across applets and KCMs.

