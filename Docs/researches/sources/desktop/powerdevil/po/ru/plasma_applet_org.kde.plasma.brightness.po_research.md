# Research: sources/desktop/powerdevil/po/ru/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013305-15a76994096c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/ru/kcm_mobile_power.po`
- **Purpose:** Russian localization for the mobile Power KCM UI (`plasma-settings`), covering battery info, usage graph, device battery types, screen timeout controls, and power profile labels.
- **Important symbols/config:** PO header has Russian plural rule (`nplurals=4`); key contexts include `@option:combobox Power profile`, `%1%`/`%1 %` placeholders, and sentence-fragment labels used in composed settings text.
- **Dependencies:** Strings map to `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML files (`ui/BatteryPage.qml`, `ui/Graph.qml`, `ui/main.qml`).
- **Integration role:** Feeds translated strings into the mobile power settings module and battery detail views.
- **Risks:** Fragment-style labels may read awkwardly if reused out of context; percent formatting appears in multiple forms (`%1%` vs `%1 %`) and must stay aligned with source context.
- **Study notes:** Check consistency of power-profile and sleep wording against other PowerDevil RU catalogs to avoid cross-module terminology drift.

## `sources/desktop/powerdevil/po/ru/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Russian localization for advanced PowerDevil profile configuration in System Settings (AC/Battery/Low Battery profiles, suspend behavior, brightness, run-script hooks, thresholds, charge limits).
- **Important symbols/config:** Dense use of context-tagged UI strings (`@label`, `@accessible:name`, `@info:status`, pluralized duration units, `Custom…` entries); models include `PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`.
- **Dependencies:** References `PowerKCM.cpp` plus QML pages (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, `RunScriptEdit.qml`, `TimeDurationComboBox.qml`).
- **Integration role:** Main RU string source for power profile editing flows and policy warnings.
- **Risks:** `PO-Revision-Date` (2025-11-27) predates `POT-Creation-Date` (2026-02-07), so new strings may be incomplete; visible wording issues/typos exist (e.g., repeated/awkward phrases), which can degrade UX clarity in warning text.
- **Study notes:** Prioritize QA on long explanatory strings and inactivity/lid/power-button warnings; these are high-impact and easy to regress semantically.

## `sources/desktop/powerdevil/po/ru/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Russian localization for the Plasma Battery applet: battery state, charge/health, time estimates, inhibition controls, and power profile switching feedback.
- **Important symbols/config:** Covers `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`; includes accessibility-only text and regulatory energy-consumption warning phrasing.
- **Dependencies:** Plasma applet QML components and PowerDevil/power-profile backend state exposed to the applet.
- **Integration role:** User-facing translation layer for tray popup/status text and interaction hints (scroll/middle-click actions).
- **Risks:** `PO-Revision-Date` (2026-01-28) is older than POT (2026-05-22), indicating probable staleness; many nuanced inhibition strings increase risk of subtle mistranslation in app-policy messaging.
- **Study notes:** Validate plural branches and near-duplicate inhibition messages carefully; semantic differences are small but behavior-critical.

## `sources/desktop/powerdevil/po/ru/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Russian localization for the Brightness & Color applet (display brightness, keyboard backlight/color, dark mode, night light states/transitions).
- **Important symbols/config:** Status taxonomies for night light (`Suspended`, transitions, scheduled/completion times), `%1%` and `%1K` placeholders, and action labels (`Configure…`, suspend/resume hints).
- **Dependencies:** QML files: `BrightnessItem.qml`, `DarkModeItem.qml`, `NightLightItem.qml`, `PopupDialog.qml`, `main.qml`.
- **Integration role:** Provides RU text for brightness/color tray UI and related quick actions.
- **Risks:** Time/temperature placeholder strings are sensitive to formatting; transition-state messages are similar and can be swapped accidentally during updates.
- **Study notes:** Keep terminology consistent for “Night Light” across status lines, actions, and settings links.

## `sources/desktop/powerdevil/po/ru/plasma_runner_powerdevil.po`
- **Purpose:** Russian localization for the KRunner PowerDevil runner: suspend/hibernate/hybrid actions and brightness command parsing/help text.
- **Important symbols/config:** Keyword entries (including required trailing spaces for some commands), action descriptions, and formatted command patterns like `screen brightness <percent value>`.
- **Dependencies:** `PowerDevilRunner.cpp` command matching and result listing behavior.
- **Integration role:** Enables Russian query terms and localized command descriptions in KRunner power actions.
- **Risks:** `PO-Revision-Date` (2024-02-18) is much older than POT (2025-11-17), high chance of missing/new strings; keyword translations are fragile because small token changes can break discoverability.
- **Study notes:** Re-test command triggers in RU locale after updates, especially terms with trailing spaces and multi-keyword synonyms.

## `sources/desktop/powerdevil/po/ru/powerdevil.po`
- **Purpose:** Core Russian localization for the PowerDevil daemon: global shortcut names, daemon metadata, battery/power notifications, low/critical battery countdown actions.
- **Important symbols/config:** Strings span bundled actions (`dpms`, button handling, brightness, power profile), core notifications from `powerdevilcore.cpp`, and app metadata from `powerdevilapp.cpp`.
- **Dependencies:** Multiple C++ components (`actions/bundled/*`, controllers, `powerdevilcore.cpp`, `powerdevilscreenbrightnessagent.cpp`).
- **Integration role:** Central RU message catalog for daemon-level prompts, warnings, and user-facing power events across Plasma.
- **Risks:** `PO-Revision-Date` (2025-10-30) predates POT (2026-04-28); file contains fuzzy/unsettled areas and at least one empty translation (`msgstr ""` for a low-battery device sentence), which can leak source-language text.
- **Study notes:** Highest-priority cleanup target in this group due to breadth and runtime impact; audit fuzzy/empty entries first, then terminology consistency (`sleep/standby/hibernate`) across shortcuts and notifications.

