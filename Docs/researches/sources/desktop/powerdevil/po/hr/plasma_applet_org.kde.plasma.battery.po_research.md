# Research: sources/desktop/powerdevil/po/hr/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013267-e9e7afa451e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/hr/kcm_powerdevilprofilesconfig.po`

- **Purpose:** Croatian localization catalog for the PowerDevil KCM (power profiles/config UI in System Settings), covering advanced battery thresholds, suspend/display behavior, charge limits, and related-settings links.
- **Important symbols/configuration:** `msgctxt` is heavily used for disambiguation (e.g., sleep modes, button labels, accessibility text); pluralized duration units (`millisecond`…`year`) use Croatian 3-form rule from `Plural-Forms`; many entries are currently empty and some marked `fuzzy`.
- **Dependencies:** Source strings come from C++ and QML (`PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, `ui/*.qml`) and are resolved via KDE/Gettext i18n at runtime.
- **Integration role:** Provides localized text for the configurable policy layer (critical battery action, lid/power-button actions, brightness timeouts, script triggers), not the power logic itself.
- **Risks:** `PO-Revision-Date` is 2011 while POT is 2026; high chance of English fallback and inconsistent UX; accelerator markers (`&`) and accessibility strings can drift; warning/safety copy may remain untranslated.
- **Study notes:** Prioritize completion of action labels, critical battery warnings, and accessibility/contextual strings; verify plural handling and shortcut accelerators after updates.

## `sources/desktop/powerdevil/po/hr/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Croatian localization for the Plasma battery/power applet popup and tooltip text.
- **Important symbols/configuration:** Covers battery states, time estimates, health/capacity notices, inhibition UI (“block sleep/screen lock”), and power-profile status; includes accessibility-only and regulatory-sensitive wording; plural entries for app-count notifications.
- **Dependencies:** Bound to QML UI files (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`) and applet runtime state (battery, inhibition, profile daemon/TLP conditions).
- **Integration role:** User-facing operational surface for live power status and quick actions (toggle inhibition, switch profile, open settings).
- **Risks:** Many `fuzzy`/empty translations with POT at 2026-05-22 vs revision in 2011; nuanced states (“Not Charging” vs “plugged in but discharging”) are easy to mistranslate; short tooltip strings and placeholders (`%1`) must stay precise.
- **Study notes:** Validate sentence variants for inhibition reasons and app-request lists; ensure concise but correct thermal/performance degradation messaging and placeholder ordering.

## `sources/desktop/powerdevil/po/hr/plasma_runner_powerdevil.po`

- **Purpose:** Croatian localization for the PowerDevil KRunner plugin (power/suspend/brightness commands and descriptions).
- **Important symbols/configuration:** Keyword strings are functional, not just cosmetic (`power`, `sleep`, `hibernate`, `dim screen`, `screen brightness <percent value>`); some contexts require trailing spaces for matching; includes action result strings (`Set Brightness to %1%`).
- **Dependencies:** Tied to `PowerDevilRunner.cpp` command parsing and match presentation in KRunner.
- **Integration role:** Enables discoverable command-style entry points for suspend/hibernate/hybrid sleep and brightness control from launcher search.
- **Risks:** Untranslated or incorrectly formatted keywords can reduce or break discoverability; placeholder/spacing constraints are strict; fuzzy legacy entries can conflict with newer command phrasing.
- **Study notes:** Recheck all keyword forms (including required trailing-space variants) and `%` formatting; confirm Croatian terms users are likely to type in launcher queries.

## `sources/desktop/powerdevil/po/hr/powerdevil.po`

- **Purpose:** Main Croatian catalog for the PowerDevil daemon/core, including shortcut names, notifications, battery events, and app metadata.
- **Important symbols/configuration:** Contains global shortcut labels (screen/keyboard brightness, suspend/hibernate/power off), AC/battery transition notifications, low/critical battery countdown actions, and device-type battery alerts; includes translator identity keys and many obsolete (`#~`) historical entries.
- **Dependencies:** Linked to core/action C++ sources (`actions/bundled/*.cpp`, `powerdevilcore.cpp`, `powerdevilapp.cpp`, brightness controllers/agent).
- **Integration role:** Localization backbone for daemon-originated user messaging across the desktop shell and shortcut system.
- **Risks:** Large age gap (revision 2011, POT 2026-04-28) plus many fuzzy/empty strings; safety-critical messaging (“shut down/hibernate/sleep in 60 seconds”) may fall back or be inconsistent; old obsolete corpus can hide terminology drift.
- **Study notes:** Focus review on critical battery action strings, shortcut/action naming consistency, and modern terminology alignment across KCM/applet/runner catalogs.

