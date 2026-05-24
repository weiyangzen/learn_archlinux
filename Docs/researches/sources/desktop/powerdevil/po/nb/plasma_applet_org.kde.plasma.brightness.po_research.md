# Research: sources/desktop/powerdevil/po/nb/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013290-72becd04a784`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/nb/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Norwegian Bokmål localization for the Power Management KCM (“Advanced Settings” + per-profile configuration UI).
- **Important symbols/configuration:** PO header (`Language: nb`, `Plural-Forms: nplurals=2; plural=n != 1;`, `X-Text-Markup: kde4`), many `msgctxt` accessibility/UI contexts, pluralized duration units, power action labels, battery threshold labels, and script-trigger labels.
- **Dependencies:** Source strings from `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, and multiple QML files (`GlobalConfig.qml`, `ProfileConfig.qml`, etc.); KDE i18n formatting (`kde-format`).
- **Integration role:** Provides all user-visible text for configuring suspend/hibernate, brightness timing, battery levels, charge limits, profile switching, and script automation in System Settings.
- **Risks:** Contains `#, fuzzy` entries (not fully validated), potential terminology drift between “sleep/standby/hibernate,” and high placeholder sensitivity (`%1`, plural variants, accelerator markers) that can break UX clarity if inconsistent.
- **Study notes:** Cross-check fuzzy entries and wording consistency against current English source; verify accessibility-context strings stay semantically aligned (especially warnings about unsupported actions and energy usage).

## `sources/desktop/powerdevil/po/nb/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Norwegian Bokmål localization for the Plasma battery/power tray applet.
- **Important symbols/configuration:** Battery state strings, inhibition-management strings (manual/app blocking of sleep/lock), power-profile mode strings, notifications/tooltips, and pluralized app-request messages.
- **Dependencies:** QML applet components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`); power-profiles backend expectations (mentions `power-profiles-daemon`, TLP interaction).
- **Integration role:** Drives tray UI text for charge/discharge status, remaining time, manual sleep-lock blocking, and runtime profile mode explanations/errors.
- **Risks:** Multiple `fuzzy` and some empty translations (`msgstr ""`) indicate incomplete localization; inhibition text has nuanced states and legal/accessibility wording (EU energy-consumption notice) where mistranslation can create compliance/UX issues.
- **Study notes:** Prioritize unresolved inhibition/profile strings; validate distinction between “blocked by user,” “blocked by app,” and “prevented from blocking.”

## `sources/desktop/powerdevil/po/nb/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Norwegian Bokmål localization for the Plasma brightness/color tray applet.
- **Important symbols/configuration:** Brightness level labels, Night Light statuses/phases/transitions, dark mode/theme toggle text, keyboard backlight/color labels, and main tooltip/status strings.
- **Dependencies:** QML files (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`), KDE i18n placeholders (`%1%`, `%1K`, time placeholders).
- **Integration role:** Supplies UI strings for display brightness controls, Night Light state reporting, dark mode toggle, and quick actions from the tray popup.
- **Risks:** Some untranslated strings (e.g., Dark Mode/Theme-related) and `fuzzy` entry for applet title; incorrect phase/transition phrasing could mislead scheduling interpretation.
- **Study notes:** Audit untranslated/fuzzy strings first; verify “suspended/unavailable/not enabled/not running” distinctions remain clear and consistent.

## `sources/desktop/powerdevil/po/nb/plasma_runner_powerdevil.po`
- **Purpose:** Norwegian Bokmål localization for KRunner power commands plugin.
- **Important symbols/configuration:** Keyword triggers (`power`, `sleep`, `hibernate`, `screen brightness <percent value>`, `dim screen `), command descriptions, action labels (“Set Brightness to %1%”).
- **Dependencies:** `PowerDevilRunner.cpp`; KRunner keyword matching behavior and placeholder conventions (notably strings requiring trailing spaces).
- **Integration role:** Enables localized command discovery/execution for suspend/hibernate/hybrid sleep and brightness control via launcher search.
- **Risks:** Keyword translations can affect command discoverability; trailing-space keyword entries are fragile; terminology inconsistencies (“dvale/hvile”) may reduce match quality.
- **Study notes:** Verify localized keywords against actual matcher logic; test whether translated terms and spacing still trigger intended runner actions.

## `sources/desktop/powerdevil/po/nb/powerdevil.po`
- **Purpose:** Core Norwegian Bokmål localization for the PowerDevil daemon/service (notifications, shortcuts, app metadata, runtime power events).
- **Important symbols/configuration:** Global shortcut names, daemon app description/credits, battery low/critical notifications, AC/battery transition messages, emergency action prompts (`Shut Down Now`, `Sleep Now`, `Cancel`), device-specific battery alerts.
- **Dependencies:** Core C++ sources (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled action modules, brightness agent); KDE notification/shortcut subsystems.
- **Integration role:** Provides end-user messaging for service-level behavior across session events, hardware changes, low-power safeguards, and keyboard/screen brightness shortcuts.
- **Risks:** Several `fuzzy` and at least one empty translation; notification text quality is safety-relevant (critical battery countdown/actions), so ambiguity can cause user error.
- **Study notes:** Review all critical-warning/action strings first; ensure consistency between core daemon notifications and applet/KCM terminology for sleep, hibernate, and power-profile states.

