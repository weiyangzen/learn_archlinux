# Research: sources/desktop/powerdevil/po/it/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013274-6f5992da344b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/it/kcm_mobile_power.po`
- **Purpose:** Italian localization for the mobile-oriented PowerDevil KCM (battery info, battery types, timeout presets, power profile labels, screen/power actions).
- **Important symbols/config:** Standard PO header; `Plural-Forms: nplurals=2; plural=(n != 1);`; extensive `msgctxt` usage for disambiguation (`@option:combobox`, sentence fragments, `%1` placeholders).
- **Dependencies:** Source strings from `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML UI files (`ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`); KDE i18n/gettext pipeline.
- **Integration role:** Feeds translated labels into KDE System Settings/mobile power UI and battery detail views.
- **Risks:** Placeholder/context breakage (`%1%`, `%1 %2`), sentence-fragment translations that must compose naturally, and legacy `#~` entries causing confusion during maintenance.
- **Study notes:** This file is current-looking (POT 2026-03-08, revision 2026-03-09) and useful as a compact map of user-visible mobile power concepts.

## `sources/desktop/powerdevil/po/it/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Italian localization for advanced power profile configuration KCM (AC/battery profiles, suspend/lid/power button actions, battery thresholds, charge limits, script hooks).
- **Important symbols/config:** Rich accessibility/context markers (`@accessible:name`, `@info:status`, `@label:*`), pluralized duration units, accelerator markers (`&`), many “unsupported action” warnings.
- **Dependencies:** Strings originate from C++ models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`, `PowerKCM`) and multiple QML config pages.
- **Integration role:** Drives nearly all localized text in profile editing and global power policy configuration workflows.
- **Risks:** High UX sensitivity to mistranslation in safety-critical actions (critical battery behavior), plural/time unit correctness, and accelerator conflicts in Italian labels.
- **Study notes:** Large file with historical `#~` backlog; useful for tracing feature evolution (legacy “after inactivity” wording, old profile-management UX).

## `sources/desktop/powerdevil/po/it/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Italian localization for Plasma Battery applet UI (status, remaining time, health, inhibition controls, power profiles, context menu actions).
- **Important symbols/config:** Many accessibility strings and policy/legal-impact copy (higher energy consumption warning), plural forms for app-request counts, `%1` placeholders for times/percentages.
- **Dependencies:** QML components (`BatteryItem`, `InhibitionItem`, `PowerProfileItem`, `main.qml`, etc.) and backend states exposed by PowerDevil/Plasma.
- **Integration role:** User-facing translation layer for tray applet behavior, notifications, and control toggles (sleep/screen-lock inhibition, profile switching).
- **Risks:** Behavioral ambiguity if inhibition text is mistranslated; placeholder ordering errors; potential staleness (POT 2026-05-22 vs revision 2026-01-19).
- **Study notes:** Strong source for understanding new inhibition model semantics (`Allow`/`Unblock`, app-level overrides, manual block state).

## `sources/desktop/powerdevil/po/it/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Italian localization for Brightness & Color applet (display/keyboard brightness, Night Light, dark mode, keyboard color).
- **Important symbols/config:** Status-phase vocabulary for Night Light (morning/day/evening/night), `%1K` temperature placeholder, mixed action labels (`Configure…`, suspend/resume semantics).
- **Dependencies:** QML files (`BrightnessItem.qml`, `NightLightItem.qml`, `PopupDialog.qml`, `main.qml`, `DarkModeItem.qml`).
- **Integration role:** Localizes quick controls and status narration in the Plasma tray brightness/color popup.
- **Risks:** Time/phase wording must remain precise; minor punctuation/ellipsis consistency issues can impact polish; ambiguity around “On/Off” contexts.
- **Study notes:** Good reference for KDE’s current terminology split between “Night Light status” and “phase”.

## `sources/desktop/powerdevil/po/it/plasma_runner_powerdevil.po`
- **Purpose:** Italian localization for PowerDevil’s KRunner plugin (keywords and action descriptions for sleep/hibernate/brightness commands).
- **Important symbols/config:** Keyword strings that must be discoverable in search (`power`, `sleep`, `screen brightness <percent value>`), no-c-format note for `%` handling, trailing-space keyword contexts.
- **Dependencies:** `PowerDevilRunner.cpp` command parsing and action listing in KRunner.
- **Integration role:** Determines how Italian users invoke power commands via launcher text queries.
- **Risks:** Very high sensitivity to exact keyword phrasing and required spaces; outdated translation metadata (revision 2023-09-07 vs POT 2025-11-17) suggests possible untranslated/new logic.
- **Study notes:** Prioritize auditing for command-trigger regressions after parser or keyword changes.

## `sources/desktop/powerdevil/po/it/powerdevil.po`
- **Purpose:** Core Italian localization for PowerDevil daemon/service messages: shortcuts, notifications, battery warnings, charging events, low/critical battery actions.
- **Important symbols/config:** Shortcut/action naming contexts, actionable critical-battery notification buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`), device-specific low-battery message variants.
- **Dependencies:** C++ daemon modules (`powerdevilcore.cpp`, action plugins, brightness agents, app metadata files).
- **Integration role:** Central translation surface for runtime behavior across notifications, OSD/status text, and global shortcut naming.
- **Risks:** Safety-critical wording quality (shutdown/suspend timers), placeholder interpolation (`%1% Remaining`, vendor/product names), and consistency across overlapping terms (“Sleep”, “Suspend”, “Hibernate”).
- **Study notes:** Broadest semantic coverage in this group; most useful file for mapping PowerDevil runtime events to user-visible communication.

