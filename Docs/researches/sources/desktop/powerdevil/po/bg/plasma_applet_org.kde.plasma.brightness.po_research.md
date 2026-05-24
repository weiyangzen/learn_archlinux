# Research: sources/desktop/powerdevil/po/bg/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013236-4eeee6b1e418`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/bg/kcm_mobile_power.po`
- **Purpose:** Bulgarian localization for the mobile-oriented PowerDevil KCM (battery info + quick power behavior controls in QML/C++).
- **Important symbols/config:** Standard gettext PO header, `Plural-Forms: nplurals=2; plural=n != 1;`, heavy use of `msgctxt` for disambiguation (power profile labels, `%1` placeholders).
- **Dependencies:** KDE i18n pipeline (`kde-format`), source keys from `mobilepower.cpp`, `PowerProfileModel.cpp`, `ui/*.qml`.
- **Integration role:** Supplies UI text for battery state labels, battery technology names, device types, timeout presets, and power profile picker in the mobile power settings surface.
- **Risks:** Placeholder-sensitive strings (`%1`, `%1%`) must remain exact; mixed terminology quality can affect UX clarity (for example some literal phrasing like “Usage Graph” translation).
- **Study notes:** Cross-check consistency with other PowerDevil BG files for shared terms (`Charging`, `Power Profile`, `Never`) to avoid divergent wording between applet and KCM.

### `sources/desktop/powerdevil/po/bg/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Bulgarian localization for the main Power Management configuration KCM, including per-profile behavior (AC/Battery/Low Battery) and advanced/global settings.
- **Important symbols/config:** Very broad coverage of actions/models (`PowerButtonActionModel`, `SleepModeModel`, `PowerProfileModel`) and QML forms (`GlobalConfig.qml`, `ProfileConfig.qml`, duration dialogs, script runner fields).
- **Dependencies:** KDE Frameworks i18n + QML/C++ models; pluralized units (`millisecond`..`year`) and many accessibility contexts (`@accessible:name`, `@info:whatsthis`).
- **Integration role:** Text backbone for all major power policy controls: inactivity action, lid close behavior, dim/off timers, charge limits, media pause on suspend, run-script automation.
- **Risks:** High placeholder/plural complexity (`%1`, singular/plural variants, “Custom…” paths) increases chance of grammar or formatting regressions; long status strings risk UI truncation.
- **Study notes:** Prioritize QA on units/plurals and accessibility labels; verify consistency between combo-box labels and explanatory status messages for unsupported actions.

### `sources/desktop/powerdevil/po/bg/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Bulgarian localization for Plasma “Power & Battery” applet (tray popup + compact text/status + power profile/inhibition controls).
- **Important symbols/config:** Covers battery state text, remaining/charging time, inhibition messaging, profile switching states, and app-requested profile activation explanations.
- **Dependencies:** QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`), KDE i18n markers (`kde-format`, `kde-kuit-format` for `<nl/>`, `<command>`).
- **Integration role:** User-facing operational layer for runtime power status and controls (manual block sleep/lock, profile switch, tooltip/status narration).
- **Risks:** Complex conditional messaging around inhibition and app blocking can become inconsistent; accessibility-specific strings must stay semantically aligned with visible labels; contains obsolete `#~` entries that may hide terminology drift over time.
- **Study notes:** Review wording consistency for “sleep/lock blocking” scenarios and ensure profile-mode warnings (heat/lap detection) remain precise and non-ambiguous.

### `sources/desktop/powerdevil/po/bg/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Bulgarian localization for Plasma “Brightness & Color” applet (screen/keyboard brightness, Night Light, Dark Mode, keyboard color).
- **Important symbols/config:** Status-phase vocabulary for Night Light (day/night/transition/suspended), brightness percentage placeholders, quick actions (`Configure…`, suspend/resume behavior).
- **Dependencies:** QML files (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`) and shared Power Management action link.
- **Integration role:** Provides text for brightness controls and color-temperature workflow in the system tray UI.
- **Risks:** Time-placeholder status lines (`%1`) and state labels can easily desync with actual logic; slight wording inconsistencies may confuse “suspended” vs “not enabled/not running”.
- **Study notes:** Validate state-machine wording against runtime states in `NightLightItem.qml` and ensure keyboard/display brightness labels remain distinct.

### `sources/desktop/powerdevil/po/bg/plasma_runner_powerdevil.po`
- **Purpose:** Bulgarian localization for KRunner PowerDevil runner (query keywords + action descriptions for sleep/hibernate/brightness commands).
- **Important symbols/config:** Keyword-trigger strings (`power`, `sleep`, `hibernate`, `screen brightness `, `dim screen`) and command descriptions; one keyword explicitly must end with a space.
- **Dependencies:** `PowerDevilRunner.cpp`, KRunner matching behavior, gettext contexts explaining strict keyword semantics.
- **Integration role:** Enables discoverable power commands from launcher search and direct brightness-setting intents.
- **Risks:** **High** for command usability if translated keywords are inaccurate or spacing is altered (notably trailing-space entries); PO is old (`PO-Revision-Date: 2023-09-15`) relative to POT date, implying likely stale translations.
- **Study notes:** Re-test translated trigger phrases in KRunner; verify the `%1%` rendering and parser expectations for `<percent value>` hints.

### `sources/desktop/powerdevil/po/bg/powerdevil.po`
- **Purpose:** Core Bulgarian localization for the PowerDevil daemon/service: notifications, global shortcuts, device/battery alerts, AC/battery transitions, critical actions.
- **Important symbols/config:** Strings tied to C++ backend (`powerdevilcore.cpp`, bundled actions, brightness agent), includes shortcut names and critical countdown dialogs (“Shut Down Now”, “Hibernate Now”, “Sleep Now”).
- **Dependencies:** PowerDevil daemon runtime, notification system, global shortcut infrastructure, hardware event handling (battery/device/AC state).
- **Integration role:** Main text surface for system-level power events and urgent user prompts across Plasma session.
- **Risks:** Contains `fuzzy` markers and at least one empty `msgstr` (`The battery in “%1” is running low.`), which can cause English fallback and inconsistent UX; critical-alert phrasing must stay exact to avoid user-action mistakes.
- **Study notes:** Prioritize translation completeness/cleanup in this file first (fuzzy + empty entries), then terminology normalization for device battery warnings (mouse/keyboard/phone/Bluetooth).

