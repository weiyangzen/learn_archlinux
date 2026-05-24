# Research: sources/desktop/powerdevil/po/ro/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013304-b99c90a72491`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/ro/kcm_mobile_power.po`
- **Purpose**: Romanian localization for the mobile-oriented PowerDevil KCM UI (`plasma-settings`), covering battery info pages, charge graph, device battery labels, screen timeout controls, and power profile labels.
- **Important symbols/config**: Standard PO header with `Language: ro`, Romanian `Plural-Forms` (3 forms), and many context-qualified entries (`msgctxt`) for power profile options and formatted percentages (`%1 %`, `%1%`).
- **Dependencies**: Gettext PO pipeline, KDE i18n tooling (`kde-format`, Lokalize), and source strings from `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML files under `ui/`.
- **Integration role**: Supplies runtime translated strings for the mobile power settings module in System Settings / Plasma Settings on Romanian locale systems.
- **Risks**: Placeholder/context drift (`%1`, charge formatting), ambiguity between “Sleep/Suspend” wording across modules, and stale obsolete entries (`#~`) that can hide historical semantic changes.
- **Study notes**: Keep an eye on consistency of battery-technology terminology and action verbs across KCM/appet/daemon PO files.

## `sources/desktop/powerdevil/po/ro/kcm_powerdevilprofilesconfig.po`
- **Purpose**: Romanian localization for the advanced power-profile configuration KCM, including idle/lid/power-button actions, brightness behavior, battery thresholds, charge limits, run-script hooks, and related-settings links.
- **Important symbols/config**: Heavy use of `msgctxt` for accessibility labels, button semantics, and pluralized duration units (milliseconds→years); many UI accelerator markers (`&`) that must remain unique per form.
- **Dependencies**: QML-driven KCM (`ui/*.qml`) and model classes (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`), plus KDE i18n extraction/merge flow.
- **Integration role**: Core translation layer for user-facing configuration of policy profiles (`On AC`, `On Battery`, `On Low Battery`) and script-trigger conditions.
- **Risks**:  
  - Placeholder-heavy entries (`%1`, quoted state names) are prone to breakage if source format changes.  
  - Accelerator collisions in Romanian can reduce keyboard usability.  
  - Very long status/help strings may overflow compact UI layouts.
- **Study notes**: This file is the richest for behavior semantics; best reference when mapping feature coverage of PowerDevil profile configuration.

## `sources/desktop/powerdevil/po/ro/plasma_applet_org.kde.plasma.battery.po`
- **Purpose**: Romanian localization for the Plasma battery/power applet popup, tooltip/status text, inhibition controls, and power profile controls.
- **Important symbols/config**: Extensive state messaging for charging/discharging/inhibition; plural logic for “N applications requested …”; accessibility-only strings; context-sensitive inhibition reason lines.
- **Dependencies**: QML applet components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`) and backend capabilities (sleep inhibition, profile switching, thermal/lap detection messaging).
- **Integration role**: User-facing operational surface for day-to-day power state visibility and quick actions from the panel.
- **Risks**:  
  - **Version skew signal**: `POT-Creation-Date` (2026-05-22) is newer than `PO-Revision-Date` (2026-02-11), so newly added source strings may be untranslated/fallback to English.  
  - Complex conditional strings can become inconsistent across similar states.  
  - Regulatory/accessibility wording (energy-consumption warning) must remain semantically exact.
- **Study notes**: High-value file for understanding runtime behavior transitions and inhibition UX contracts.

## `sources/desktop/powerdevil/po/ro/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose**: Romanian localization for the Brightness & Color applet (display brightness, keyboard backlight/color, Night Light, dark mode toggle).
- **Important symbols/config**: Night Light phase/status taxonomy (`Day`, `Night`, transitions), temperature placeholder (`%1K`), and action labels (`Suspend`, `Configure…`, `Enable and Configure…`).
- **Dependencies**: QML components (`BrightnessItem`, `NightLightItem`, `DarkModeItem`, `PopupDialog`, `main.qml`) and KDE color/night-light subsystems.
- **Integration role**: Translated UI for quick brightness/color controls in Plasma workspace.
- **Risks**: Time/phase status strings are easy to mistranslate semantically (scheduled vs complete); compact status text must stay short for panel UI.
- **Study notes**: Useful companion to battery applet file for panel power/visual environment controls.

## `sources/desktop/powerdevil/po/ro/plasma_runner_powerdevil.po`
- **Purpose**: Romanian localization for KRunner power commands and descriptions (sleep/hibernate/hybrid sleep, dim screen, set brightness percentage).
- **Important symbols/config**: Keyword-sensitive `msgctxt` entries (trigger terms), including trailing-space variants (`"screen brightness "`), and placeholder command pattern (`<percent value>`).
- **Dependencies**: `PowerDevilRunner.cpp`, KRunner matching/parsing behavior, gettext localization.
- **Integration role**: Enables Romanian-language command discovery/execution in KRunner for power operations.
- **Risks**:  
  - Keyword translations directly affect discoverability and command matching.  
  - Whitespace-sensitive keywords can break if edited incorrectly.  
  - PO revision is older than POT (2024-02 vs 2025-11), indicating possible untranslated additions.
- **Study notes**: Treat keyword entries as functional config, not just display text.

## `sources/desktop/powerdevil/po/ro/powerdevil.po`
- **Purpose**: Main Romanian localization for the PowerDevil daemon/service: notifications, critical battery countdown actions, device battery alerts, global shortcut labels, and app metadata/credits.
- **Important symbols/config**: Core action labels (`Suspend`, `Hibernate`, `Power Off`, brightness step actions), low/critical battery flows with 60-second countdown and immediate action buttons, and device-specific battery warnings.
- **Dependencies**: C++ daemon/action/controller files (`powerdevilcore.cpp`, `powerdevilapp.cpp`, `actions/bundled/*.cpp`, brightness agents), KDE notification/action framework, gettext.
- **Integration role**: Central localization for system-level power management behavior and notifications across desktop sessions.
- **Risks**:  
  - Safety-critical wording (low/critical battery, shutdown/hibernate prompts) must remain unambiguous.  
  - Placeholder correctness (`%1`, `%2`) is essential in hardware/device warnings.  
  - Cross-module term consistency (Sleep/Standby/Suspend) affects user trust and action clarity.
- **Study notes**: Primary file for understanding PowerDevil’s daemon-side UX contract and notification/action lifecycle.

