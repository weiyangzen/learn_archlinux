# Research: sources/desktop/powerdevil/po/uk/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013327-ecf80a365766`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/uk/kcm_mobile_power.po`
- **Purpose:** Ukrainian localization for the mobile power-management KCM (battery info + basic power behavior controls).
- **Important symbols/config:** Time presets (`30 sec` … `Never`), power profiles (`Power Save/Balanced/Performance`), battery metadata fields (charge state, health, vendor/model/serial, chemistry), device type labels, and UI sentence fragments for dim/off/suspend timings.
- **Dependencies:** Extracted from `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML files (`ui/BatteryPage.qml`, `ui/Graph.qml`, `ui/main.qml`); uses KDE i18n context markers (`msgctxt`) and Ukrainian plural rules in header.
- **Integration role:** Supplies all user-visible text for the mobile KCM path, including shared power-profile vocabulary used elsewhere in PowerDevil UI.
- **Risks:** Repeated generic tokens (`Never`, `%1%`) rely on correct context; any source-string changes in QML/C++ can invalidate translations; commented obsolete entries (`#~`) indicate ongoing UI churn.
- **Study notes:** Compare terminology consistency with other PowerDevil PO files (especially profile names and sleep/charging wording).

## `sources/desktop/powerdevil/po/uk/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Ukrainian localization for the desktop “Power Management Profiles” KCM, including per-power-state policies and advanced/global settings.
- **Important symbols/config:** Power-button/lid/inactivity action labels; sleep-mode model variants (standby, hybrid, standby-then-hibernate); duration units and pluralized presets; battery threshold controls (low/critical/peripheral); charge limit controls; run-script triggers (enter/exit state, inactive); related-settings deep links.
- **Dependencies:** Strings from `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, and multiple QML config pages (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, etc.).
- **Integration role:** This is the main localized surface for configuring daemon behavior; maps directly to policy knobs users set for AC/battery/low-battery profiles.
- **Risks:** High i18n complexity (many plurals, accessibility labels, and long status texts); several strings explicitly warn about length constraints; PO revision date predates POT date, so new upstream strings may be pending.
- **Study notes:** Prioritize review of plural forms and action phrasing in timing-sensitive strings (sleep/shutdown warnings, “when locked” variants).

## `sources/desktop/powerdevil/po/uk/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Ukrainian localization for Plasma’s battery/power tray applet.
- **Important symbols/config:** Battery status states, remaining/charging time labels, health warnings, inhibition controls (manual/app-requested sleep/lock blocking), power profile UI and failure/status messages, package hint for `power-profiles-daemon`.
- **Dependencies:** QML components `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, `main.qml`.
- **Integration role:** User-facing runtime status/control layer on top of PowerDevil (quick toggles, inhibition management, profile switching, contextual notifications/tooltips).
- **Risks:** Regulatory/accessibility wording must stay precise (explicit higher-energy-consumption warning); many similar inhibition sentences can drift semantically; PO revision is older than POT generation (possible untranslated additions).
- **Study notes:** Cross-check inhibition phrasing consistency with daemon notifications and KCM wording to avoid contradictory user guidance.

## `sources/desktop/powerdevil/po/uk/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Ukrainian localization for Plasma “Brightness & Color” applet.
- **Important symbols/config:** Brightness level states, per-display brightness labels, keyboard backlight/color labels, Dark Mode toggle copy, Night Light states/phases/scheduling/transition messages.
- **Dependencies:** QML files `BrightnessItem.qml`, `DarkModeItem.qml`, `NightLightItem.qml`, `PopupDialog.qml`, `main.qml`, `KeyboardColorItem.qml`.
- **Integration role:** Frontend text for display/keyboard brightness and color-temperature controls, with links into Night Light and Power Management settings.
- **Risks:** Time/phase wording must match actual Night Light state machine; dense set of short status strings can become inconsistent across applet and notifications.
- **Study notes:** Validate consistency of “suspended/unavailable/not running” distinctions against backend state definitions.

## `sources/desktop/powerdevil/po/uk/plasma_runner_powerdevil.po`
- **Purpose:** Ukrainian localization for KRunner’s PowerDevil runner (query keywords + action descriptions).
- **Important symbols/config:** Search keywords (`power`, `suspend`, `hibernate`, `screen brightness <percent value>`, `dim screen`), action labels (`Sleep`, `Hibernate`, `Hybrid sleep`), brightness command results.
- **Dependencies:** `PowerDevilRunner.cpp`; this PO mixes non-translated command keywords (intentionally command-like) with localized explanatory text.
- **Integration role:** Enables command-palette style power actions and brightness control from KRunner.
- **Risks:** Keyword localization strategy is sensitive: changing command tokens can break discoverability/compatibility; PO is notably stale versus POT date, increasing drift risk.
- **Study notes:** Verify which keywords are expected to remain English versus localized aliases in current runner logic.

## `sources/desktop/powerdevil/po/uk/powerdevil.po`
- **Purpose:** Core Ukrainian localization for the PowerDevil daemon/system component (shortcuts, notifications, warnings, metadata).
- **Important symbols/config:** Global shortcut names (screen/keyboard brightness, suspend/hibernate/power off), low/critical battery notifications, critical-action countdown prompts (`Shut Down Now`, `Hibernate Now`, `Sleep Now`), AC/battery state transition messages, peripheral battery-low variants.
- **Dependencies:** Broad coverage across daemon/backend sources (`actions/bundled/*`, `controllers/*`, `powerdevilcore.cpp`, `powerdevilapp.cpp`, `powerdevilscreenbrightnessagent.cpp`).
- **Integration role:** Canonical runtime text for system notifications and power-event UX across KDE session.
- **Risks:** Safety-critical wording quality matters (countdowns and urgent prompts); many device-specific variants can diverge; obsolete legacy strings suggest long-term API/UI evolution.
- **Study notes:** Treat this file as terminology baseline for all PowerDevil-adjacent PO files, especially battery severity and action names.

