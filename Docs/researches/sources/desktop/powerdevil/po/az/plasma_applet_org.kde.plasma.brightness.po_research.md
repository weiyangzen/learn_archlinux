# Research: sources/desktop/powerdevil/po/az/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013233-a1d33a4c7093`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/az/kcm_mobile_power.po`
- **Purpose**: Azerbaijani localization for the mobile-focused PowerDevil KCM (`plasma-settings`), covering battery info UI, device battery labels, timeout presets, and power profile labels.
- **Important symbols/config**: `Plural-Forms: nplurals=2; plural=(n != 1);`, heavy use of `msgctxt` for disambiguation (`@option:combobox`, formatted `%1%` placeholders), and source anchors to `mobilepower.cpp`, `PowerProfileModel.cpp`, `ui/*.qml`.
- **Dependencies**: KDE i18n pipeline (`kde-format`), QML UI text binding, upstream POT extraction dates.
- **Integration role**: Supplies user-facing strings for battery details page and quick power controls in mobile Plasma settings.
- **Risks**: Mixed legacy/obsolete entries (`#~`) indicate churn; phrasing consistency issues may appear across “charging/not charging” states and battery technology names.
- **Study notes**: Validate placeholder fidelity (`%1`, `%1%`) and sentence-fragment translations used in composed UI text (e.g., “Dim screen after …”).

## `sources/desktop/powerdevil/po/az/kcm_powerdevilprofilesconfig.po`
- **Purpose**: Azerbaijani localization for advanced/profile-based PowerDevil settings KCM.
- **Important symbols/config**: Extensive context-tagged strings for accessibility labels, warnings, and action descriptions; pluralized time units in `DurationPromptDialog.qml`; profile-state labels (“On AC Power”, “On Battery”, “On Low Battery”).
- **Dependencies**: `PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`, and multiple QML settings pages (`GlobalConfig.qml`, `ProfileConfig.qml`, etc.).
- **Integration role**: Drives full-text UX for configuring suspend actions, brightness timers, battery thresholds, charge limits, and script-run conditions.
- **Risks**: Large surface area increases chance of inconsistency/typos; many conditional/warning strings are safety-relevant; custom-duration strings require strict plural correctness.
- **Study notes**: Prioritize QA on accessibility names, power-action semantics, and timing strings that map to critical behaviors.

## `sources/desktop/powerdevil/po/az/plasma_applet_org.kde.plasma.battery.po`
- **Purpose**: Azerbaijani strings for Plasma battery/power tray applet.
- **Important symbols/config**: Status/state strings (`Charging`, `Not Charging`, `Fully Charged`), inhibition controls (`Unblock`/`Allow`), power profile text, app-request messages, and `%1` placeholders for time/percent/app names.
- **Dependencies**: QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`) and daemon-reported runtime states.
- **Integration role**: User-facing battery state, inhibition management, profile switching feedback, and contextual warnings in the system tray.
- **Risks**: `POT-Creation-Date` (2026-05-22) is newer than `PO-Revision-Date` (2026-03-04), suggesting possible lag; several obsolete/fuzzy historical entries show ongoing text migration; mistranslation risk in thermal/lap-detection performance warnings.
- **Study notes**: Reconcile wording with upstream current semantics, especially inhibition messages and performance mode limitation reasons.

## `sources/desktop/powerdevil/po/az/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose**: Azerbaijani localization for the Brightness & Color applet (display brightness, keyboard backlight, dark mode, Night Light).
- **Important symbols/config**: Enumerated brightness labels (`Off/Low/Medium/High/On`), Night Light phase/status strings, time placeholders, and action labels (`Configure…`, `Suspend`).
- **Dependencies**: QML modules (`BrightnessItem`, `NightLightItem`, `DarkModeItem`, popup dialog) and display/night-light backend state.
- **Integration role**: Provides all runtime labels/tooltips/status lines in the brightness/color popup.
- **Risks**: UX clarity risk for subtle Night Light state transitions (scheduled vs active); punctuation/casing consistency affects polish.
- **Study notes**: Verify dynamic status phrasing with real transitions and ensure `%1` time/temperature placeholders remain intact.

## `sources/desktop/powerdevil/po/az/plasma_runner_powerdevil.po`
- **Purpose**: Azerbaijani localization for KRunner PowerDevil runner commands and descriptions.
- **Important symbols/config**: Keyword `msgctxt` entries are command triggers (`power`, `sleep`, `screen brightness ` with required trailing space), plus action labels/descriptions and `%1%` formatting.
- **Dependencies**: `PowerDevilRunner.cpp` parsing and matching logic; keyword exactness is functional, not only cosmetic.
- **Integration role**: Enables localized discoverability/execution of suspend/hibernate/brightness commands from KRunner.
- **Risks**: High regression potential if keyword strings are mistranslated or spacing placeholders altered; revision is old vs POT (`PO-Revision-Date` 2024-06-11 vs POT 2025-11-17), likely stale.
- **Study notes**: Treat keyword translations as interface contracts; test localized query matching end-to-end.

## `sources/desktop/powerdevil/po/az/powerdevil.po`
- **Purpose**: Core Azerbaijani localization for the PowerDevil daemon/service and global shortcuts.
- **Important symbols/config**: Shortcut category/action names, battery/power notifications, critical-action countdown messages, device-specific battery alerts, `%1/%2` placeholders, and translator metadata.
- **Dependencies**: Core C++ components (`powerdevilcore.cpp`, action modules, brightness agents, app metadata) and notification/action framework.
- **Integration role**: Supplies daemon-level notifications, warnings, and shortcut labels across the desktop power stack.
- **Risks**: Active fuzzy markers and at least one untranslated active string (`msgstr ""` for `The battery in “%1” is running low.`) can surface English or empty output; safety-critical low/critical battery messaging must be exact.
- **Study notes**: Audit all fuzzy/untranslated entries first, then validate terminology consistency across “sleep/hibernate/shutdown” and device-battery warning variants.

